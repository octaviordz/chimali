#!/usr/bin/env python3
"""Verify candidate identity and source/report hashes for ambiguous T168 leads."""
import csv, hashlib, json, pathlib, subprocess, sys, xml.etree.ElementTree as ET
HERE=pathlib.Path(__file__).resolve().parent
PACKET=HERE.parents[1]
REPO=pathlib.Path(r'D:\temp\chimali-sec065-remediation-ebbfcd')
def sha(data:bytes)->str:return hashlib.sha256(data).hexdigest()
def git(*args:str)->bytes:return subprocess.check_output(['git','-C',str(REPO),*args],stderr=subprocess.DEVNULL)
def main()->int:
 errors=[];meta=json.loads((HERE/'evidence-manifest.json').read_text(encoding='utf-8'));summary=json.loads((PACKET/'packet-summary.json').read_text(encoding='utf-8'));manifest=json.loads((PACKET/'candidate-run'/'manifest.json').read_text(encoding='utf-8'))
 for k,expected in [('candidate_commit',summary['candidate_commit']),('candidate_tree',summary['candidate_tree']),('capture_run_id',summary['capture_run_id'])]:
  if meta.get(k)!=expected:errors.append(f'{k} differs from packet summary')
 if git('rev-parse',f"{meta['candidate_commit']}^{{tree}}").decode().strip()!=meta['candidate_tree']:errors.append('candidate commit/tree mismatch in shared repository')
 if manifest.get('run_id')!=meta['capture_run_id'] or manifest.get('git',{}).get('source_commit')!=meta['candidate_commit'] or manifest.get('git',{}).get('source_tree')!=meta['candidate_tree']:errors.append('capture manifest identity mismatch')
 csvpath=HERE/meta['csv_file'];
 if not csvpath.is_file() or sha(csvpath.read_bytes())!=meta['csv_sha256']:errors.append('CSV hash mismatch')
 rows=list(csv.DictReader(csvpath.open(encoding='utf-8-sig',newline='')));queue=list(csv.DictReader((HERE.parent/'source-reference-candidates'/'unmapped-zero-suite-review-queue.csv').open(encoding='utf-8-sig',newline='')));expected={r['usage_id'] for r in queue if r['reason_code']=='multiple-unique-captured-test-source-matches'}
 if len(expected)!=meta['ambiguous_usage_rows'] or len({r['usage_id'] for r in rows})!=len(expected):errors.append('ambiguous row set or cardinality mismatch')
 if {r['usage_id'] for r in rows}!=expected:errors.append('CSV row IDs do not match the 61-row source-reference queue')
 artifacts={a['path']:a['sha256'] for a in manifest.get('artifacts',[])}
 for row in rows:
  try:
   source=git('show',f"{meta['candidate_commit']}:{row['candidate_source_path']}");test=git('show',f"{meta['candidate_commit']}:{row['candidate_test_source_path']}")
   if sha(source)!=row['candidate_source_sha256'] or sha(test)!=row['candidate_test_source_sha256']:errors.append(f"{row['usage_id']}: candidate source/test hash mismatch")
   rel=row['report_path'].removeprefix('candidate-run/');report=(PACKET/row['report_path']).resolve()
   if not report.is_relative_to(PACKET.resolve()) or not report.is_file() or sha(report.read_bytes())!=row['report_sha256'] or artifacts.get(rel)!=row['report_sha256']:errors.append(f"{row['usage_id']}: report hash/path mismatch");continue
   root=ET.parse(report).getroot();cases=[f"{row['suite_name']}#{c.get('name','')}" for c in root.iter('testcase') if c.get('classname')==row['suite_name']]
   if json.loads(row['test_case_names'])!=cases:errors.append(f"{row['usage_id']}: testcase names differ")
   counts=(len(cases),sum(c.find('failure') is not None for c in root.iter('testcase') if c.get('classname')==row['suite_name']),sum(c.find('error') is not None for c in root.iter('testcase') if c.get('classname')==row['suite_name']),sum(c.find('skipped') is not None for c in root.iter('testcase') if c.get('classname')==row['suite_name']))
   expected_counts=tuple(int(row[k]) for k in ('tests','failures','errors','skipped'))
   if counts!=expected_counts:errors.append(f"{row['usage_id']}: JUnit counters differ")
  except Exception as e:errors.append(f"{row.get('usage_id','?')}: {type(e).__name__}: {e}")
 template=list(csv.DictReader((PACKET/'t168-independent-review-response-template.csv').open(encoding='utf-8-sig',newline='')));review_fields=('reviewer_assertion_adequacy','reviewer_runtime_applicability_and_evidence','reviewer_heap_applicability_and_evidence','reviewer_disposition','reviewer_rationale')
 if any(any(r.get(k,'').strip() for k in review_fields) for r in template):errors.append('reviewer fields in original template are not blank')
 if errors:print('\n'.join(errors));return 1
 print(f"PASS: {len(expected)} ambiguous rows; {len(rows)} candidate source/test/report mappings; all exact-candidate hashes and JUnit cases verified; no coverage claim or reviewer disposition.")
 return 0
if __name__=='__main__':sys.exit(main())
