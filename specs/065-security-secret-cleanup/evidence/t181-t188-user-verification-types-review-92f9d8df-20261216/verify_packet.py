#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, hashlib, subprocess, xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def main():
 parser=argparse.ArgumentParser()
 parser.add_argument('--repository', type=Path, default=ROOT.parents[3])
 args=parser.parse_args()
 repo=args.repository.resolve()
 errors=[]
 for line in (ROOT/'SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines():
  if not line.strip(): continue
  expected,rel=line.split('  ',1); f=ROOT/rel
  if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()!=expected: errors.append(f'hash mismatch/missing: {rel}')
 meta=dict(line.strip().split('=',1) for line in (ROOT/'candidate-and-run.txt').read_text().splitlines() if '=' in line)
 commit=meta.get('candidate_commit','')
 if not commit or len(commit)!=40: errors.append('candidate commit binding missing')
 all_rows=list(csv.DictReader((ROOT/'source-bindings.csv').open(encoding='utf-8',newline='')))
 rows=[row for row in all_rows if row['role'] in ('production source','candidate host test')]
 if len(rows)!=2: errors.append('expected two tracked source bindings')
 for row in rows:
  rel=row['path']; included=ROOT/'inputs'/Path(rel).name; expected=row['sha256']
  if not included.is_file() or hashlib.sha256(included.read_bytes()).hexdigest()!=expected: errors.append(f'included source digest mismatch: {rel}')
  try:
   committed=subprocess.check_output(['git','-C',str(repo),'show',f'{commit}:{rel}'])
   if hashlib.sha256(committed).hexdigest()!=expected: errors.append(f'candidate source differs from packet: {rel}')
  except (subprocess.CalledProcessError, FileNotFoundError): errors.append(f'candidate source unavailable: {rel}')
 x=ET.parse(ROOT/'runs/TEST-com.chimali.fido2.domain.service.UserVerificationTypesOwnershipTest.xml').getroot()
 if (x.attrib.get('tests'),x.attrib.get('failures'),x.attrib.get('errors'),x.attrib.get('skipped')) != ('8','0','0','0'): errors.append('JUnit outcome is not 8/0/0/0')
 if errors: print('FAIL: '+'; '.join(errors)); return 1
 print('PASS: exact candidate sources, metadata, manifest, and 8/8 JUnit verified'); return 0
if __name__=='__main__': raise SystemExit(main())
