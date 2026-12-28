#!/usr/bin/env python3
"""Verify the T181/T188 R7 reviewer response and additive tracking ledgers."""
from __future__ import annotations
import csv, hashlib, subprocess, sys, zipfile
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parent
REPO=Path(__file__).resolve().parents[4]
EVIDENCE=REPO/'specs/065-security-secret-cleanup/evidence'
INPUT=EVIDENCE/'t181-t188-review-followup-r2-20261216'
EXPECTED={
 'a39d8801-response.csv':'c5dd41e0d1f9b352afa86d426ce67d60f1e65fecdbecfeff7ffe0e66c3b228a3',
 'f73e09f6-response.csv':'dc38ef8070d23c1ac158960c2fc613b21f90d02d774709016fc3767c93bfbe5a',
 'implementation-agent.md':'dd09dbda376bb196b6db4ae10c9acb5ce4b1c8f39b42ef5aec9adac5b2ac1931',
 'review.md':'91cd73117f7bd8f82618864ebc139bb90f42edc339299d464749097c8539d860',
}
ROWS={
 'USAGE-U-CORE-CREDENTIAL-ID-HEX-001':('a39d8801a4a947277fe72111ef246bc8e339125e','45e3ce4f56309c2d034d994d079192893c095051','a39d8801-response.csv'),
 'USAGE-U-FIDO-SIMULATED-ASSESSMENT-CREDENTIAL-OWNER-001':('f73e09f61a683af683762058c0461bdcef7cf668','84f7cd52182daa094482b3b05c7c80c33b1cf06b','f73e09f6-response.csv'),
}
def sha(p:Path)->str:return hashlib.sha256(p.read_bytes()).hexdigest()
def read_csv(p:Path):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def check(c:bool,msg:str):
 if not c:raise ValueError(msg)
def main():
 sums={}
 for line in (ROOT/'LOCAL-SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
  digest,name=line.split('  ',1); check(name not in sums,'duplicate local manifest entry'); sums[name]=digest
 actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and p.name!='LOCAL-SHA256SUMS.txt'}
 check(set(sums)==actual,'local manifest inventory mismatch')
 for name,digest in sums.items():check(sha(ROOT/name)==digest,f'local hash mismatch: {name}')
 check(sha(ROOT/'T181-T188-followup-TA-20261216.zip')=='ad3e0a758e9d627ac24bf97e65225532973a5ac22c125f3a62924f7d732162b6','review response archive mismatch')
 with zipfile.ZipFile(ROOT/'T181-T188-followup-TA-20261216.zip') as z:
  check(z.testzip() is None,'response archive CRC error')
  members={n:hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist()}
  check(members=={**EXPECTED,'SHA256SUMS.txt':'3aded7b2af775f58effe9b227c6c4bc2957acbfedefe1a9402a4f1fab6fde336'},'response archive member inventory or digest mismatch')
 check(sha(ROOT/'t181-t188-review-followup-r2-20261216.zip')=='7cf1a25a2aa1cefaa54c2dc24533176cff929f385d69b2369142c0797e1917f4','input archive mismatch')
 response_manifest={}
 for line in (ROOT/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():digest,name=line.split('  ',1);response_manifest[name]=digest
 check(response_manifest==EXPECTED,'canonical reviewer manifest mismatch')
 for name,digest in EXPECTED.items():check(sha(ROOT/name)==digest,f'canonical response hash mismatch: {name}')
 input_manifest={}
 for line in (INPUT/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():digest,name=line.split('  ',1);input_manifest[name]=digest
 input_actual={p.relative_to(INPUT).as_posix() for p in INPUT.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt'}
 check(set(input_manifest)==input_actual,'review input inventory mismatch')
 for name,digest in input_manifest.items():check(sha(INPUT/name)==digest,f'input packet hash mismatch: {name}')
 # Re-run the packet's own verification of corrected credential evidence and retained test.
 run=subprocess.run([sys.executable,'verify_followup.py'],cwd=INPUT,text=True,capture_output=True)
 check(run.returncode==0,f'input verifier failed: {run.stdout}{run.stderr}')
 for commit,tree,_ in ROWS.values():check(subprocess.check_output(['git','-C',str(REPO),'rev-parse',f'{commit}^{{tree}}'],text=True).strip()==tree,f'candidate tree mismatch: {commit}')
 expected_ids=set(ROWS)
 ledgers={k:read_csv(ROOT/n) for k,n in {'t181':'t181-83-row-current-view-r7.csv','t188':'t188-96-row-current-view-r7.csv','t207':'t207-136id-ledger-r7.csv'}.items()}
 check(tuple(len(ledgers[k]) for k in ('t181','t188','t207'))==(83,96,136),'ledger row count mismatch')
 for scope in ('t181','t207'):
  ids=[r.get('review_item_id','') for r in ledgers[scope]]
  check(all(ids.count(i)==1 for i in expected_ids),f'{scope} response row membership mismatch')
 check(not(expected_ids & {r.get('review_item_id','') for r in ledgers['t188']}),'unexpected T188 row; keep scopes distinct')
 def counts(rows):return Counter(r.get('effective_disposition_after_r7','') for r in rows)
 check(counts(ledgers['t181'])==Counter({'Accepted with limitations':53,'Unresolved':30}),f'T181 counts mismatch: {counts(ledgers["t181"])}')
 check(counts(ledgers['t188'])==Counter({'Accepted with limitations':50,'Unresolved':46}),f'T188 counts mismatch: {counts(ledgers["t188"])}')
 check(counts(ledgers['t207'])==Counter({'Accepted with limitations':88,'Unresolved':48}),f'T207 counts mismatch: {counts(ledgers["t207"])}')
 # The credential-ID row was already accepted; only the simulated fixture changes the tally.
 cred=next(r for r in ledgers['t181'] if r['review_item_id']=='USAGE-U-CORE-CREDENTIAL-ID-HEX-001')
 sim=next(r for r in ledgers['t181'] if r['review_item_id']=='USAGE-U-FIDO-SIMULATED-ASSESSMENT-CREDENTIAL-OWNER-001')
 check(cred.get('effective_disposition_after_r6')=='Accepted with limitations' and cred.get('effective_disposition_after_r7')=='Accepted with limitations','credential ID reaffirmation/counting error')
 check(sim.get('effective_disposition_after_r6')=='Unresolved' and sim.get('effective_disposition_after_r7')=='Accepted with limitations','simulated fixture disposition transition mismatch')
 print('PASS: reviewer manifests, input packet, candidate trees, response IDs and R7 ledgers')
 print('COUNTS: T181 53/30; T188 50/46 unchanged; T207 88/48')
 print(run.stdout.strip())
if __name__=='__main__':
 try:main()
 except (OSError,ValueError,KeyError,subprocess.CalledProcessError) as exc:print(f'FAIL: {exc}',file=sys.stderr);raise SystemExit(1)
