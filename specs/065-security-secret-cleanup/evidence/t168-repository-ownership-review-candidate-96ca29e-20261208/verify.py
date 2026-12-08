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
b=json.loads((P/'candidate-binding.json').read_text());req(b['schema']=='ChimaliT168RepositoryOwnershipReviewV1','schema')
req(git('cat-file','-t',b['candidate_commit'])=='commit','candidate missing');req(git('rev-parse',f"{b['candidate_commit']}^{{tree}}")==b['candidate_tree'],'tree mismatch')
changed=git('diff','--name-only','84b44415116109b19fd1766df8af87e32f943f16',b['candidate_commit']).splitlines();product=[x for x in changed if not x.startswith('specs/')];req(product==[b['source_paths']['aggregate']],'product delta mismatch')
m=json.loads((P/'capture/manifest.json').read_text());req(m['run_id']==b['capture_run_id'] and fh(P/'capture/manifest.json')==b['capture_manifest_sha256'],'capture manifest mismatch');req(m['git']['source_commit']==b['candidate_commit'] and m['git']['source_tree']==b['candidate_tree'],'capture candidate mismatch')
for key in ('aggregate','snapshot'):
 src=b['source_paths'][key];data=(P/f"sources/{Path(src).name}").read_bytes();req(h(data)==b['source_sha256'][key],'source digest '+key);req(subprocess.run(['git','-C',str(ROOT),'show',f"{b['candidate_commit']}:{src}"],check=True,stdout=subprocess.PIPE).stdout==data,'candidate source differs '+key)
 report=P/f"capture/{'SnapshotRepositoryImplTest.xml' if key=='snapshot' else 'VaultAggregateServiceImplTest.xml'}";req(fh(report)==b['report_sha256'][key],'report digest '+key);entry=next((x for x in m['artifacts'] if x['path']==b['report_paths'][key]),None);req(entry is not None and entry['sha256']==fh(report),'manifest report binding '+key)
 suite=ET.parse(report).getroot();expected='16' if key=='aggregate' else '7';req(suite.attrib.get('tests')==expected and suite.attrib.get('failures')=='0' and suite.attrib.get('errors')=='0' and suite.attrib.get('skipped')=='0','JUnit counters '+key)
 names={x.attrib.get('name') for x in suite.findall('testcase')};need='getState should hydrate state from events' if key=='aggregate' else 'interface borrows saved state and transfers independent read owners';req(need in names,'expected contract test missing '+key)
row=list(csv.DictReader((P/'review-response-template.csv').open(encoding='utf-8-sig',newline='')));req({x['usage_id'] for x in row}=={'U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001','U-CORE-DOMAIN-SNAPSHOT-REPOSITORY-CONTRACT-001'},'review row set');req(all(not x[k] for x in row for k in ['reviewer_assertion_adequacy','reviewer_runtime_applicability_and_evidence','reviewer_heap_applicability_and_evidence','reviewer_disposition','reviewer_rationale']),'reviewer fields must be blank')
d=json.loads((P/'comparison/decision.json').read_text());req(fh(P/'comparison/decision.json')==b['comparison_decision_sha256'] and d['run_id']==b['capture_run_id'] and d['decision_type']=='TransformedTargetComparisonOnly' and d['comparison_result']=='Passed' and not d['promotion_eligible'],'comparison status');req(d['decisions']['floors']=='Passed' and d['decisions']['comparison_compatibility']=='Compatible' and d['decisions']['regression']=='Passed','comparison gates')
base=json.loads((P/'baseline/target-baseline-binding.json').read_text());req(base['baseline_run_id']==b['published_target_baseline_run_id'] and base['archive_readback_verified'] is True,'published baseline binding');proof=json.loads((P/'capture/removed-module-proof.json').read_text());req(proof['candidate_commit']==b['candidate_commit'] and proof['candidate_tree']==b['candidate_tree'],'removal proof binding')
manifest=P/'SHA256SUMS.txt';expected={}
for line in manifest.read_text().splitlines():
 if line.strip():digest,name=line.split('  ',1);expected[name.replace('\\','/')]=digest.lower()
actual={x.relative_to(P).as_posix() for x in P.rglob('*') if x.is_file() and x!=manifest};req(actual==set(expected),'checksum list')
for n,digest in expected.items():req(fh(P/n)==digest,'checksum '+n)
print('PASS: candidate, both ownership tests, exact reports and source blobs verified')
print('PASS: transformed comparison gates and published baseline binding verified; promotion remains disabled')
print('PASS: removal proof, blank reviewer response template and packet checksums verified')
