from pathlib import Path
import argparse,csv,hashlib,json,subprocess,xml.etree.ElementTree as ET
p=Path(__file__).resolve().parent; a=argparse.ArgumentParser();a.add_argument('--repository',required=True);repo=Path(a.parse_args().repository).resolve()
manifest={}
for line in (p/'SHA256SUMS.txt').read_text().splitlines(): d,r=line.split('  ',1);manifest[r]=d
for r,d in manifest.items():
 f=p/r
 if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()!=d:raise SystemExit('FAIL manifest '+r)
i=json.loads((p/'candidate.json').read_text()); tree=subprocess.check_output(['git','-C',str(repo),'rev-parse',f"{i['commit']}^{{tree}}"],text=True).strip()
if tree!=i['tree']:raise SystemExit('FAIL tree')
with (p/'source-bindings.csv').open(newline='',encoding='utf-8') as f: rows=list(csv.DictReader(f))
for r in rows:
 b=subprocess.check_output(['git','-C',str(repo),'show',f"{i['commit']}:{r['path']}"]);blob=subprocess.check_output(['git','-C',str(repo),'rev-parse',f"{i['commit']}:{r['path']}"],text=True).strip()
 if blob!=r['git_blob'] or hashlib.sha256(b).hexdigest()!=r['sha256'] or len(b)!=int(r['bytes']):raise SystemExit('FAIL source '+r['path'])
x=ET.parse(p/'test-result.xml').getroot()
if x.tag!='testsuite' or x.attrib.get('name')!='com.chimali.fido2.data.repository.UserConsentRepositoryImplTest' or tuple(x.attrib.get(k) for k in ('tests','failures','errors','skipped'))!=('9','0','0','0'):raise SystemExit('FAIL JUnit')
names={e.attrib.get('name','') for e in x.findall('testcase')}
if not any('borrowed input owner' in n for n in names) or not any('independent caller-owned' in n for n in names):raise SystemExit('FAIL ownership tests missing')
log=(p/'gradle-run.txt').read_text(errors='replace')
if 'BUILD SUCCESSFUL' not in log or ':feature:fido2:testAndroidHostTest' not in log:raise SystemExit('FAIL Gradle run log')
print(f'PASS: {len(manifest)} manifest entries; {len(rows)} source bindings; {len(names)} tests passed; candidate {i["commit"][:7]} / {tree[:7]}')
