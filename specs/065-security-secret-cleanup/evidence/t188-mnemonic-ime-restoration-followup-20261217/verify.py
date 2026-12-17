import argparse,hashlib,json,pathlib,subprocess,xml.etree.ElementTree as ET

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def git(r,*a): return subprocess.check_output(['git','-C',str(r),*a]).decode().strip()
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--repository',required=True); repo=pathlib.Path(ap.parse_args().repository); p=pathlib.Path(__file__).resolve().parent; pr=json.loads((p/'provenance.json').read_text()); c=pr['candidate']['commit']
 for rev,key in [(c,'commit'),(c+'^{tree}','tree'),(c+'^','parent')]:
  if git(repo,'rev-parse',rev)!=pr['candidate'][key]: raise SystemExit(f'FAIL identity {key}')
 sums={}
 for line in (p/'SHA256SUMS.txt').read_text().splitlines(): h,n=line.split('  ',1); sums[n]=h
 files={x.relative_to(p).as_posix() for x in p.rglob('*') if x.is_file() and x.name!='SHA256SUMS.txt'}
 if files!=set(sums): raise SystemExit('FAIL manifest file set')
 for n,h in sums.items():
  if sha(p/n)!=h: raise SystemExit(f'FAIL hash {n}')
 for s in pr['sources']:
  if git(repo,'rev-parse',f"{c}:{s['path']}")!=s['git_blob'] or sha(p/'source'/s['path'])!=s['sha256']: raise SystemExit(f"FAIL source {s['path']}")
 rp=p/pr['run']['junitPath']; lp=p/pr['run']['gradleLogPath']
 if sha(rp)!=pr['run']['junitSha256'] or sha(lp)!=pr['run']['gradleLogSha256']: raise SystemExit('FAIL run artifact digest')
 r=ET.parse(rp).getroot()
 if [r.attrib.get(k) for k in ('tests','failures','errors','skipped')]!=['1','0','0','0']: raise SystemExit('FAIL JUnit totals')
 if not any(x.attrib.get('name')==pr['run']['result']['case'] for x in r.findall('.//testcase')): raise SystemExit('FAIL test case absent')
 if pr['run']['device']['defaultInputMethod']!='com.android.inputmethod.latin/.LatinIME': raise SystemExit('FAIL IME binding')
 print(f"PASS: candidate/tree/parent, {len(sums)} hashes, {len(pr['sources'])} Git-bound sources, one API 35 LatinIME test passed")
if __name__=='__main__': main()
