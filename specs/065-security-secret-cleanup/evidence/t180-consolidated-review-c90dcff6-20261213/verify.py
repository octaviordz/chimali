#!/usr/bin/env python3
"""Verify T180 packet integrity against SHA256SUMS.txt.

Every file listed in SHA256SUMS.txt must exist with the recorded SHA-256.
SHA256SUMS.txt itself and this script are not covered.
"""

import hashlib
import pathlib
import sys

BASE = pathlib.Path(__file__).resolve().parent
SUMS = BASE / "SHA256SUMS.txt"


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if not SUMS.exists():
        print("FAIL: SHA256SUMS.txt missing")
        return 1
    checked = 0
    failed = []
    for line in SUMS.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        digest, _, rel = line.partition("  ")
        if not rel:
            digest, _, rel = line.partition(" ")
        rel = rel.strip().lstrip("*")
        target = BASE / rel
        if not target.exists():
            failed.append((rel, "missing"))
            continue
        actual = sha256(target)
        if actual != digest.strip():
            failed.append((rel, f"hash mismatch {actual}"))
        checked += 1
    for rel, why in failed:
        print(f"FAIL {rel}: {why}")
    print(f"checked={checked} failed={len(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
