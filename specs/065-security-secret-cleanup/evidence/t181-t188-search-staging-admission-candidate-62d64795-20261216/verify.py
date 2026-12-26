#!/usr/bin/env python3
"""Verify T237 candidate identity, source blobs, reports and packet manifest."""
from __future__ import annotations
import argparse, hashlib, subprocess, sys, xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parent
EXPECTED={
 "reports/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest.xml":16,
 "reports/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest-CredentialManagementTests.xml":45,
 "reports/TEST-com.chimali.fido2.presentation.management.CredentialManagementViewModelTest.xml":32,
}
SOURCES={
 "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/CredentialOwnership.kt":"CredentialOwnership.kt",
 "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryReadOperations.kt":"CredentialRepositoryReadOperations.kt",
 "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialManagementViewModel.kt":"CredentialManagementViewModel.kt",
 "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImplTest.kt":"CredentialRepositoryImplTest.kt",
}
def git(repo:Path,*args:str)->str:
 return subprocess.check_output(["git","-C",str(repo),*args],text=True).strip()
def sha(p:Path)->str:return hashlib.sha256(p.read_bytes()).hexdigest()
def main()->int:
 ap=argparse.ArgumentParser(); ap.add_argument('--repository',type=Path,default=Path.cwd()); args=ap.parse_args(); repo=args.repository.resolve()
 binding={}
 for line in (ROOT/'candidate-binding.txt').read_text(encoding='utf-8').splitlines():
  if '=' in line: k,v=line.split('=',1); binding[k]=v
 commit=binding['candidate_commit']; tree=binding['candidate_tree']; parent=binding['parent_commit']
 if git(repo,'rev-parse',commit)!=commit or git(repo,'rev-parse',f'{commit}^{{tree}}')!=tree or git(repo,'rev-parse',f'{commit}^')!=parent: raise ValueError('candidate commit/tree/parent mismatch')
 changed=set(git(repo,'diff-tree','--no-commit-id','--name-only','-r',commit).splitlines())
 if changed!=set(SOURCES): raise ValueError(f'candidate path set mismatch: {changed ^ set(SOURCES)}')
 for source,snapshot in SOURCES.items():
  blob=git(repo,'rev-parse',f'{commit}:{source}')
  payload=subprocess.check_output(['git','-C',str(repo),'show',f'{commit}:{source}'])
  if hashlib.sha1(b'blob '+str(len(payload)).encode()+b'\0'+payload).hexdigest()!=blob: raise ValueError('invalid Git blob calculation')
  if payload!=(ROOT/'source'/snapshot).read_bytes(): raise ValueError(f'source snapshot mismatch: {source}')
 manifest=ROOT/'FILE-SHA256SUMS.txt'; entries={}
 for line in manifest.read_text(encoding='utf-8').splitlines():
  if not line:continue
  digest,name=line.split('  ',1)
  if name in entries:raise ValueError('duplicate manifest path')
  entries[name]=digest
 actual={x.relative_to(ROOT).as_posix() for x in ROOT.rglob('*') if x.is_file() and x!=manifest}
 if set(entries)!=actual:raise ValueError(f'manifest inventory mismatch: {actual ^ set(entries)}')
 for name,digest in entries.items():
  if sha(ROOT/name)!=digest:raise ValueError(f'hash mismatch: {name}')
 total=0
 for name,count in EXPECTED.items():
  r=ET.parse(ROOT/name).getroot(); actual_count=int(r.attrib.get('tests','-1'))
  if (actual_count,int(r.attrib.get('failures','-1')),int(r.attrib.get('errors','-1')),int(r.attrib.get('skipped','-1'))) != (count,0,0,0):raise ValueError(f'JUnit outcome mismatch: {name}')
  total+=actual_count
 patch=subprocess.check_output(['git','-C',str(repo),'diff','--binary',f'{commit}^',commit,'--',*SOURCES.keys()])
 if patch!=(ROOT/'candidate.patch').read_bytes():raise ValueError('candidate patch does not match Git commit')
 print(f'PASS: candidate/tree/parent, {len(SOURCES)} source blobs, patch, {len(entries)} packet hashes, 3 JUnit reports, {total} passing tests.')
 print('LIMIT: validation used a dirty checkout; no device, heap, release, production, integration, promotion or task closure claim.')
 return 0
if __name__=='__main__':
 try:raise SystemExit(main())
 except (OSError,ValueError,KeyError,subprocess.CalledProcessError,ET.ParseError) as e:print(f'FAIL: {e}',file=sys.stderr);raise SystemExit(1)
