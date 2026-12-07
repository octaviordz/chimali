#!/usr/bin/env python3
"""Verify the exact-candidate UserPreferences schema/serializer navigation aid."""
import csv, hashlib, json, pathlib, re, sys, xml.etree.ElementTree as ET
HERE=pathlib.Path(__file__).resolve().parent
PACKET=HERE.parents[1]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 errors=[]
 evidence=json.loads((HERE/'evidence-manifest.json').read_text(encoding='utf-8'))
 summary=json.loads((PACKET/'packet-summary.json').read_text(encoding='utf-8'))
 manifest=json.loads((PACKET/'candidate-run'/'manifest.json').read_text(encoding='utf-8'))
 for key,expected in [('candidate_commit',summary['candidate_commit']),('candidate_tree',summary['candidate_tree']),('capture_run_id',summary['capture_run_id'])]:
  if evidence.get(key)!=expected: errors.append(f'{key} differs from packet summary')
 if manifest.get('run_id')!=evidence['capture_run_id'] or manifest.get('git',{}).get('source_commit')!=evidence['candidate_commit'] or manifest.get('git',{}).get('source_tree')!=evidence['candidate_tree']: errors.append('capture identity mismatch')
 src={}
 for key,record in evidence['candidate_sources'].items():
  path=(HERE/record['packet_copy']).resolve()
  if not path.is_relative_to(HERE.resolve()) or not path.is_file(): errors.append(f'{key}: candidate source copy missing/escaping'); continue
  src[key]=path.read_text(encoding='utf-8')
  if sha(path)!=record['sha256']: errors.append(f'{key}: source hash mismatch')
 model=src.get('model',''); proto=src.get('proto','')
 kotlin=[(int(n),name,typ) for n,name,typ in re.findall(r'@ProtoNumber\((\d+)\)\s*(?:@Req\([^\n]*\)\s*)?val\s+(\w+)\s*:\s*(\w+)',model)]
 proto_fields=[(typ,name,int(n)) for typ,name,n in re.findall(r'^\s*(int32|int64|bool|string|bytes)\s+(\w+)\s*=\s*(\d+)\s*;',proto,re.M)]
 type_map={'Int':'int32','Long':'int64','Boolean':'bool','String':'string'}
 def snake(name): return re.sub(r'(?<!^)(?=[A-Z])','_',name).lower()
 by_num={n:(typ,name) for typ,name,n in proto_fields}
 for n,name,typ in kotlin:
  if n<=8 and by_num.get(n)!=(type_map.get(typ),snake(name)): errors.append(f'field {n} name/type mismatch')
  if n>8 and n in by_num: errors.append(f'active Kotlin field {n} unexpectedly exists in proto')
 if [n for n,_,_ in kotlin]!=list(range(1,11)): errors.append('active Kotlin ProtoNumber set differs from 1..10')
 if sorted(by_num)!=list(range(1,9)): errors.append('proto field number set differs from 1..8')
 search=(HERE/'gradle-search.txt')
 if not search.is_file() or sha(search)!=evidence['build_wiring_search']['matches_sha256']: errors.append('Gradle search hash mismatch')
 else:
  text=search.read_text(encoding='utf-8')
  if 'protobuf-plugin = "0.9.4"' not in text or 'implementation(libs.kotlinx.serialization.protobuf)' not in text: errors.append('expected Gradle search findings missing')
  for forbidden in ('com.google.protobuf','libs.plugins.protobuf','protoc','src/main/proto','user_preferences.proto'):
   if forbidden in text: errors.append(f'unexpected build wiring token: {forbidden}')
 for test in evidence['captured_tests']:
  src_record=next((r for r in evidence['candidate_sources'].values() if r['repository_path']==test['test_source']),None)
  if not src_record or src_record['sha256']!=test['test_source_sha256']: errors.append(f"{test['suite_name']}: test source hash binding mismatch")
  report=(PACKET/test['report_path']).resolve()
  if not report.is_relative_to(PACKET.resolve()) or not report.is_file() or sha(report)!=test['report_sha256']: errors.append(f"{test['suite_name']}: report path/hash mismatch"); continue
  root=ET.parse(report).getroot(); suites=[root] if root.tag=='testsuite' else list(root.findall('.//testsuite'))
  counts={k:sum(int(s.get(k,0)) for s in suites) for k in ('tests','failures','errors','skipped')}
  if counts!={'tests':test['tests'],'failures':test['failures'],'errors':test['errors'],'skipped':test['skipped']} or test['passed']!=counts['tests']-counts['failures']-counts['errors']-counts['skipped']: errors.append(f"{test['suite_name']}: JUnit counters differ")
 if errors: print('\n'.join(errors)); return 1
 print(f"PASS: exact {evidence['candidate_commit'][:8]} source/run binding; {len(evidence['candidate_sources'])} source hashes; proto fields 1-8 match and active Kotlin fields 9-10 are absent; {sum(t['tests'] for t in evidence['captured_tests'])} captured tests and reports verified; no reviewer disposition asserted.")
 return 0
if __name__=='__main__': sys.exit(main())
