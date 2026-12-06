#!/usr/bin/env python3
"""Write the packet SHA-256 manifest; the manifest does not hash itself."""
import hashlib
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
OUTPUT = ROOT / "SHA256SUMS.txt"
entries = []
for path in sorted((p for p in ROOT.rglob("*") if p.is_file() and p != OUTPUT), key=lambda p: p.relative_to(ROOT).as_posix()):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    entries.append(f"{digest}  {path.relative_to(ROOT).as_posix()}")
OUTPUT.write_text("\n".join(entries) + "\n", encoding="utf-8")
print(f"wrote {len(entries)} packet hashes to {OUTPUT}")
