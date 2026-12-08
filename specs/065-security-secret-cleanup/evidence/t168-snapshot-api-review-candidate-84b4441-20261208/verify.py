#!/usr/bin/env python3
from __future__ import annotations
import csv, hashlib, json, subprocess, xml.etree.ElementTree as ET
from pathlib import Path
P=Path(__file__).resolve().parent; ROOT=P.parents[3]
def h(b:bytes)->str:return hashlib.sha256(b).hexdigest()
def fh(p:Path)->str:return h(p.read_bytes())
def git(*args:str)->str:return subprocess.run(['git','-C',str(ROOT),*args],check=True,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE).stdout.strip()
def req(ok:bool,msg:str)->None:
 if not ok: raise SystemExit('FAIL: '+msg)
b=json.loads((P/'candidate-binding.json').read_text())
req(b['schema']=='ChimaliT168SnapshotOwnershipReviewV1','schema')
req(git('cat-file','-t',b['candidate_commit'])=='commit','candidate commit missing')
req(git('rev-parse',f"{b['candidate_commit']}^{{tree}}") == b['candidate_tree'],'candidate tree mismatch')
changed=git('diff','--name-only',b['immediate_parent_candidate'],b['candidate_commit']).splitlines()
product=[x for x in changed if not x.startswith('specs/')]
req(product==['core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/SnapshotRepositoryImplTest.kt'],'product source delta is not limited to snapshot test')
src='core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/SnapshotRepositoryImplTest.kt'
source=(P/'sources/SnapshotRepositoryImplTest.kt').read_bytes()
req(h(source)==b['test_source_sha256'],'test source digest mismatch')
req(subprocess.run(['git','-C',str(ROOT),'show',f"{b['candidate_commit']}:{src}"],stdout=subprocess.PIPE,check=True).stdout==source,'test source differs from candidate blob')
xml=P/'capture/SnapshotRepositoryImplTest.xml'; req(fh(xml)==b['capture_report_sha256'],'report digest mismatch')
m=json.loads((P/'capture/manifest.json').read_text()); req(m['run_id']==b['capture_run_id'],'capture run mismatch')
req(m['git']['source_commit']==b['candidate_commit'] and m['git']['source_tree']==b['candidate_tree'],'capture candidate identity mismatch')
rel=b['capture_report_path']; entry=next((x for x in m['artifacts'] if x['path']==rel),None); req(entry is not None and entry['sha256']==b['capture_report_manifest_sha256']==fh(xml),'capture manifest does not bind the test report')
root=ET.parse(xml).getroot(); req(root.attrib.get('tests')=='7' and root.attrib.get('failures')=='0' and root.attrib.get('errors')=='0' and root.attrib.get('skipped')=='0','JUnit counts differ')
names={x.attrib.get('name') for x in root.findall('testcase')}; req('interface borrows saved state and transfers independent read owners' in names,'interface ownership test missing')
row=list(csv.DictReader((P/'review-response-template.csv').open(encoding='utf-8-sig',newline=''))); req(len(row)==1 and row[0]['usage_id']=='U-CORE-DOMAIN-SNAPSHOT-REPOSITORY-CONTRACT-001','review row mismatch')
req(all(not row[0][k] for k in ['reviewer_assertion_adequacy','reviewer_runtime_applicability_and_evidence','reviewer_heap_applicability_and_evidence','reviewer_disposition','reviewer_rationale']),'review response fields must start blank')
d=json.loads((P/'comparison/decision.json').read_text()); req(fh(P/'comparison/decision.json')==b['comparison_decision_sha256'],'comparison digest mismatch')
req(d['run_id']==b['capture_run_id'] and d['decision_type']=='TransformedTargetComparisonOnly' and d['comparison_result']=='Passed' and not d['promotion_eligible'],'comparison identity or status mismatch')
req(d['decisions']['floors']=='Passed' and d['decisions']['comparison_compatibility']=='Compatible' and d['decisions']['regression']=='Passed','required comparison gates failed')
base=json.loads((P/'baseline/target-baseline-binding.json').read_text()); req(base['baseline_run_id']==b['published_target_baseline_run_id'] and base['archive_readback_verified'] is True,'target baseline binding/readback invalid')
proof=json.loads((P/'capture/removed-module-proof.json').read_text()); req(proof['candidate_commit']==b['candidate_commit'] and proof['candidate_tree']==b['candidate_tree'],'removed-module proof is not candidate-bound')
manifest=P/'SHA256SUMS.txt'; expected={}
for line in manifest.read_text().splitlines():
 if line.strip(): digest,name=line.split('  ',1); expected[name.replace('\\','/')]=digest.lower()
actual={x.relative_to(P).as_posix() for x in P.rglob('*') if x.is_file() and x!=manifest}; req(actual==set(expected),'checksum file list mismatch')
for name,digest in expected.items():req(fh(P/name)==digest,'checksum mismatch: '+name)
print('PASS: exact candidate, interface ownership test, candidate-bound capture and JUnit report verified')
print('PASS: transformed-target comparison gates pass; promotion remains disabled')
print('PASS: published baseline binding, removed-module proof and packet checksums verified')
