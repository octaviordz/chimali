#!/usr/bin/env python3
"""Verify candidate/tree, changed source blobs, patch, packet hashes and JUnit reports."""
from __future__ import annotations
import argparse,hashlib,subprocess,sys,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parent
BASE="266def6be7a1f282a2e6343c93b9c1fbfc8b1982"
SOURCES={
"feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/CredentialOwnership.kt":"CredentialOwnership.kt",
"feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryReadOperations.kt":"CredentialRepositoryReadOperations.kt",
"feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialManagementViewModel.kt":"CredentialManagementViewModel.kt",
"feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImplTest.kt":"CredentialRepositoryImplTest.kt",
}
REPORTS={
"reports/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest.xml":16,
"reports/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest-CredentialManagementTests.xml":46,
"reports/TEST-com.chimali.fido2.presentation.management.CredentialManagementViewModelTest.xml":32,
}
def git(repo:Path,*args:str)->str:return subprocess.check_output(["git","-C",str(repo),*args],text=True).strip()
def main()->int:
 a=argparse.ArgumentParser();a.add_argument('--repository',type=Path,default=Path.cwd());repo=a.parse_args().repository.resolve()
 vals={}
 for line in (ROOT/'candidate-binding.txt').read_text().splitlines():
  if '=' in line:k,v=line.split('=',1);vals[k]=v
 c=vals['candidate_commit'];t=vals['candidate_tree'];parent=vals['immediate_parent']
 if git(repo,'rev-parse',c)!=c or git(repo,'rev-parse',f'{c}^{{tree}}')!=t or git(repo,'rev-parse',f'{c}^')!=parent:raise ValueError('candidate identity mismatch')
 changed=set(git(repo,'diff','--name-only',BASE,c).splitlines())
 if changed!=set(SOURCES):raise ValueError(f'candidate delta path mismatch: {changed ^ set(SOURCES)}')
 for src,snap in SOURCES.items():
  payload=subprocess.check_output(['git','-C',str(repo),'show',f'{c}:{src}'])
  if payload!=(ROOT/'source'/snap).read_bytes():raise ValueError(f'source binding mismatch: {src}')
 manifest=ROOT/'FILE-SHA256SUMS.txt';entries={}
 for line in manifest.read_text().splitlines():
  if not line:continue
  d,n=line.split('  ',1)
  if n in entries:raise ValueError('duplicate manifest member')
  entries[n]=d
 actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and p!=manifest}
 if set(entries)!=actual:raise ValueError(f'packet inventory mismatch: {actual ^ set(entries)}')
 for n,d in entries.items():
  if hashlib.sha256((ROOT/n).read_bytes()).hexdigest()!=d:raise ValueError(f'hash mismatch: {n}')
 total=0
 for n,want in REPORTS.items():
  r=ET.parse(ROOT/n).getroot();got=(int(r.get('tests','-1')),int(r.get('failures','-1')),int(r.get('errors','-1')),int(r.get('skipped','-1')))
  if got!=(want,0,0,0):raise ValueError(f'JUnit mismatch in {n}: {got}')
  total+=want
 nested=ET.parse(ROOT/'reports/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest-CredentialManagementTests.xml').getroot()
 cases={x.get('name','') for x in nested.findall('testcase')}
 if 'search cancellation after emission erases credential and source row()' not in cases:raise ValueError('new cancellation test missing from report')
 patch=subprocess.check_output(['git','-C',str(repo),'diff','--binary',BASE,c,'--',*SOURCES])
 if patch!=(ROOT/'candidate.patch').read_bytes():raise ValueError('patch mismatch')
 print(f'PASS: candidate/tree/parent, {len(SOURCES)} source snapshots, patch, {len(entries)} file hashes, {total} tests.')
 print('LIMIT: dirty-worktree execution; no platform or release claims.')
 return 0
if __name__=='__main__':
 try:raise SystemExit(main())
 except (OSError,ValueError,KeyError,subprocess.CalledProcessError,ET.ParseError) as e:print('FAIL:',e,file=sys.stderr);raise SystemExit(1)
