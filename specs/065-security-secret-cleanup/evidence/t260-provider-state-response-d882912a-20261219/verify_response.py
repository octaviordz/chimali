#!/usr/bin/env python3
"""Verify the T.A. T260 provider-state revision-3 response and candidate binding."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import re
import subprocess
import zipfile
from pathlib import Path

EXPECTED_ZIP_SHA256 = "1ed82c934c3739d0ab03fabfa95cf8980e44ee906356ace19d796f37f08085da"
EXPECTED_MANIFEST_SHA256 = "ead3d81636a2223b8c4fed6848397af516d8a6167d1b94127c1658f7f004ef05"
COMMIT = "d882912acb6f17c1087a077d70295b99257259bc"
TREE = "f11f6c41f553c0c8b466cca0477d0a065eac9ad8"
PARENT = "db78f38c470f980d2fb9a05aa513238a7538cb5b"
SOURCE_PATH = "app/src/androidTest/kotlin/com/chimali/ProductionProviderRegistrationTest.kt"
SOURCE_BLOB = "854501bc6cd513473623a7c116e4781c689eeedd"
EXPECTED_MEMBERS = {"review-note.md", "review-response.csv", "SHA256SUMS.txt"}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(repository: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repository), *args], text=True).strip()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", type=Path, required=True)
    parser.add_argument("--response", type=Path, required=True)
    args = parser.parse_args()
    archive = args.response.resolve()
    repository = args.repository.resolve()

    if sha256(archive.read_bytes()) != EXPECTED_ZIP_SHA256:
        raise SystemExit("FAIL: response ZIP SHA-256 mismatch")
    with zipfile.ZipFile(archive) as zf:
        if zf.testzip() is not None:
            raise SystemExit("FAIL: ZIP CRC error")
        if set(zf.namelist()) != EXPECTED_MEMBERS:
            raise SystemExit(f"FAIL: unexpected ZIP member set: {zf.namelist()}")
        manifest = zf.read("SHA256SUMS.txt")
        if sha256(manifest) != EXPECTED_MANIFEST_SHA256:
            raise SystemExit("FAIL: embedded manifest SHA-256 mismatch")
        rows: dict[str, str] = {}
        for line in manifest.decode("utf-8-sig").splitlines():
            match = re.fullmatch(r"([0-9a-fA-F]{64})\s+\*?(.+?)\s*", line)
            if not match:
                raise SystemExit(f"FAIL: malformed manifest entry: {line!r}")
            digest, name = match.groups()
            if name in rows or name == "SHA256SUMS.txt":
                raise SystemExit(f"FAIL: duplicate or recursive manifest entry: {name}")
            rows[name] = digest.lower()
            if sha256(zf.read(name)) != digest.lower():
                raise SystemExit(f"FAIL: manifest digest mismatch: {name}")
        if set(rows) != EXPECTED_MEMBERS - {"SHA256SUMS.txt"}:
            raise SystemExit(f"FAIL: manifest payload set mismatch: {sorted(rows)}")

        response_text = zf.read("review-response.csv").decode("utf-8-sig")
        parsed = list(csv.DictReader(io.StringIO(response_text)))
        if len(parsed) != 1:
            raise SystemExit(f"FAIL: expected one response row, got {len(parsed)}")
        row = parsed[0]
        expected = {
            "task": "T260",
            "scope": "provider-state revision 3",
            "candidate_commit": COMMIT,
            "candidate_tree": TREE,
            "reviewer": "T. A.",
            "reviewer_role": "AI security reviewer",
            "review_date": "2026-12-19",
            "disposition": "Unresolved",
        }
        for field, value in expected.items():
            if row.get(field) != value:
                raise SystemExit(f"FAIL: response field {field!r}: {row.get(field)!r} != {value!r}")
        if "did not author or implement" not in row.get("independence_statement", ""):
            raise SystemExit("FAIL: reviewer independence statement missing")

        note = zf.read("review-note.md").decode("utf-8-sig")
        normalized_note = note.lower()
        required_phrases = (
            "marker and source delta",
            "snapshot",
            "cleanup",
            "restoration",
            "reentrantlock",
            "isolation",
            "evidence and remaining limits",
        )
        if any(phrase not in normalized_note for phrase in required_phrases):
            raise SystemExit("FAIL: review note is missing a required assessment section")

    actual_tree = git(repository, "rev-parse", f"{COMMIT}^{{tree}}")
    actual_parent = git(repository, "rev-parse", f"{COMMIT}^")
    actual_blob = git(repository, "rev-parse", f"{COMMIT}:{SOURCE_PATH}")
    if (actual_tree, actual_parent, actual_blob) != (TREE, PARENT, SOURCE_BLOB):
        raise SystemExit("FAIL: candidate commit/tree/parent/source blob binding mismatch")

    print("PASS: reviewer response ZIP SHA-256, CRC and manifest")
    print("PASS: one candidate-bound T260 response row and required reviewer identity fields")
    print("PASS: reviewer rationale sections for marker, preserved behavior, isolation and runtime")
    print("PASS: exact candidate commit/tree/parent/source blob")
    print("DISPOSITION: Unresolved pending production-equivalent instrumentation")


if __name__ == "__main__":
    main()
