#!/usr/bin/env python3
import csv, hashlib, json, pathlib, re, subprocess
P=pathlib.Path(__file__).resolve().parent; REPO=P.parents[3]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def need(ok,msg):
 if not ok: raise SystemExit('verification failed: '+msg)
for line in (P/'SHA256SUMS.txt').read_text().splitlines():
 if line.strip():
  expected,name=line.split('  ',1); f=P/name; need(f.is_file() and sha(f)==expected,'checksum '+name)
b=json.loads((P/'candidate-binding.json').read_text()); m=json.loads((P/'capture-manifest.json').read_text()); d=json.loads((P/'comparison-decision.json').read_text()); t=json.loads((P/'target-baseline-binding.json').read_text()); proof=json.loads((P/'removed-module-proof.json').read_text())
need(b['candidate_commit']=='be1d28c76361c6adc81f4078fa6f09f871ae4249' and b['candidate_tree']=='36e585026d501dc74df1ceeb0b3ac5806476ccaa','candidate binding')
need(m['git']['source_commit']==b['candidate_commit'] and m['git']['source_tree']==b['candidate_tree'] and m['git']['tested_tree']==b['candidate_tree'] and m['run_id']==b['capture_run_id'] and m['decisions']['collection']=='Complete' and m['decisions']['tests']=='Passed','capture binding')
a={x['path']:x['sha256'] for x in m['artifacts']}
for fn,artifact in [('capture-counters.json','counters.json'),('capture-inventory.json','inventory.json'),('removed-module-proof.json','removed-module-proof.json'),('changed-paths.txt','changed-paths.txt'),('capture-summary.md','summary.md')]: need(sha(P/fn)==a[artifact],'capture artifact '+fn)
need(proof['candidate_commit']==b['candidate_commit'] and proof['candidate_tree']==b['candidate_tree'],'removed-module proof')
need(d['run_id']==m['run_id'] and d['decision_type']=='TransformedTargetComparisonOnly' and d['comparison_only'] is True and d['comparison_result']=='Passed' and d['promotion_eligible'] is False and d['decisions']['publication']=='Pending' and d['decisions']['integration']=='Unverified','comparison limits')
need(t['baseline_run_id']==b['target_baseline']['run_id'] and t['baseline_bundle_digest']==b['target_baseline']['bundle_digest'] and t['provenance']=='TransformedTargetComparison' and t['archive_readback_verified'] is True,'accepted baseline')
blob=subprocess.check_output(['git','-C',str(REPO),'show',b['candidate_commit']+':'+b['source_path']]); need(hashlib.sha256(blob).hexdigest()==b['source_sha256']==sha(P/'SensitiveDetailScreenDisposalTest.kt'),'source blob')
expected={'creditCardDetailErasesAllPayloadBuffersOnDisposal','creditCardDetailErasesReplacedPayloadWithoutErasingReplacement','secureNoteDetailErasesAllPayloadBuffersOnDisposal','secureNoteDetailErasesReplacedPayloadWithoutErasingReplacement','passwordDetailErasesAllPayloadBuffersOnDisposal','passwordDetailErasesReplacedPayloadWithoutErasingReplacement'}
for key in ('api29','api35'):
 report=P/f'{key}-SensitiveDetailScreenDisposalTest.html'; html=report.read_text(encoding='utf-8')
 def counter(name):
  match=re.search(rf'<div class="infoBox(?: success)?" id="{name}">\s*<div class="counter">(\d+)</div>',html)
  need(match is not None,'HTML counter '+key+'/'+name); return int(match.group(1))
 need(counter('tests')==6 and counter('failures')==0 and counter('skipped')==0,'HTML counters '+key)
 cases=set(re.findall(r'<td>([^<>]+)</td>',html)) & expected; need(cases==expected,'HTML cases '+key)
 need(sha(report)==b['supplemental_instrumentation']['reports'][key]['sha256'],'report hash '+key)
with (P/'review-response-template.csv').open(newline='',encoding='utf-8') as f: rows=list(csv.DictReader(f))
need([r['usage_id'] for r in rows]==b['usage_ids'] and len(rows)==3 and all(not r['reviewer_disposition'] and not r['reviewer_rationale'] for r in rows),'blank response template')
print('Verified exact candidate/tree, canonical capture artifacts, transformed-target comparison limits, removal proof, source blob, 6/6 API 29 and API 35 reports, and blank reviewer rows.')
