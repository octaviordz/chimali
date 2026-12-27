#!/usr/bin/env python3
"""Create the packet manifest, ZIP archive, and sibling SHA-256 receipt."""
from __future__ import annotations

import hashlib
import zipfile
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parent
    manifest = root / "SHA256SUMS.txt"
    entries = []
    for path in sorted(p for p in root.rglob("*") if p.is_file() and p != manifest and "__pycache__" not in p.parts):
        entries.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(root).as_posix()}\n")
    manifest.write_text("".join(entries), encoding="utf-8", newline="\n")
    archive = root.parent / f"{root.name}.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for path in sorted(p for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts):
            zf.write(path, path.relative_to(root).as_posix())
    with zipfile.ZipFile(archive, "r") as zf:
        bad = zf.testzip()
        if bad:
            raise SystemExit(f"ZIP CRC failure: {bad}")
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    receipt = archive.with_suffix(archive.suffix + ".sha256")
    receipt.write_text(f"{digest}  {archive.name}\n", encoding="utf-8", newline="\n")
    print(f"PASS: {len(entries)} packet entries; ZIP CRC OK; archive SHA-256 {digest}")


if __name__ == "__main__":
    main()
