#!/usr/bin/env python3
"""Fail-closed verifier for T168 exact-candidate VaultViewModel heap evidence."""
import hashlib, json, pathlib, re, subprocess, sys, xml.etree.ElementTree as ET
PACKET=pathlib.Path(__file__).resolve().parent
REPO=PACKET.parents[3]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
 return h.hexdigest()
def req(ok,msg):
 if not ok: raise ValueError(msg)
def git_blob(commit,path): return subprocess.check_output(['git','-C',str(REPO),'show',f'{commit}:{path}'])
def verify():
 m=json.loads((PACKET/'evidence-manifest.json').read_text(encoding='utf-8'))
 c=m['candidate']; req(c['commit']=='0de10891578078bb1f527f825dcfa5c97d3b78af' and c['tree']=='1a6f7faf618622be1eddb57a4f1a0a307ff0ef37','candidate identity mismatch')
 req(subprocess.check_output(['git','-C',str(REPO),'rev-parse',c['commit']+'^{tree}'],text=True).strip()==c['tree'],'candidate tree mismatch')
 co=m['cohort']; req(hashlib.sha256(git_blob(c['commit'],co['source_path'])).hexdigest()==co['source_sha256'],'test source digest mismatch')
 req(hashlib.sha256(git_blob(c['commit'],co['analyzer_source_path'])).hexdigest()==co['analyzer_source_sha256'],'analyzer source digest mismatch')
 req(hashlib.sha256(git_blob(c['commit'],co['capture_script_path'])).hexdigest()==co['capture_script_sha256'],'capture procedure digest mismatch')
 raw=pathlib.Path(m['raw_artifacts']['directory']); req(raw.is_dir(),'restricted raw directory missing')
 acl=subprocess.run(['icacls',str(raw)],capture_output=True,text=True,check=True).stdout.lower()
 req(m['raw_artifacts']['acl_inheritance_disabled'] is True,'ACL inheritance not declared disabled')
 for principal in m['raw_artifacts']['acl_principals']: req(principal['identity'].lower() in acl and principal['rights']=='FullControl','expected restricted ACL principal missing')
 req(not any(x in acl for x in ('everyone:','builtin\\users:','authenticated users:')),'broad ACL principal present')
 req(len(m['raw_artifacts']['runs'])==2,'expected two device runs')
 for run in m['raw_artifacts']['runs']:
  api=run['device']['api_level']; tr=run['test_result']; req(api in (29,35),'unexpected API level')
  req(tr['status']=='Passed' and tr['tests']==1 and tr['failures']==0 and tr['errors']==0 and tr['skipped']==0 and tr['instrumentation_exit_code']==0,'instrumentation did not pass 1/1')
  summary=json.loads((PACKET/tr['capture_summary']).read_text(encoding='utf-8')); req(summary['runId']==run['run_id'] and summary['instrumentationExitCode']==0 and not summary['cleanupErrors'] and len(summary['stages'])==4,'capture summary incomplete')
  instr=(PACKET/tr['instrumentation_log']).read_text(encoding='utf-8'); req('OK (1 test)' in instr and 'FAILURES!!!' not in instr,'instrumentation transcript invalid')
  expected={'baseline','active','deleted','terminal'}; raws={x['stage']:x for x in tr['raw_artifacts']}; reports={x['stage']:x for x in tr['sanitized_analyses']}; req(set(raws)==expected and set(reports)==expected,'stage set mismatch')
  marker=raw/f"{run['run_id']}_expected-markers.txt"; req(marker.is_file() and sha(marker)==tr['expected_marker_dictionary_sha256'],'restricted marker dictionary hash mismatch')
  counts_by_stage={}
  for stage in expected:
   r=raws[stage]; f=raw/r['file']; req(f.is_file() and f.stat().st_size==r['bytes'] and sha(f)==r['sha256'],f'{api}/{stage} raw HPROF digest mismatch')
   report=reports[stage]; p=PACKET/report['path']; req(p.is_file() and p.stat().st_size==report['bytes'] and sha(p)==report['sha256'],f'{api}/{stage} analysis digest mismatch')
   body=p.read_text(encoding='utf-8'); req('B64:' not in body and 'CONTROL:' not in body,'marker value may have leaked')
   counts={int(n):int(v) for n,v in re.findall(r'^marker=(\d+) kind=[^ ]+ hits=\d+ rooted=(\d+)$',body,re.M)}
   req(set(counts)=={1,2,3,4},f'{api}/{stage} marker count set mismatch'); req(counts[4]>=1,f'{api}/{stage} positive control not rooted')
   if stage=='active': req(all(counts[n]>=1 for n in (1,2,3)),f'{api} active target not rooted')
   if stage in ('deleted','terminal'): req(all(counts[n]==0 for n in (1,2,3)),f'{api}/{stage} target still strongly rooted')
   counts_by_stage[stage]=counts
  req(run['device']['serial']==summary['serial'],'device serial mismatch')
 # APK digests bind the exact candidate build.
 for key in ('target_apk','android_test_apk'):
  b=m['build'][key]; p=pathlib.Path(m['build']['output_worktree'])/b['path']; req(len(b['sha256'])==64 and b['bytes']>0,'invalid APK identity'); req(p.is_file() and p.stat().st_size==b['bytes'] and sha(p)==b['sha256'],f'{key} digest mismatch')
 for dep in co['analyzer_runtime_dependencies']:
  req(len(dep['sha256'])==64 and dep['bytes']>0,'invalid analyzer dependency binding')
 cleanup=m['audit_package_cleanup']; req(sha(PACKET/cleanup['receipt'])==cleanup['sha256'],'audit package cleanup receipt digest mismatch')
 # No secret-bearing raw artifacts are in Git packet.
 req(not list(PACKET.rglob('*.hprof')),'raw HPROF in supplement')
 req(not list(PACKET.rglob('*expected-markers*')),'marker dictionary in supplement')
 sums=PACKET/'SHA256SUMS.txt'
 for line in sums.read_text(encoding='utf-8').splitlines():
  digest,rel=line.split('  ',1); p=PACKET/rel; req(p.is_file() and sha(p)==digest,f'supplement checksum mismatch: {rel}')
 req({line.split('  ',1)[1] for line in sums.read_text(encoding='utf-8').splitlines()}=={p.name for p in PACKET.iterdir() if p.is_file() and p.name!='SHA256SUMS.txt'},'checksum manifest coverage mismatch')
 print('PASS: exact candidate/source bindings, two 1/1 device captures, eight restricted HPROF hashes, eight sanitized analyses, active/deleted/terminal root criteria, ACL, privacy, and supplement checksums')
if __name__=='__main__':
 try: verify()
 except Exception as e: print(f'FAIL: {e}',file=sys.stderr); sys.exit(1)
