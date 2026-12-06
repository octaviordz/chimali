#!/usr/bin/env python3
"""Write the packet SHA-256 manifest; the manifest does not hash itself."""
import hashlib
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
OUTPUT = ROOT / "SHA256SUMS.txt"
entries = []
for path in sorted(
    (item for item in ROOT.rglob("*") if item.is_file() and item != OUTPUT),
    key=lambda item: item.relative_to(ROOT).as_posix(),
):
    entries.append(
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(ROOT).as_posix()}"
    )
OUTPUT.write_text("\n".join(entries) + "\n", encoding="utf-8", newline="")
print(f"wrote {len(entries)} packet hashes to {OUTPUT}")
