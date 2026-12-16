from __future__ import annotations
import argparse,csv,hashlib,re,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
root=Path(__file__).resolve().parent
p=argparse.ArgumentParser(); p.add_argument('--repository',type=Path); p.add_argument('--write-manifest',action='store_true'); a=p.parse_args()
manifest=root/'SHA256SUMS.txt'
if a.write_manifest:
 files=sorted(x for x in root.rglob('*') if x.is_file() and x!=manifest)
 manifest.write_text(''.join(f'{hashlib.sha256(x.read_bytes()).hexdigest()}  {x.relative_to(root).as_posix()}\n' for x in files),encoding='utf-8')
entries={}
for line in manifest.read_text(encoding='utf-8-sig').splitlines():
 if line.strip(): d,n=line.split('  ',1); entries[n]=d.lower()
actual={x.relative_to(root).as_posix() for x in root.rglob('*') if x.is_file() and x!=manifest}
if actual!=set(entries): raise SystemExit(f'manifest set mismatch: missing={actual-set(entries)}, extra={set(entries)-actual}')
for n,d in entries.items():
 if hashlib.sha256((root/n).read_bytes()).hexdigest()!=d: raise SystemExit(f'hash mismatch: {n}')
rows=list(csv.DictReader((root/'review-rows.csv').open(encoding='utf-8-sig',newline=''))); template=list(csv.DictReader((root/'review-response-template.csv').open(encoding='utf-8-sig',newline='')))
expected='USAGE-U-FIDO-PASSKEY-SNAPSHOT-DECODE-OWNER-001'
if [r['review_item_id'] for r in rows]!=[expected] or [r['review_item_id'] for r in template]!=[expected]: raise SystemExit('review ID mismatch')
bindings=list(csv.DictReader((root/'source-bindings.csv').open(encoding='utf-8-sig',newline='')))
if len(bindings)!=3: raise SystemExit(f'expected 3 source bindings, got {len(bindings)}')
for b in bindings:
 if hashlib.sha256((root/b['packet_path']).read_bytes()).hexdigest()!=b['sha256']: raise SystemExit(f'copied source hash mismatch: {b["repository_path"]}')
report=ET.parse(next((root/'reports').glob('TEST-*.xml'))).getroot()
counts={k:int(report.attrib.get(k,'0')) for k in ('tests','failures','errors','skipped')}
if counts!={'tests':26,'failures':0,'errors':0,'skipped':0}: raise SystemExit(f'unexpected report counts: {counts}')
if a.repository:
 candidate=(root/'candidate-and-run.txt').read_text(); commit=re.search(r'^Candidate commit: ([0-9a-f]{40})$',candidate,re.M).group(1); tree=re.search(r'^Candidate tree: ([0-9a-f]{40})$',candidate,re.M).group(1)
 got=subprocess.check_output(['git','-C',str(a.repository),'rev-parse',f'{commit}^{{tree}}'],text=True).strip()
 if got!=tree: raise SystemExit(f'tree mismatch: {got}')
 for b in bindings:
  blob=subprocess.check_output(['git','-C',str(a.repository),'rev-parse',f'{commit}:{b["repository_path"]}'],text=True).strip()
  data=subprocess.check_output(['git','-C',str(a.repository),'cat-file','blob',blob])
  if blob!=b['git_blob'] or hashlib.sha256(data).hexdigest()!=b['sha256']: raise SystemExit(f'candidate source binding mismatch: {b["repository_path"]}')
print(f'PASS: {len(entries)} manifest files; exact candidate/tree; 3 source bindings; 1 review ID; 26 tests, 0 failures/errors/skips')
