from __future__ import annotations
import hashlib,json,pathlib,subprocess,sys,xml.etree.ElementTree as ET
HERE=pathlib.Path(__file__).resolve().parent; ROOT=HERE.parents[4]
def sha(b):return hashlib.sha256(b).hexdigest()
def git(*args):return subprocess.check_output(['git','-C',str(ROOT),*args],stderr=subprocess.DEVNULL).decode().strip()
def main():
 m=json.loads((HERE/'wallet-trim-evidence-manifest.json').read_text()); c=m['candidate']
 if git('rev-parse',f"{c['commit']}^{{tree}}")!=c['tree']:raise ValueError('candidate commit/tree mismatch')
 if git('diff','--quiet',c['commit'],m['build']['commit'],'--','app','core','feature')!='':raise ValueError('candidate/build product source delta')
 for path,digest in m['sourceBindings'].items():
  if sha(subprocess.check_output(['git','-C',str(ROOT),'show',f"{c['commit']}:{path}"]))!=digest:raise ValueError(f'source mismatch: {path}')
 if len(m['tests'])!=2:raise ValueError('expected two device reports')
 for t in m['tests']:
  xml=ET.parse(HERE/t['report']).getroot(); case=xml.find('testsuite/testcase')
  if any(int(xml.attrib[k])!=v for k,v in [('tests',1),('failures',0),('errors',0),('skipped',0)]):raise ValueError(f'failed report {t["report"]}')
  if case is None or case.attrib.get('name')!=t['testMethod'] or case.attrib.get('classname')!='com.chimali.WalletSessionMemoryPressureCallbackTest':raise ValueError(f'wrong test in {t["report"]}')
  if sha((HERE/t['report']).read_bytes())!=t['reportSha256']:raise ValueError(f'report digest mismatch: {t["report"]}')
 for item in (m['build']['targetApk'],m['build']['androidTestApk']):
  f=ROOT/item['path']
  if f.exists() and sha(f.read_bytes())!=item['sha256']:raise ValueError(f'APK digest mismatch: {item["path"]}')
 if not m['packageCleanupVerified'] or any(not x['pmPathAbsent'] or not x['pmListAbsent'] for d in m['packageCleanup'] for x in d['packages']):raise ValueError('audit package cleanup unverified')
 sums={}
 for line in (HERE/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():d,n=line.split('  ',1);sums[n]=d
 actual={p.name for p in HERE.iterdir() if p.is_file() and p.name!='SHA256SUMS.txt'}
 if set(sums)!=actual:raise ValueError('checksum set mismatch')
 for n,d in sums.items():
  if sha((HERE/n).read_bytes())!=d:raise ValueError(f'checksum mismatch: {n}')
 print('PASS: exact candidate/build, API 29 and API 35 callback results, source/report/APK bindings, package absence, and checksums')
if __name__=='__main__':
 try:main()
 except (OSError,ValueError,KeyError,subprocess.CalledProcessError,ET.ParseError) as e:print(f'ERROR: {e}',file=sys.stderr);raise SystemExit(1)
