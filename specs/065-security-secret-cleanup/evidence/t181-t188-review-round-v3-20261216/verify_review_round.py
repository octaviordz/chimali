#!/usr/bin/env python3
"""Verify transfer-bundle manifest and nested reviewer ZIP integrity."""

from __future__ import annotations

import hashlib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> int:
    errors: list[str] = []
    for line in (ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        expected, relative = line.split("  ", 1)
        path = ROOT / relative
        if not path.is_file():
            errors.append(f"missing: {relative}")
            continue
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != expected:
            errors.append(f"hash mismatch: {relative}")
        if path.suffix.lower() == ".zip":
            try:
                with zipfile.ZipFile(path) as archive:
                    damaged = archive.testzip()
                if damaged:
                    errors.append(f"ZIP CRC failure: {relative}: {damaged}")
            except zipfile.BadZipFile:
                errors.append(f"invalid ZIP: {relative}")
    if errors:
        print("FAIL")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print("PASS: outer manifest and nested packet ZIP CRCs verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
