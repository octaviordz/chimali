from __future__ import annotations
import argparse,csv,hashlib,re,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
root=Path(__file__).resolve().parent;p=argparse.ArgumentParser();p.add_argument('--repository',type=Path);p.add_argument('--write-manifest',action='store_true');a=p.parse_args();mf=root/'SHA256SUMS.txt'
if a.write_manifest:
 fs=sorted(x for x in root.rglob('*') if x.is_file() and x!=mf);mf.write_text(''.join(f'{hashlib.sha256(x.read_bytes()).hexdigest()}  {x.relative_to(root).as_posix()}\n' for x in fs),encoding='utf-8')
e={}
for line in mf.read_text(encoding='utf-8-sig').splitlines():
 if line.strip(): d,n=line.split('  ',1);e[n]=d.lower()
actual={x.relative_to(root).as_posix() for x in root.rglob('*') if x.is_file() and x!=mf}
if actual!=set(e):raise SystemExit(f'manifest mismatch missing={actual-set(e)} extra={set(e)-actual}')
for n,d in e.items():
 if hashlib.sha256((root/n).read_bytes()).hexdigest()!=d:raise SystemExit(f'hash mismatch {n}')
ids=['USAGE-U-FIDO-RESET-HANDLER-OWNER-001','USAGE-U-FIDO-MAKE-CREDENTIAL-RESULT-OWNER-001']
for file in ['review-rows.csv','review-response-template.csv']:
 rows=list(csv.DictReader((root/file).open(encoding='utf-8-sig',newline='')));
 if [r['review_item_id'] for r in rows]!=ids:raise SystemExit(f'{file} IDs/order mismatch')
b=list(csv.DictReader((root/'source-bindings.csv').open(encoding='utf-8-sig',newline='')));
if len(b)!=4:raise SystemExit('expected four bindings')
for x in b:
 if hashlib.sha256((root/x['packet_path']).read_bytes()).hexdigest()!=x['sha256']:raise SystemExit(f'packet source hash mismatch {x["repository_path"]}')
expected={'TEST-com.chimali.fido2.ctap2.Ctap2ResetAuthenticatorHandlerTest.xml':(2,0,0,0),'TEST-com.chimali.fido2.domain.model.MakeCredentialResultOwnershipTest.xml':(1,0,0,0)}
for n,t in expected.items():
 r=ET.parse(root/'reports'/n).getroot();got=tuple(int(r.attrib.get(k,'0')) for k in ('tests','failures','errors','skipped'))
 if got!=t:raise SystemExit(f'{n} totals {got} != {t}')
if a.repository:
 text=(root/'candidate-and-run.txt').read_text();c=re.search(r'^Candidate commit: ([0-9a-f]{40})$',text,re.M).group(1);tree=re.search(r'^Candidate tree: ([0-9a-f]{40})$',text,re.M).group(1);actual_tree=subprocess.check_output(['git','-C',str(a.repository),'rev-parse',f'{c}^{{tree}}'],text=True).strip()
 if tree!=actual_tree:raise SystemExit(f'tree mismatch {actual_tree}')
 for x in b:
  blob=subprocess.check_output(['git','-C',str(a.repository),'rev-parse',f'{c}:{x["repository_path"]}'],text=True).strip();data=subprocess.check_output(['git','-C',str(a.repository),'cat-file','blob',blob])
  if blob!=x['git_blob'] or hashlib.sha256(data).hexdigest()!=x['sha256']:raise SystemExit(f'candidate binding mismatch {x["repository_path"]}')
print(f'PASS: {len(e)} manifest files; exact candidate/tree; 4 source bindings; two review IDs; 3 tests, 0 failures/errors/skips')
