#!/usr/bin/env python3
"""Verify packet hashes, focused test result, and optionally Git source binding."""

from __future__ import annotations

import argparse
import csv
import hashlib
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


PACKET = Path(__file__).resolve().parent
COMMIT = "6403a138063a5a04fbca7669ffdf636f7934b7f0"
TREE = "fff22d9e3b332d70c9526197674e4318db9350a1"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(repository: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repository), *args], text=True).strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", type=Path)
    args = parser.parse_args()

    manifest = PACKET / "SHA256SUMS.txt"
    if not manifest.is_file():
        print("FAIL: SHA256SUMS.txt is missing")
        return 1
    for line in manifest.read_text(encoding="utf-8").splitlines():
        expected, rel = line.split("  ", 1)
        path = PACKET / rel
        if not path.is_file() or sha256(path) != expected:
            print(f"FAIL: missing or mismatched hash: {rel}")
            return 1

    report = ET.parse(PACKET / "candidate-source/TEST-SecurityApiOwnershipContractTest.xml").getroot()
    counts = {name: int(report.attrib.get(name, "0")) for name in ("tests", "failures", "errors", "skipped")}
    if counts != {"tests": 4, "failures": 0, "errors": 0, "skipped": 0}:
        print(f"FAIL: unexpected test report counts: {counts}")
        return 1

    rows = list(csv.DictReader((PACKET / "source-bindings.csv").open(encoding="utf-8", newline="")))
    for row in rows:
        included = PACKET / row["packet_path"]
        if sha256(included) != row["sha256"]:
            print(f"FAIL: source binding hash mismatch: {row['packet_path']}")
            return 1

    if args.repository:
        repository = args.repository.resolve()
        actual_tree = git(repository, "rev-parse", f"{COMMIT}^{{tree}}")
        if actual_tree != TREE:
            print(f"FAIL: candidate tree mismatch: {actual_tree}")
            return 1
        for row in rows:
            if row["role"] == "report":
                continue
            candidate_bytes = subprocess.check_output(
                ["git", "-C", str(repository), "show", f"{COMMIT}:{row['repository_path']}"]
            )
            if hashlib.sha256(candidate_bytes).hexdigest() != row["sha256"]:
                print(f"FAIL: candidate source differs from packet: {row['repository_path']}")
                return 1

    print("PASS: packet manifest, source bindings, and 4/0/0/0 focused report verified")
    if args.repository:
        print(f"PASS: candidate {COMMIT} tree {TREE} and source copies verified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
