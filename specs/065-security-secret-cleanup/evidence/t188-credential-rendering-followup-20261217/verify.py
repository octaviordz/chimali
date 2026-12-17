import argparse,hashlib,json,pathlib,subprocess,xml.etree.ElementTree as ET

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def git(r,*a): return subprocess.check_output(['git','-C',str(r),*a]).decode().strip()
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--repository',required=True); repo=pathlib.Path(ap.parse_args().repository); p=pathlib.Path(__file__).resolve().parent
 provenance=json.loads((p/'provenance.json').read_text())
 candidate=provenance['candidate']['commit']
 for rev,key in [(candidate,'commit'),(candidate+'^{tree}','tree'),(candidate+'^','parent')]:
  got=git(repo,'rev-parse',rev)
  if got!=json.loads((p/'provenance.json').read_text())['candidate'][key]: raise SystemExit(f'FAIL identity {key}: {got}')
 sums={}
 for line in (p/'SHA256SUMS.txt').read_text().splitlines(): h,n=line.split('  ',1); sums[n]=h
 files={x.relative_to(p).as_posix() for x in p.rglob('*') if x.is_file() and x.name!='SHA256SUMS.txt'}
 if files!=set(sums): raise SystemExit('FAIL manifest file set')
 for n,h in sums.items():
  if sha(p/n)!=h: raise SystemExit(f'FAIL hash {n}')
 prov=json.loads((p/'provenance.json').read_text())
 for s in prov['sources']:
  if git(repo,'rev-parse',f"{prov['candidate']['commit']}:{s['path']}")!=s['git_blob'] or sha(p/'source'/s['path'])!=s['sha256']: raise SystemExit(f"FAIL source {s['path']}")
 provenance=json.loads((p/'provenance.json').read_text())
 report_path=next((p/'run').glob('TEST-*.xml'))
 if sha(report_path)!=provenance['run']['junit_sha256']: raise SystemExit('FAIL JUnit digest')
 log_path=p/provenance['run']['gradle_log_path']
 if sha(log_path)!=provenance['run']['gradle_log_sha256']: raise SystemExit('FAIL Gradle log digest')
 report=ET.parse(report_path).getroot()
 if [report.attrib.get(k) for k in ('tests','failures','errors','skipped')]!=['4','0','0','0']: raise SystemExit('FAIL JUnit totals')
 cases={x.attrib.get('name') for x in report.findall('.//testcase')}
 if 'credentialReplacementAndCompositionDisposalUpdateAccessibleContent' not in cases: raise SystemExit('FAIL new test missing')
 print(f"PASS: exact candidate/tree/parent, {len(sums)} artifact hashes, {len(prov['sources'])} Git-bound source snapshots, API 35 JUnit 4/4")
if __name__=='__main__': main()
