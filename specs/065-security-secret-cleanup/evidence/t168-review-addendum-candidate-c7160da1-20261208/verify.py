from pathlib import Path
import csv, hashlib, json, subprocess, sys, zipfile
HERE=Path(__file__).resolve().parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def fail(s): raise SystemExit('FAIL: '+s)
def main():
 b=json.loads((HERE/'candidate-binding.json').read_text(encoding='utf-8-sig'))
 repo=Path(r'D:\\temp\\chimali-sec065-remediation-ebbfcd')
 if subprocess.check_output(['git','-C',str(repo),'rev-parse',b['candidate_commit']+'^{tree}'],text=True).strip()!=b['candidate_tree']: fail('candidate tree mismatch')
 m=json.loads((HERE/'capture/manifest.json').read_text(encoding='utf-8-sig'))
 if m['run_id']!=b['capture_run_id'] or m['git']['source_commit']!=b['candidate_commit'] or m['git']['source_tree']!=b['candidate_tree']: fail('capture binding mismatch')
 if sha(HERE/'capture/manifest.json')!=b['capture_manifest_sha256']: fail('capture manifest digest mismatch')
 idx=json.loads((HERE/'target/current.json').read_text(encoding='utf-8-sig'))
 target=json.loads((HERE/'target/manifest.json').read_text(encoding='utf-8-sig'))
 acceptance=json.loads((HERE/'target/target-refresh-acceptance.json').read_text(encoding='utf-8-sig'))
 transform=target['git']['target_transform']
 if idx['run_id']!=b['target_baseline_run_id'] or idx['provenance']!='TransformedTargetComparison' or idx['target_commit']!=b['target_commit']: fail('accepted baseline index identity mismatch')
 if target['run_id']!=idx['run_id'] or target['purpose']!='Comparison' or target['git']['original_target_commit']!=idx['target_commit'] or target['git']['original_target_tree']!=idx['target_tree']: fail('transformed target original identity mismatch')
 if target['git']['source_commit']!=idx['tested_commit'] or target['git']['source_tree']!=idx['tested_tree'] or transform['tested_tree']!=idx['tested_tree']: fail('transformed target tested-tree identity mismatch')
 if transform['record_sha256']!=idx['transform_record_digest'] or target['toolchain']['android_gradle_plugin']!='9.5.1': fail('transformation digest or AGP version mismatch')
 if sha(HERE/'target/target-refresh-acceptance.json')!=idx['refresh_record_digest'] or acceptance['review_type']!='AcceptedTargetRefresh' or acceptance['target_commit']!=idx['target_commit'] or acceptance['target_tree']!=idx['target_tree'] or acceptance['tested_tree']!=idx['tested_tree']: fail('owner-accepted refresh record mismatch')
 for entry in json.loads((HERE/'source-bindings.json').read_text(encoding='utf-8-sig')):
  packet_path=entry['packet_path']
  if '#' in packet_path:
   archive_name,member=packet_path.split('#',1)
   with zipfile.ZipFile(HERE/archive_name) as z: content=z.read(member)
   digest=hashlib.sha256(content).hexdigest()
  else:
   p=HERE/packet_path; digest=sha(p)
  if digest!=entry['sha256']: fail('source copy digest mismatch: '+entry['path'])
  blob=subprocess.check_output(['git','-C',str(repo),'rev-parse',b['candidate_commit']+':'+entry['path']],text=True).strip()
  if blob!=entry['git_blob']: fail('candidate Git blob mismatch: '+entry['path'])
 for entry in json.loads((HERE/'report-bindings.json').read_text(encoding='utf-8-sig')):
  if sha(HERE/entry['path'])!=entry['sha256']: fail('report digest mismatch: '+entry['path'])
 d=json.loads((HERE/'comparison/decision.json').read_text(encoding='utf-8-sig'))
 if sha(HERE/'comparison/decision.json')!=b['comparison_decision_sha256'] or d['run_id']!=b['capture_run_id'] or d['decision_type']!='TransformedTargetComparisonOnly' or d['promotion_eligible'] is not False: fail('comparison decision binding or status mismatch')
 prior=HERE/'prior-review/t168-independent-review-response-completed.csv'
 if sha(prior)!=b['prior_review_csv_sha256']: fail('prior response digest mismatch')
 rows=list(csv.DictReader((HERE/'review-response-template.csv').open(encoding='utf-8-sig',newline='')))
 if len(rows)!=b['focused_reassessment_count'] or {r['usage_id'] for r in rows}!=set(b['focused_reassessment_rows']): fail('focused template row set mismatch')
 sums=HERE/'SHA256SUMS.txt'; seen=set()
 for line in sums.read_text(encoding='utf-8-sig').splitlines():
  expected,name=line.split(None,1); name=name.strip().lstrip('*')
  rel=Path(name.replace('\\','/'))
  if rel.is_absolute() or '..' in rel.parts or rel.as_posix() in seen or rel.name==sums.name: fail('unsafe or duplicate checksum path')
  seen.add(rel.as_posix()); p=HERE/rel
  if not p.is_file() or sha(p)!=expected.lower(): fail('packet checksum mismatch: '+name)
 actual={p.relative_to(HERE).as_posix() for p in HERE.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt'}
 if actual!=seen: fail('checksum manifest does not cover exact packet files')
 print('PASS: candidate/tree, capture, copied sources and reports, prior review, transformed comparison, focused row set, and packet checksums')
if __name__=='__main__': main()
