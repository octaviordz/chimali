#!/usr/bin/env python3
import hashlib,json,pathlib,subprocess,xml.etree.ElementTree as ET
P=pathlib.Path(__file__).resolve().parent
ROOT=P.parents[4]
def sha(b): return hashlib.sha256(b).hexdigest()
def fail(s): raise SystemExit('FAIL: '+s)
m=json.loads((P/'evidence-manifest.json').read_text(encoding='utf-8'))
commit='43aa3a965b52057f4b89d10d092785c314a3c180'; tree='285b69ea6f8b88d1d412057e5ca4cb12207ce085'
if m['candidate_commit']!=commit or m['candidate_tree']!=tree: fail('candidate identity mismatch')
if subprocess.check_output(['git','-C',str(ROOT),'rev-parse',f'{commit}^{{tree}}'],text=True).strip()!=tree: fail('candidate tree does not resolve')
s=m['source']; blob=subprocess.check_output(['git','-C',str(ROOT),'rev-parse',f"{commit}:{s['path']}"],text=True).strip()
raw=subprocess.check_output(['git','-C',str(ROOT),'show',f"{commit}:{s['path']}"])
if blob!=s['git_blob'] or sha(raw)!=s['sha256']: fail('test source binding mismatch')
for ent in [m['invocation'],{'path':m['invocation']['output_path'],'sha256':m['invocation']['output_sha256']}]:
 p=P/ent['path']
 if not p.is_file() or sha(p.read_bytes())!=ent['sha256']: fail('invocation digest mismatch: '+ent['path'])
text=(P/m['invocation']['output_path']).read_text(encoding='utf-8',errors='replace')
if m['invocation']['exit_code']!=0 or 'BUILD SUCCESSFUL' not in text: fail('Gradle task was not successful')
if 'Running tests on devices: dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15, Mi A2 - 10' not in text: fail('both selected devices are not recorded')
if m['test_class']!='com.chimali.feature.vault.ui.SensitiveDetailScreenDisposalTest': fail('test class mismatch')
if len(m['reports'])!=2: fail('expected one report for each selected device')
for r in m['reports']:
 p=P/r['path']
 if not p.is_file() or sha(p.read_bytes())!=r['sha256'] or p.stat().st_size!=r['size_bytes']: fail('report file mismatch: '+r['path'])
 x=ET.parse(p).getroot(); suite=x.find('testsuite') if x.tag=='testsuites' else x
 counts={k:int(suite.attrib[k]) for k in ['tests','failures','errors','skipped']}
 if suite.attrib.get('name')!=m['test_class'] or counts!=r['counts'] or counts!={'tests':6,'failures':0,'errors':0,'skipped':0}: fail('report counts/class mismatch: '+r['device_id'])
 cases=[t.attrib['name'] for t in suite.findall('testcase')]
 if sorted(cases)!=sorted(r['test_cases']) or len(cases)!=6: fail('test cases mismatch: '+r['device_id'])
expected={x.relative_to(P).as_posix() for x in P.rglob('*') if x.is_file() and x.name!='SHA256SUMS.txt'}
records={}
for line in (P/'SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines():
 h,n=line.split(' *',1); records[n]=h
if set(records)!=expected: fail('checksum file set mismatch')
for n,h in records.items():
 if sha((P/n).read_bytes())!=h: fail('checksum mismatch: '+n)
print('PASS: exact 43aa source/tree; physical Mi A2 API 29 and API 35 ATD; 6/6 synthetic disposal cases per device; reports, invocation, and checksums bound')
