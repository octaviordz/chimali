from pathlib import Path
import hashlib

root = Path(__file__).resolve().parent
manifest = root / "SHA256SUMS.txt"
rows = []
for file in sorted(p for p in root.rglob("*") if p.is_file() and p != manifest):
    rows.append(f"{hashlib.sha256(file.read_bytes()).hexdigest()}  {file.relative_to(root).as_posix()}")
manifest.write_text("\n".join(rows) + "\n", encoding="utf-8")
print(f"Wrote {len(rows)} entries")
