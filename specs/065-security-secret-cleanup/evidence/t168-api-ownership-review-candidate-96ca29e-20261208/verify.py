#!/usr/bin/env python3
from __future__ import annotations
import csv,hashlib,json,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
P=Path(__file__).resolve().parent;ROOT=P.parents[3]
def h(b):return hashlib.sha256(b).hexdigest()
def fh(p):return h(p.read_bytes())
def git(*a):return subprocess.run(['git','-C',str(ROOT),*a],check=True,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE).stdout.strip()
def req(v,m):
 if not v:raise SystemExit('FAIL: '+m)
b=json.loads((P/'candidate-binding.json').read_text());req(b['schema']=='ChimaliT168ApiOwnershipReviewV1','schema')
req(git('cat-file','-t',b['candidate_commit'])=='commit','candidate missing');req(git('rev-parse',f"{b['candidate_commit']}^{{tree}}")==b['candidate_tree'],'tree mismatch')
changed=git('diff','--name-only','84b44415116109b19fd1766df8af87e32f943f16',b['candidate_commit']).splitlines();req([x for x in changed if not x.startswith('specs/')]==[b['test_sources']['aggregate']],'product source delta mismatch')
m=json.loads((P/'capture/manifest.json').read_text());req(m['run_id']==b['candidate_capture_run_id'] and fh(P/'capture/manifest.json')==b['capture_manifest_sha256'],'capture manifest');req(m['git']['source_commit']==b['candidate_commit'] and m['git']['source_tree']==b['candidate_tree'],'capture candidate')
expected={'aggregate':('VaultAggregateServiceImplTest.xml','16','getState should hydrate state from events'),'snapshot':('SnapshotRepositoryImplTest.xml','7','interface borrows saved state and transfers independent read owners'),'security':('SecurityApiOwnershipContractTest.xml','3',None)}
for key,(filename,count,case) in expected.items():
 src=b['test_sources'][key];data=(P/f"sources/{Path(src).name}").read_bytes();req(h(data)==b['test_source_sha256'][key],'source hash '+key);req(subprocess.run(['git','-C',str(ROOT),'show',f"{b['candidate_commit']}:{src}"],check=True,stdout=subprocess.PIPE).stdout==data,'source blob '+key)
 report=P/f'capture/{filename}';req(fh(report)==b['report_sha256'][key],'report hash '+key);entry=next((x for x in m['artifacts'] if x['path']==b['reports'][key]),None);req(entry is not None and entry['sha256']==fh(report),'manifest report '+key);suite=ET.parse(report).getroot();req(suite.attrib.get('tests')==count and suite.attrib.get('failures')=='0' and suite.attrib.get('errors')=='0' and suite.attrib.get('skipped')=='0','JUnit counts '+key)
 if case:req(case in {x.attrib.get('name') for x in suite.findall('testcase')},'required case '+key)
 if key=='security':
  names={x.attrib.get('name') for x in suite.findall('testcase')};req(names=={'encrypted metadata API borrows inputs and returns independent owned buffers()','metadata token API borrows mutable text and returns independent caller owned tokens()','master seed generator API borrows mnemonic and returns distinct caller owned arrays()'},'security contract case set')
rows=list(csv.DictReader((P/'review-response-template.csv').open(encoding='utf-8-sig',newline='')));req({x['usage_id'] for x in rows}=={'U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001','U-CORE-DOMAIN-SNAPSHOT-REPOSITORY-CONTRACT-001','U-CRYPTO-AES-GCM-API-001','U-CRYPTO-HMAC-API-001','U-SEC-MASTER-SEED-GENERATOR-API-001'},'review row set');req(all(not x[k] for x in rows for k in ['reviewer_assertion_adequacy','reviewer_runtime_applicability_and_evidence','reviewer_heap_applicability_and_evidence','reviewer_disposition','reviewer_rationale']),'review fields must be blank')
d=json.loads((P/'comparison/decision.json').read_text());req(fh(P/'comparison/decision.json')==b['comparison_decision_sha256'] and d['run_id']==b['candidate_capture_run_id'] and d['decision_type']=='TransformedTargetComparisonOnly' and d['comparison_result']=='Passed' and not d['promotion_eligible'],'comparison identity/status');req(d['decisions']['floors']=='Passed' and d['decisions']['comparison_compatibility']=='Compatible' and d['decisions']['regression']=='Passed','comparison gates')
base=json.loads((P/'baseline/target-baseline-binding.json').read_text());req(base['baseline_run_id']==b['published_target_baseline_run_id'] and base['archive_readback_verified'] is True,'baseline binding');proof=json.loads((P/'capture/removed-module-proof.json').read_text());req(proof['candidate_commit']==b['candidate_commit'] and proof['candidate_tree']==b['candidate_tree'],'removal proof')
manifest=P/'SHA256SUMS.txt';expected_sums={}
for line in manifest.read_text().splitlines():
 if line.strip():digest,name=line.split('  ',1);expected_sums[name.replace('\\','/')]=digest.lower()
actual={x.relative_to(P).as_posix() for x in P.rglob('*') if x.is_file() and x!=manifest};req(actual==set(expected_sums),'checksum file set')
for name,digest in expected_sums.items():req(fh(P/name)==digest,'checksum '+name)
print('PASS: exact candidate, all five ownership rows, sources and three reports verified')
print('PASS: transformed-target comparison gates and published baseline binding verified; promotion remains disabled')
print('PASS: removed-module proof, blank reviewer template and packet checksums verified')
