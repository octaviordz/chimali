#!/usr/bin/env python3
"""Verify exact-candidate clipboard DI binding report handoff."""
import csv,hashlib,json,pathlib,subprocess,sys,xml.etree.ElementTree as ET
HERE=pathlib.Path(__file__).resolve().parent
ROOT=HERE.parents[3]
PACKET=ROOT/'specs/065-security-secret-cleanup/evidence/t168-candidate-2456a225-20261206'
SUMS=HERE/'SHA256SUMS.txt'
def fail(m):print(f'ERROR: {m}',file=sys.stderr);raise SystemExit(1)
def sha(b):return hashlib.sha256(b).hexdigest()
def git(*args):return subprocess.run(['git','-C',str(ROOT),*args],check=True,capture_output=True).stdout
def main():
 names=set()
 for line in SUMS.read_text().splitlines():
  d,n=line.split('  ',1)
  if pathlib.PurePath(n).name!=n or n in names or n==SUMS.name:fail('unsafe or duplicate checksum filename')
  names.add(n);p=HERE/n
  if not p.is_file() or sha(p.read_bytes())!=d:fail(f'checksum mismatch: {n}')
 if names!={p.name for p in HERE.iterdir() if p.is_file() and p.name!=SUMS.name}:fail('checksum list does not cover exact handoff files')
 m=json.loads((HERE/'evidence-manifest.json').read_text());c=m['candidate'];commit=c['commit']
 if commit!='2456a2254ef597ccd63e5e34af9626a04c869720' or git('rev-parse',f'{commit}^{{tree}}').decode().strip()!=c['tree']:fail('candidate identity mismatch')
 run=json.loads((PACKET/'candidate-run/manifest.json').read_text())
 if run['run_id']!=m['capture_run_id']:fail('capture run ID mismatch')
 artifacts={x['path']:x['sha256'] for x in run['artifacts']}
 for src in m['source_bindings']:
  if sha(git('show',f'{commit}:{src["path"]}'))!=src['sha256']:fail(f'candidate source hash mismatch: {src["path"]}')
 with (PACKET/'t168-independent-review-response-template.csv').open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
 row=next((r for r in rows if r['usage_id']=='U-APP-CLIPBOARD-DI-001'),None)
 if row is None or row['candidate_source_path']!=m['review_row']['source_path'] or row['candidate_source_sha256']!=m['review_row']['source_sha256']:fail('review-row source binding mismatch')
 if any(row.get(k,'') for k in row if k.startswith('reviewer_')):fail('reviewer-owned fields are unexpectedly populated in original template')
 report=m['report'];p=PACKET/'candidate-run'/report['path'];raw=p.read_bytes()
 if sha(raw)!=report['sha256'] or artifacts.get(report['path'])!=report['sha256']:fail('report digest is not bound to candidate capture')
 root=ET.fromstring(raw);suite=next((s for s in root.iter('testsuite') if s.attrib.get('name')==report['suite_name']),None)
 if suite is None or any(suite.attrib.get(k)!=str(report[k]) for k in ('tests','failures','errors','skipped')):fail('suite counters mismatch')
 cases=[x for x in suite.findall('testcase') if x.attrib.get('name')==report['direct_case']]
 if len(cases)!=1 or cases[0].find('failure') is not None or cases[0].find('error') is not None or cases[0].find('skipped') is not None:fail('direct DI test case missing or not passed')
 print(f'PASS candidate={commit[:8]} row=U-APP-CLIPBOARD-DI-001 suite_cases={report["tests"]} direct_case=1 report_digest=verified')
if __name__=='__main__':main()
