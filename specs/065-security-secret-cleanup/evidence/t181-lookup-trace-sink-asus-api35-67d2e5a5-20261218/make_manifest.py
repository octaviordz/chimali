from pathlib import Path
import hashlib
root=Path(__file__).resolve().parent
files=sorted(p for p in root.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt')
lines=[]
for p in files:
    rel=p.relative_to(root).as_posix()
    lines.append(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {rel}')
(root/'SHA256SUMS.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
