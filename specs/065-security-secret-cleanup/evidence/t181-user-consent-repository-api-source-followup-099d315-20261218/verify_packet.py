from pathlib import Path
import argparse,csv,hashlib,subprocess

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

p=Path(__file__).resolve().parent
ap=argparse.ArgumentParser(); ap.add_argument('--repository',required=True); a=ap.parse_args(); repo=Path(a.repository).resolve()
manifest={}
for line in (p/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
    digest, rel=line.split('  ',1); manifest[rel]=digest
for rel,digest in manifest.items():
    f=p/rel
    if not f.is_file() or sha(f)!=digest: raise SystemExit('FAIL hash: '+rel)
info=__import__('json').loads((p/'candidate.json').read_text(encoding='utf-8'))
commit=info['commit']; tree=subprocess.check_output(['git','-C',str(repo),'rev-parse',f'{commit}^{{tree}}'],text=True).strip()
if tree!=info['tree']: raise SystemExit('FAIL candidate tree')
with (p/'source-bindings.csv').open(encoding='utf-8',newline='') as f:
    rows=list(csv.DictReader(f))
for r in rows:
    data=subprocess.check_output(['git','-C',str(repo),'show',f"{commit}:{r['path']}"])
    blob=subprocess.check_output(['git','-C',str(repo),'rev-parse',f"{commit}:{r['path']}"],text=True).strip()
    if blob!=r['git_blob'] or hashlib.sha256(data).hexdigest()!=r['sha256'] or len(data)!=int(r['bytes']): raise SystemExit('FAIL source binding: '+r['path'])
print(f'PASS: {len(manifest)} manifest entries; {len(rows)} exact source bindings; candidate {commit[:7]} / {tree[:7]}')
