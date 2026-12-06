#!/usr/bin/env python3
"""Verify the exact-candidate T168 process restart evidence supplement."""
import hashlib,json,pathlib,subprocess,sys
ROOT=pathlib.Path(__file__).resolve().parent
SUMS=ROOT/'SHA256SUMS.txt'
def fail(msg): print(f'ERROR: {msg}',file=sys.stderr);raise SystemExit(1)
def digest(data):return hashlib.sha256(data).hexdigest()
def git(*args):return subprocess.run(['git',*args],check=True,capture_output=True,text=True).stdout.strip()
def main():
 listed=set()
 for line in SUMS.read_text().splitlines():
  parts=line.split(None,1)
  if len(parts)!=2 or len(parts[0])!=64:fail('malformed checksum entry')
  expected,name=parts[0].lower(),parts[1].strip().lstrip('*')
  if pathlib.PurePath(name).name!=name or name in listed or name==SUMS.name:fail('unsafe or duplicate checksum path')
  listed.add(name);p=ROOT/name
  if not p.is_file() or digest(p.read_bytes())!=expected:fail(f'checksum mismatch: {name}')
 expected={p.name for p in ROOT.iterdir() if p.is_file() and p.name!=SUMS.name}
 if listed!=expected:fail('checksum index does not cover exactly the evidence files')
 m=json.loads((ROOT/'evidence-manifest.json').read_text());c=m['candidate'];commit=c['commit']
 if commit!='2456a2254ef597ccd63e5e34af9626a04c869720' or git('rev-parse',f'{commit}^{{tree}}')!=c['tree']:fail('candidate identity mismatch')
 checkout=m['executionCheckout']['commit'];changed=git('diff','--name-only',commit,checkout).splitlines()
 if len(changed)!=m['executionCheckout']['changedPathCountFromCandidate'] or any(not x.startswith('specs/') for x in changed):fail('execution checkout is not a specs-only overlay')
 for source in m['sourceBindings']:
  raw=subprocess.run(['git','show',f'{commit}:{source["path"]}'],check=True,capture_output=True).stdout
  if digest(raw)!=source['sha256']:fail(f'candidate source hash mismatch: {source["path"]}')
 run=m['run'];raw=(ROOT/run['transcript']).read_bytes()
 if digest(raw)!=run['transcriptSha256']:fail('transcript digest mismatch')
 out=raw.decode('utf-8-sig',errors='replace')
 if out.count('OK (1 test)')!=2 or out.count('com.chimali.ProductionAppProcessRestartTest:.')<2:fail('expected two passing single-test phases')
 if 'Production app-process recovery passed with a synthetic P-256 credential.' not in out or 'SCRIPT_SUCCESS=True' not in out or 'LAST_NATIVE_EXIT_CODE=0' not in out:fail('runner success markers missing')
 if run['phases']!=[{'method':'registerSyntheticCredentialInProductionAppProcess','tests':1,'passed':1,'failures':0,'errors':0},{'method':'recoverAndSignInFreshProductionAppProcess','tests':1,'passed':1,'failures':0,'errors':0}]:fail('phase summary mismatch')
 p=ROOT/m['cleanup']['observation'];obs=p.read_bytes()
 if digest(obs)!=m['cleanup']['observationSha256']:fail('package check digest mismatch')
 d=json.loads(obs);checks={x['name']:x for x in d['checks']}
 if checks['api_level']['output']!=['29'] or checks['model']['output']!=['Mi A2'] or checks['target_package']['output'] or checks['test_package']['output']:fail('device/API/package absence check mismatch')
 if not m['cleanup']['targetPackageAbsentAfterRun'] or not m['cleanup']['testPackageAbsentAfterRun']:fail('cleanup fields are not verified')
 repo=pathlib.Path(git('rev-parse','--show-toplevel'))
 for apk in m['builtApksNotCopied']:
  p=repo/apk['path']
  if p.is_file() and (p.stat().st_size!=apk['sizeBytes'] or digest(p.read_bytes())!=apk['sha256']):fail(f'APK digest mismatch: {apk["path"]}')
 lim=m['limits']
 if not lim['shrunkDebugIsDebuggableAndR8OptimizationObfuscationDisabled'] or lim['productionR8OrSigningProven']:fail('release/R8 limitation was not preserved')
 print(f'PASS candidate={commit[:8]} device={m["device"]["serial"]} phases=2 passed=2 cleanup=verified')
if __name__=='__main__':main()
