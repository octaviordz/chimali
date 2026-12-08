#!/usr/bin/env python3
"""Fail-closed verifier for candidate-bound Vault list lifecycle instrumentation evidence."""
import hashlib,json,pathlib,re,subprocess,sys
PACKET=pathlib.Path(__file__).resolve().parent
REPO=PACKET.parents[3]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
 return h.hexdigest()
def req(ok,msg):
 if not ok: raise ValueError(msg)
def verify():
 m=json.loads((PACKET/'evidence-manifest.json').read_text(encoding='utf-8'))
 c=m['candidate']; req(c['commit']=='0de10891578078bb1f527f825dcfa5c97d3b78af' and c['tree']=='1a6f7faf618622be1eddb57a4f1a0a307ff0ef37','candidate identity mismatch')
 req(subprocess.check_output(['git','-C',str(REPO),'rev-parse',c['commit']+'^{tree}'],text=True).strip()==c['tree'],'candidate tree mismatch')
 co=m['cohort']; req(set(co['usage_ids'])=={'U-VAULT-LIST-LIFECYCLE-001','U-VAULT-LIST-LIFECYCLE-ANDROID-TEST-001','U-VAULT-NAV-OWNER-TEST-001'},'unexpected usage row mapping'); req(len(co['covered_methods'])==7,'expected seven covered parameterized methods'); source=subprocess.check_output(['git','-C',str(REPO),'show',f"{c['commit']}:{co['source_path']}"]); req(hashlib.sha256(source).hexdigest()==co['source_sha256'],'candidate test source digest mismatch')
 events=(PACKET/m['evidence']['runner_event_file']).read_text(encoding='utf-8').splitlines(); req(sha(PACKET/m['evidence']['runner_event_file'])==m['evidence']['runner_event_sha256'],'runner event digest mismatch'); req(len(events)==m['evidence']['runner_event_count']==44,'expected 44 filtered runner events')
 req(any('run started: 21 tests' in x for x in events),'runner did not start 21 tests'); req(any('run finished: 21 tests, 0 failed, 0 ignored' in x for x in events),'runner summary is not 21/0/0')
 req(sum('): started:' in x for x in events)==21 and sum('): finished:' in x for x in events)==21,'per-case event count mismatch')
 req(not any('failed:' in x.lower() or 'failure:' in x.lower() for x in events),'failure event present')
 for method in co['covered_methods']:
  for parameter in ('PASSWORD','CREDIT_CARD','NOTE'):
   found=[x for x in events if f'{method}[{parameter}]' in x]
   req(len(found)==2 and '): started:' in found[0] and '): finished:' in found[1],f'{method}[{parameter}] missing start/finish')
 gradle=PACKET/'gradle-run.txt'; req(sha(gradle)==m['evidence']['gradle_run_sha256'],'Gradle receipt digest mismatch'); body=gradle.read_text(encoding='utf-8'); req('Gradle exit code: 0' in body and 'Running tests on devices: Mi A2 - 10' in body and 'BUILD SUCCESSFUL' in body,'Gradle connected task receipt invalid')
 req(m['evidence']['clipboard_read_or_written'] is False and m['evidence']['raw_hprof_in_packet'] is False,'privacy scope flags incorrect')
 device=json.loads((PACKET/m['evidence']['device_package_check']).read_text(encoding='utf-8')); req(device['device']=='2ac6876' and device['test_target_present_after_run'] is False and device['test_runner_package_present_after_run'] is False,'test package cleanup check failed')
 req(not list(PACKET.rglob('*.hprof')),'unexpected HPROF in supplement')
 sums=PACKET/'SHA256SUMS.txt'; rows=sums.read_text(encoding='utf-8').splitlines();
 for line in rows:
  digest,name=line.split('  ',1); p=PACKET/name; req(p.is_file() and sha(p)==digest,f'checksum mismatch: {name}')
 req({x.split('  ',1)[1] for x in rows}=={p.name for p in PACKET.iterdir() if p.is_file() and p.name!='SHA256SUMS.txt'},'checksum manifest coverage mismatch')
 print('PASS: exact candidate/source, 21/0/0 runner result, 3 target lifecycle variants, API29 device receipt, clipboard/privacy scope, and checksums')
if __name__=='__main__':
 try: verify()
 except Exception as e: print(f'FAIL: {e}',file=sys.stderr); sys.exit(1)

