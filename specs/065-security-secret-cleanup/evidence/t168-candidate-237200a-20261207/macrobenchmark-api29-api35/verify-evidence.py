from pathlib import Path
import csv,hashlib,json,os,subprocess,sys,xml.etree.ElementTree as ET
P=Path(__file__).resolve().parent
REPO=P.parents[4]
def fail(msg): print('FAIL:',msg); return 1
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 m=json.loads((P/'evidence-manifest.json').read_text(encoding='utf-8'))
 packet=P.parent/'review-packet'
 s=json.loads((packet/'packet-summary.json').read_text(encoding='utf-8'))
 if (m['candidateCommit'],m['candidateTree'],m['canonicalCaptureRunId'])!=(s['candidate_commit'],s['candidate_tree'],s['capture_run_id']): return fail('packet identity mismatch')
 git_commit=subprocess.check_output(['git','-C',str(REPO),'rev-parse','HEAD'],text=True).strip()
 git_tree=subprocess.check_output(['git','-C',str(REPO),'rev-parse','HEAD^{tree}'],text=True).strip()
 if (git_commit,git_tree)!=(m['candidateCommit'],m['candidateTree']): return fail('worktree HEAD is not exact candidate')
 inv=json.loads((packet/'t168-candidate-source-inventory.json').read_text(encoding='utf-8-sig'))
 inventory={x['path']:x['sha256'] for x in inv['files']}
 for x in m['candidateSources']:
  if inventory.get(x['path'])!=x['sha256'] or x['candidateInventorySha256']!=x['sha256']: return fail('source inventory mismatch: '+x['path'])
  if sha(REPO/x['path'])!=x['sha256']: return fail('working source hash mismatch: '+x['path'])
 artifact_map={x['path']:x['sha256'] for x in m['artifacts']}
 listed=set()
 for line in (P/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
  digest,rel=line.split('  ',1); f=(P/rel).resolve()
  if P.resolve() not in f.parents or not f.is_file() or sha(f)!=digest: return fail('checksum mismatch: '+rel)
  listed.add(rel)
 actual={p.relative_to(P).as_posix() for p in P.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt'}
 if listed!=actual: return fail('supplement SHA file set differs')
 for rel,digest in artifact_map.items():
  f=(P/rel).resolve()
  if P.resolve() not in f.parents or not f.is_file() or sha(f)!=digest: return fail('artifact mismatch: '+rel)
 api29=ET.parse(P/'api29-mi-a2-result.xml').getroot().find('.//testsuite')
 api35=ET.parse(P/'api35-atd-result.xml').getroot().find('.//testsuite')
 if api29 is None or (api29.get('tests'),api29.get('failures'),api29.get('errors'),api29.get('skipped'))!=('1','0','0','0'): return fail('API 29 test report mismatch')
 if api35 is None or (api35.get('tests'),api35.get('failures'),api35.get('errors'),api35.get('skipped'))!=('1','1','0','0'): return fail('API 35 test report mismatch')
 if 'Observed no expect/actual slices in trace' not in ''.join(api35.itertext()): return fail('API 35 failure reason mismatch')
 mj=json.loads((P/'api29-mi-a2-metrics.json').read_text(encoding='utf-8'))['benchmarks'][0]
 if mj['metrics']['frameCount']['runs']!=m['runs'][0]['iterations'] or len(mj['metrics']['frameCount']['runs'])!=5: return fail('API 29 frameCount runs mismatch')
 for k,v in m['runs'][0]['frameDurationCpuMsPercentiles'].items():
  if abs(mj['sampledMetrics']['frameDurationCpuMs'][k]-v)>1e-9: return fail('API 29 percentile mismatch: '+k)
 traces=sorted((P/'traces').glob('*.perfetto-trace'))
 if len(traces)!=5 or len(traces)!=m['runs'][0]['traceCount']: return fail('API 29 trace count mismatch')
 pkg=(P/'package-cleanup-check.txt').read_text(encoding='utf-8')
 if 'com.chimali.benchmark present=false' not in pkg or 'com.chimali.macrobenchmark present=false' not in pkg: return fail('isolated package cleanup not confirmed')
 for a in m['apkFingerprints']:
  f=REPO/a['path']
  if not f.is_file() or sha(f)!=a['sha256']: return fail('benchmark APK fingerprint mismatch: '+a['path'])
 if m['variant']['productionSigningOrR8Claim'] is not False or m['gradleTaskExitCode']!=1: return fail('scope/task result mismatch')
 print('PASS: exact candidate 237200aa; API 29 1/1 with five trace-backed iterations; API 35 failure preserved; source/APK hashes, package cleanup, and supplement checksums verified.')
 return 0
if __name__=='__main__': sys.exit(main())
