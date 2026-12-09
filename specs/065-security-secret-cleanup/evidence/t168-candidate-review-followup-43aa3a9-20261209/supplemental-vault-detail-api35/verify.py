#!/usr/bin/env python3
import hashlib,json,pathlib,subprocess,xml.etree.ElementTree as ET
P=pathlib.Path(__file__).resolve().parent;ROOT=P.parents[4]
def sha(b):return hashlib.sha256(b).hexdigest()
def fail(s):raise SystemExit('FAIL: '+s)
m=json.loads((P/'evidence-manifest.json').read_text(encoding='utf-8'))
if m['candidate_commit']!='43aa3a965b52057f4b89d10d092785c314a3c180' or m['candidate_tree']!='285b69ea6f8b88d1d412057e5ca4cb12207ce085':fail('candidate identity mismatch')
if subprocess.check_output(['git','-C',str(ROOT),'rev-parse',f"{m['candidate_commit']}^{{tree}}"],text=True).strip()!=m['candidate_tree']:fail('candidate tree does not resolve')
s=m['source'];blob=subprocess.check_output(['git','-C',str(ROOT),'rev-parse',f"{m['candidate_commit']}:{s['path']}"],text=True).strip();raw=subprocess.check_output(['git','-C',str(ROOT),'show',f"{m['candidate_commit']}:{s['path']}"])
if blob!=s['git_blob'] or sha(raw)!=s['sha256']:fail('test source binding mismatch')
for key in ['report','invocation']:
 ent=m[key] if key=='invocation' else m[key]
 path=P/ent['path']
 if not path.is_file() or sha(path.read_bytes())!=ent['sha256']:fail(key+' digest mismatch')
if sha((P/m['invocation']['output_path']).read_bytes())!=m['invocation']['output_sha256']:fail('Gradle output digest mismatch')
report=ET.parse(P/m['report']['path']).getroot();suite=report.find('testsuite') if report.tag=='testsuites' else report
counts={k:int(suite.attrib[k]) for k in ['tests','failures','errors','skipped']}
if suite.attrib.get('name')!=m['test_class'] or counts!=m['report']['counts'] or counts!={'tests':6,'failures':0,'errors':0,'skipped':0}:fail('instrumentation report counts/class mismatch')
cases=[x.attrib['name'] for x in suite.findall('testcase')]
if sorted(cases)!=sorted(m['report']['test_cases']) or len(cases)!=6:fail('test case list mismatch')
text=(P/m['invocation']['output_path']).read_text(encoding='utf-8',errors='replace')
if 'Running tests on devices: dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15' not in text or 'BUILD SUCCESSFUL' not in text:fail('device/task success markers absent')
expected={x.relative_to(P).as_posix() for x in P.rglob('*') if x.is_file() and x.name!='SHA256SUMS.txt'}
records={}
for line in (P/'SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines():
 h,n=line.split(' *',1);records[n]=h
if set(records)!=expected:fail('SHA256SUMS coverage mismatch')
for n,h in records.items():
 if sha((P/n).read_bytes())!=h:fail('checksum mismatch: '+n)
print('PASS: exact 43aa source/tree; API 35 ATD; 6 disposal tests passed; report, invocation, source and checksums bound')
