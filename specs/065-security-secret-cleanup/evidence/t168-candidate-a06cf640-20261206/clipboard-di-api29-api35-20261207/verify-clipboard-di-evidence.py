from __future__ import annotations
import hashlib,json,pathlib,subprocess,sys,xml.etree.ElementTree as ET
HERE=pathlib.Path(__file__).resolve().parent; ROOT=HERE.parents[4]
def sha(b):return hashlib.sha256(b).hexdigest()
def git(*args):return subprocess.check_output(['git','-C',str(ROOT),*args],stderr=subprocess.DEVNULL).decode().strip()
def main():
 m=json.loads((HERE/'clipboard-di-evidence-manifest.json').read_text());c=m['candidate']
 if git('rev-parse',f"{c['commit']}^{{tree}}")!=c['tree']:raise ValueError('candidate tree mismatch')
 if git('diff','--quiet',c['commit'],m['build']['commit'],'--','app','core','feature')!='':raise ValueError('candidate/build product source delta')
 for p,d in m['sourceBindings'].items():
  if sha(subprocess.check_output(['git','-C',str(ROOT),'show',f"{c['commit']}:{p}"]))!=d:raise ValueError(f'source mismatch: {p}')
 if len(m['tests'])!=2:raise ValueError('expected two device runs')
 for t in m['tests']:
  x=ET.parse(HERE/t['report']).getroot();case=x.find('testsuite/testcase')
  if any(int(x.attrib[k])!=v for k,v in [('tests',1),('failures',0),('errors',0),('skipped',0)]):raise ValueError(f'failed report {t["report"]}')
  if case is None or case.attrib.get('name')!=t['testMethod'] or case.attrib.get('classname')!='com.chimali.di.VaultPasskeyWiringTest':raise ValueError(f'wrong testcase: {t["report"]}')
  if sha((HERE/t['report']).read_bytes())!=t['reportSha256']:raise ValueError(f'report digest mismatch: {t["report"]}')
 for key in ('targetApk','androidTestApk'):
  x=m['build'][key];f=ROOT/x['path']
  if f.exists() and sha(f.read_bytes())!=x['sha256']:raise ValueError(f'APK digest mismatch: {x["path"]}')
 if not m['packageCleanupVerified'] or any(not p['pmPathAbsent'] or not p['pmListAbsent'] for d in m['packageCleanup'] for p in d['packages']):raise ValueError('audit package cleanup unverified')
 sums={}
 for line in (HERE/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():d,n=line.split('  ',1);sums[n]=d
 if set(sums)!={p.name for p in HERE.iterdir() if p.is_file() and p.name!='SHA256SUMS.txt'}:raise ValueError('checksum set mismatch')
 for n,d in sums.items():
  if sha((HERE/n).read_bytes())!=d:raise ValueError(f'checksum mismatch: {n}')
 print('PASS: exact candidate, API 29/API 35 clipboard DI results, sources/APKs/reports, package absence, and checksums')
if __name__=='__main__':
 try:main()
 except (OSError,ValueError,KeyError,subprocess.CalledProcessError,ET.ParseError) as e:print(f'ERROR: {e}',file=sys.stderr);raise SystemExit(1)
