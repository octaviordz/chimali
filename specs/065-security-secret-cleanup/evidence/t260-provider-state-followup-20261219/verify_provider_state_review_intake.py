#!/usr/bin/env python3
"""Verify T. A.'s db78f38c provider-state review response and binding."""
from __future__ import annotations

import csv
import hashlib
import io
import subprocess
import zipfile
from pathlib import Path

ZIP_SHA256 = "7903492dc376691cc64b9d157411ee988fe4a4ed74ca071747ebcdd16836212d"
MANIFEST_SHA256 = "be22f4bce3f1f821492b1164c264003bb3fa1825b96799062e2aae70a0617c3d"
COMMIT = "db78f38c470f980d2fb9a05aa513238a7538cb5b"
TREE = "bd5166120126d499e3c49804c1fd8e4f0a5654dd"
TEST_PATH = "app/src/androidTest/kotlin/com/chimali/ProductionProviderRegistrationTest.kt"
TEST_BLOB = "08f43cc996240054f7f8862af2a54bd53b74929b"
SCOPES = {"T260": "provider-state test"}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", type=Path, required=True)
    parser.add_argument("--response-zip", type=Path, required=True)
    args = parser.parse_args()
    root = args.repository.resolve()
    data = args.response_zip.read_bytes()
    if sha256(data) != ZIP_SHA256:
        raise ValueError("response ZIP SHA-256 mismatch")
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        if archive.testzip() is not None:
            raise ValueError("response ZIP CRC failure")
        expected_names = {"review-note.md", "review-response.csv", "SHA256SUMS.txt"}
        if set(archive.namelist()) != expected_names:
            raise ValueError("response ZIP member set mismatch")
        manifest = archive.read("SHA256SUMS.txt")
        if sha256(manifest) != MANIFEST_SHA256:
            raise ValueError("embedded response manifest SHA-256 mismatch")
        entries = {}
        for line in manifest.decode("utf-8-sig").splitlines():
            if line.strip():
                digest, name = line.split("  ", 1)
                entries[name] = digest.lower()
        if set(entries) != {"review-note.md", "review-response.csv"}:
            raise ValueError("unexpected response manifest entries")
        for name, digest in entries.items():
            if sha256(archive.read(name)) != digest:
                raise ValueError(f"response payload hash mismatch: {name}")
        rows = list(csv.DictReader(io.StringIO(archive.read("review-response.csv").decode("utf-8-sig"))))
        if len(rows) != 1:
            raise ValueError("expected exactly one candidate-specific decision")
        row = rows[0]
        if row["task"] != "T260" or row["scope"] != "provider-state test":
            raise ValueError("response scope mismatch")
        if row["candidate_commit"] != COMMIT or row["candidate_tree"] != TREE:
            raise ValueError("response candidate binding mismatch")
        if row["reviewer"] != "T. A." or row["disposition"] != "Unresolved":
            raise ValueError("reviewer attribution or disposition mismatch")
        if git(root, "rev-parse", f"{COMMIT}^{{tree}}") != TREE:
            raise ValueError("candidate Git tree mismatch")
        if git(root, "rev-parse", f"{COMMIT}:{TEST_PATH}") != TEST_BLOB:
            raise ValueError("candidate test Git blob mismatch")
    print("PASS: response ZIP digest, CRC, manifest and both payload hashes")
    print("PASS: one T260 decision bound to db78f38c / bd516612")
    print("PASS: candidate tree and test blob")
    print("RESULT: Unresolved pending four focused instrumentation tests on an authorized production-equivalent target")


if __name__ == "__main__":
    main()
