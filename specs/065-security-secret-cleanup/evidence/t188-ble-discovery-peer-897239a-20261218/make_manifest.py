from pathlib import Path
import hashlib
root=Path(__file__).resolve().parent
entries=[]
for p in sorted(root.rglob('*')):
    if p.is_file() and p.name != 'SHA256SUMS.txt':
        entries.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root).as_posix()}\n")
(root/'SHA256SUMS.txt').write_text(''.join(entries),encoding='utf-8',newline='\n')
print(f"Wrote manifest for {len(entries)} files")
