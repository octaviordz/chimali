from __future__ import annotations
import hashlib,json,pathlib,subprocess,sys,xml.etree.ElementTree as ET
HERE=pathlib.Path(__file__).resolve().parent; ROOT=HERE.parents[4]
def sha(b:bytes)->str:return hashlib.sha256(b).hexdigest()
def read(p:pathlib.Path):return json.loads(p.read_text(encoding='utf-8-sig'))
def git(*args):return subprocess.check_output(['git','-C',str(ROOT),*args],stderr=subprocess.DEVNULL).decode().strip()
def main():
 m=read(HERE/'diagnostic-evidence-manifest.json'); c=m['candidate']
 if git('rev-parse',f"{c['commit']}^{{tree}}")!=c['tree']:raise ValueError('candidate commit/tree mismatch')
 if m['build']['candidateProductSourceDelta']!='none under app/, core/, feature/ between candidate and build commit':raise ValueError('candidate/build source relationship not declared')
 if git('diff','--quiet',c['commit'],m['build']['commit'],'--','app','core','feature')!='':raise ValueError('app/core/feature source changed since candidate')
 for path,digest in m['sourceBindings'].items():
  blob=subprocess.check_output(['git','-C',str(ROOT),'show',f"{c['commit']}:{path}"])
  if sha(blob)!=digest:raise ValueError(f'candidate source mismatch: {path}')
 expected={('diagnosticDebug','api29-mia2','directPerformanceLogcatSinkEmitsOnlyFixedOperationAndTimingFields'),('diagnosticDebug','api35-atd','directPerformanceLogcatSinkEmitsOnlyFixedOperationAndTimingFields'),('diagnosticRelease','api29-mia2','diagnosticReleaseSuppressesDirectPerformanceLogcat'),('diagnosticRelease','api35-atd','diagnosticReleaseSuppressesDirectPerformanceLogcat'),('diagnosticDebug','api29-mia2','deniedPermissionWarningOmitsSyntheticKeyFromLogcat'),('diagnosticDebug','api35-atd','deniedPermissionWarningOmitsSyntheticKeyFromLogcat')}
 actual=set()
 for t in m['tests']:
  actual.add((t['variant'],t['device'],t['testMethod']))
  x=ET.parse(HERE/t['report']).getroot(); case=x.find('testsuite/testcase')
  if any(int(x.attrib[k])!=v for k,v in [('tests',1),('failures',0),('errors',0),('skipped',0)]):raise ValueError(f'failed test report: {t["report"]}')
  expected_class='com.chimali.security.MainActivityPermissionDiagnosticInstrumentedTest' if t['testMethod']=='deniedPermissionWarningOmitsSyntheticKeyFromLogcat' else 'com.chimali.security.DirectFidoPerformanceLogcatPrivacyTest'
  if case is None or case.attrib.get('name')!=t['testMethod'] or case.attrib.get('classname')!=expected_class:raise ValueError(f'unexpected testcase: {t["report"]}')
  if sha((HERE/t['report']).read_bytes())!=t['reportSha256']:raise ValueError(f'report digest mismatch: {t["report"]}')
 if actual!=expected:raise ValueError('expected six diagnostic test/cohort results')
 for item in m['build']['apkSha256'].values():
  f=ROOT/item['path']
  if f.exists() and sha(f.read_bytes())!=item['sha256']:raise ValueError(f'local APK digest mismatch: {item["path"]}')
 if not m['deviceCleanupVerified'] or any(not p['pmPathAbsent'] or not p['pmListAbsent'] for d in m['deviceCleanup'] for p in d['packages']):raise ValueError('diagnostic audit package cleanup not verified')
 sums={}
 for line in (HERE/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():d,n=line.split('  ',1);sums[n]=d
 expected_files={p.name for p in HERE.iterdir() if p.is_file() and p.name!='SHA256SUMS.txt'}
 if set(sums)!=expected_files:raise ValueError('checksum file set mismatch')
 for n,d in sums.items():
  if sha((HERE/n).read_bytes())!=d:raise ValueError(f'checksum mismatch: {n}')
 print('PASS: candidate-bound diagnostic Logcat tests (6/6 across API 29 and 35), source/build identity, report hashes, APK digests when local, package absence, and artifact checksums')
if __name__=='__main__':
 try:main()
 except (OSError,ValueError,KeyError,subprocess.CalledProcessError,ET.ParseError) as e:print(f'ERROR: {e}',file=sys.stderr);raise SystemExit(1)
