#!/usr/bin/env python3
"""Verify the T242 reviewer handoff wrapper and its sealed child packet."""
import hashlib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED_CHILD = "6028e30281505c6fc6551236a61542dbafd6273366e24892d4b543cb9e00e96a"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    manifest_path = ROOT / "TRANSFER-SHA256SUMS.txt"
    entries = {}
    for line in manifest_path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            expected, name = line.split(maxsplit=1)
            entries[name.strip()] = expected.lower()
    if set(entries) != {"reviewer-instructions.md", "t242-sealed-child-packet.zip", "verify_transfer.py"}:
        raise SystemExit("FAIL: unexpected transfer manifest entries")
    for name, expected in entries.items():
        if sha((ROOT / name).read_bytes()) != expected:
            raise SystemExit(f"FAIL: transfer digest mismatch: {name}")
    child = ROOT / "t242-sealed-child-packet.zip"
    if sha(child.read_bytes()) != EXPECTED_CHILD:
        raise SystemExit("FAIL: sealed child packet digest mismatch")
    with zipfile.ZipFile(child) as archive:
        if archive.testzip() is not None:
            raise SystemExit("FAIL: child packet CRC error")
        member_names = set(archive.namelist())
        if "SHA256SUMS.txt" not in member_names:
            raise SystemExit("FAIL: child packet manifest missing")
        for line in archive.read("SHA256SUMS.txt").decode("utf-8-sig").splitlines():
            if not line.strip():
                continue
            expected, name = line.split(maxsplit=1)
            name = name.strip()
            if name not in member_names or sha(archive.read(name)) != expected.lower():
                raise SystemExit(f"FAIL: child packet manifest mismatch: {name}")
    print("PASS: transfer manifest, sealed child packet SHA-256, ZIP CRC and nested manifest")


if __name__ == "__main__":
    main()
