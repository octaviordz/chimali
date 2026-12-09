#!/usr/bin/env python3
import csv,hashlib,json,pathlib,subprocess,xml.etree.ElementTree as ET
P=pathlib.Path(__file__).resolve().parent; REPO=P.parents[3]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def need(ok,msg):
 if not ok: raise SystemExit('verification failed: '+msg)
for line in (P/'SHA256SUMS.txt').read_text().splitlines():
 if line.strip():
  expected,name=line.split('  ',1); f=P/name; need(f.is_file() and sha(f)==expected,'checksum '+name)
b=json.loads((P/'candidate-binding.json').read_text()); m=json.loads((P/'capture-manifest.json').read_text()); d=json.loads((P/'comparison-decision.json').read_text()); t=json.loads((P/'target-baseline-binding.json').read_text()); proof=json.loads((P/'removed-module-proof.json').read_text())
need(b['candidate_commit']=='5e7a8df0afdfac0cb66cfb459af4d94ee2005672' and b['candidate_tree']=='43aded847176fd4ca67e2e001bc1d935e2562563','candidate binding')
need(m['git']['source_commit']==b['candidate_commit'] and m['git']['source_tree']==b['candidate_tree'] and m['git']['tested_tree']==b['candidate_tree'] and m['run_id']==b['capture_run_id'] and m['decisions']['collection']=='Complete' and m['decisions']['tests']=='Passed','capture binding')
for fn,artifact in [('capture-counters.json','counters.json'),('capture-inventory.json','inventory.json'),('removed-module-proof.json','removed-module-proof.json'),('changed-paths.txt','changed-paths.txt'),('capture-summary.md','summary.md')]:
 a={x['path']:x['sha256'] for x in m['artifacts']}; need(sha(P/fn)==a[artifact],'capture artifact '+fn)
need(proof['candidate_commit']==b['candidate_commit'] and proof['candidate_tree']==b['candidate_tree'],'removed-module proof candidate binding')
need(d['run_id']==m['run_id'] and d['decision_type']=='TransformedTargetComparisonOnly' and d['comparison_only'] is True and d['comparison_result']=='Passed' and d['promotion_eligible'] is False and d['decisions']['publication']=='Pending' and d['decisions']['integration']=='Unverified','comparison limits')
need(t['baseline_run_id']==b['target_baseline']['run_id'] and t['baseline_bundle_digest']==b['target_baseline']['bundle_digest'] and t['provenance']=='TransformedTargetComparison' and t['archive_readback_verified'] is True,'accepted baseline binding')
blob=subprocess.check_output(['git','-C',str(REPO),'show',b['candidate_commit']+':'+b['source_path']]); need(hashlib.sha256(blob).hexdigest()==b['source_sha256']==sha(P/'SensitiveDetailScreenDisposalTest.kt'),'candidate source blob')
expected={'creditCardDetailErasesAllPayloadBuffersOnDisposal','secureNoteDetailErasesAllPayloadBuffersOnDisposal','passwordDetailErasesAllPayloadBuffersOnDisposal'}
for key in ('api29','api35'):
 rp=P/f'{key}-SensitiveDetailScreenDisposalTest.xml'; root=ET.parse(rp).getroot(); need(root.attrib.get('tests')=='3' and root.attrib.get('failures')=='0' and root.attrib.get('errors')=='0' and root.attrib.get('skipped')=='0','JUnit counters '+key)
 cases={x.attrib.get('name') for x in root.findall('.//testcase') if x.attrib.get('classname')=='com.chimali.feature.vault.ui.SensitiveDetailScreenDisposalTest'}; need(cases==expected,'JUnit cases '+key)
 need(sha(rp)==b['supplemental_instrumentation']['reports'][key]['sha256'],'supplement hash '+key)
with (P/'review-response-template.csv').open(newline='',encoding='utf-8') as f: rows=list(csv.DictReader(f))
need([r['usage_id'] for r in rows]==b['usage_ids'] and len(rows)==3 and all(not r['reviewer_disposition'] and not r['reviewer_rationale'] for r in rows),'blank reviewer template')
print('Verified candidate/tree, capture manifest/artifacts, accepted transformed baseline, comparison-only decision, exact source blob, two 3/3 device reports, and reviewer template.')
