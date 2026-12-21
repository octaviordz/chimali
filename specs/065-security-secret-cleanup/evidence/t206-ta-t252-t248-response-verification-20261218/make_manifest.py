from __future__ import annotations

import hashlib
from pathlib import Path

root = Path(__file__).resolve().parent
manifest = root / "SHA256SUMS.txt"
lines = []
for path in sorted(p for p in root.rglob("*") if p.is_file() and p != manifest):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    lines.append(f"{digest}  {path.relative_to(root).as_posix()}")
manifest.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Wrote {len(lines)} SHA-256 entries to {manifest.name}")
