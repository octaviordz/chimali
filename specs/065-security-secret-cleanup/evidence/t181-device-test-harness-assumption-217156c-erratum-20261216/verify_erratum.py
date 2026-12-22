#!/usr/bin/env python3
"""Verify the source-hash erratum without copying the sealed runtime packet."""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

COMMIT = "217156ca121b3e4453176502ba7ab36fdfa233d7"
TREE = "f2d27c92e637c0dc9a54c7c5af27572bf7f6f5d2"
SOURCE = "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/util/performance/LowerOverheadControlExplorationDeviceTest.kt"
EXPECTED_BLOB = "5c60dc35a62edc4db22c30ad94e1051ddce0f40a"
EXPECTED_SHA256 = "d96fa3d2ada100c060c364fbba86eb3de6a210bec269dbb070927b67c596fdca"


def validate_binding(git_blob: str, file_sha256: str, source: bytes, expected_blob: str) -> None:
    if not re.fullmatch(r"[0-9a-f]{40}", git_blob):
        raise ValueError("git_blob must be a 40-character lowercase hex SHA-1")
    if not re.fullmatch(r"[0-9a-f]{64}", file_sha256):
        raise ValueError("sha256 must be a 64-character lowercase SHA-256")
    if git_blob != expected_blob:
        raise ValueError("git_blob does not match the candidate source")
    if file_sha256 != hashlib.sha256(source).hexdigest():
        raise ValueError("sha256 does not match source bytes")


def git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repository", required=True, type=Path)
    ap.add_argument("--original-packet", required=True, type=Path)
    args = ap.parse_args()
    root = Path(__file__).resolve().parent
    repo = args.repository.resolve()
    original = args.original_packet.resolve()

    manifest = root / "SHA256SUMS.txt"
    entries = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        expected, rel = line.split("  ", 1)
        if rel in entries:
            raise ValueError(f"duplicate manifest entry: {rel}")
        entries[rel] = expected.lower()
    actual_files = {
        p.relative_to(root).as_posix()
        for p in root.rglob("*")
        if p.is_file() and p.name != "SHA256SUMS.txt" and "__pycache__" not in p.parts
    }
    if set(entries) != actual_files:
        raise ValueError("erratum manifest file set mismatch")
    for rel, expected in entries.items():
        if hashlib.sha256((root / rel).read_bytes()).hexdigest() != expected:
            raise ValueError(f"erratum hash mismatch: {rel}")

    subprocess.check_call([sys.executable, str(original / "verify_packet.py"), "--repository", str(repo)])
    if git(repo, "rev-parse", f"{COMMIT}^{{commit}}") != COMMIT or git(repo, "show", "-s", "--format=%T", COMMIT) != TREE:
        raise ValueError("candidate commit/tree mismatch")
    source = subprocess.check_output(["git", "-C", str(repo), "show", f"{COMMIT}:{SOURCE}"])
    rows = list(csv.DictReader((root / "source-bindings.csv").open(encoding="utf-8", newline="")))
    if len(rows) != 1 or rows[0].get("path") != SOURCE:
        raise ValueError("corrected CSV must contain exactly the expected source row")
    validate_binding(rows[0]["git_blob"], rows[0]["sha256"], source, EXPECTED_BLOB)
    if rows[0]["sha256"] != EXPECTED_SHA256:
        raise ValueError("corrected SHA-256 differs from reviewed expected value")
    if (original / "source-bindings.csv").read_bytes() == (root / "source-bindings.csv").read_bytes():
        raise ValueError("erratum CSV unexpectedly matches the known-incorrect sealed CSV")
    print("PASS: original packet preserved/verified; corrected Git blob and SHA-256 validated")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
