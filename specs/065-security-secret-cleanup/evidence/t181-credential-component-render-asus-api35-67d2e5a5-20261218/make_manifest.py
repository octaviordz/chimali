from pathlib import Path
import hashlib
root=Path(__file__).resolve().parent
files=sorted(f for f in root.rglob('*') if f.is_file() and f.name!='SHA256SUMS.txt')
(root/'SHA256SUMS.txt').write_text(''.join(f'{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(root).as_posix()}\n' for f in files),encoding='utf-8')
