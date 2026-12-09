#!/usr/bin/env python3
import csv,hashlib,json,pathlib,subprocess,xml.etree.ElementTree as ET
P=pathlib.Path(__file__).resolve().parent; REPO=P.parents[3]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def need(ok,msg):
 if not ok: raise SystemExit('verification failed: '+msg)
# manifest checks every packet file except itself
sums=P/'SHA256SUMS.txt'
for line in sums.read_text().splitlines():
 if not line.strip(): continue
 expected,name=line.split('  ',1); f=P/name
 need(f.is_file() and sha(f)==expected,'checksum '+name)
b=json.loads((P/'candidate-binding.json').read_text()); m=json.loads((P/'capture-manifest.json').read_text()); d=json.loads((P/'comparison-decision.json').read_text()); t=json.loads((P/'target-baseline-binding.json').read_text())
need(b['candidate_commit']=='7ed894f6ab32de37f0d2b2afa4e61bdb878f7903' and b['candidate_tree']=='0b1c70182cab858e78c1cce9c24851d1d1c369cd','candidate identity')
need(m['git']['source_commit']==b['candidate_commit'] and m['git']['tested_tree']==b['candidate_tree'] and m['run_id']==b['capture_run_id'],'capture identity')
for filename in ('capture-counters.json','capture-summary.md','removed-module-proof.json','user-preferences-serializer-test.xml'):
 source_map={'capture-counters.json':'counters.json','capture-summary.md':'summary.md','removed-module-proof.json':'removed-module-proof.json','user-preferences-serializer-test.xml':'reports/tests/core/common/build/test-results/testAndroidHostTest/TEST-com.chimali.core.common.datastore.UserPreferencesSerializerTest.xml'}
 expected={a['path']:a['sha256'] for a in m['artifacts']}[source_map[filename]]
 need(sha(P/filename)==expected,'capture artifact '+filename)
need(d['run_id']==m['run_id'] and d['decision_type']=='TransformedTargetComparisonOnly' and d['comparison_only'] is True and d['comparison_result']=='Passed' and d['promotion_eligible'] is False and d['decisions']['publication']=='Pending' and d['decisions']['integration']=='Unverified','comparison limits')
need(t['baseline_run_id']==b['target_baseline_run_id'] and t['baseline_bundle_digest']==b['target_baseline_bundle_digest'] and t['provenance']=='TransformedTargetComparison' and t['archive_readback_verified'] is True,'target provenance')
for key,path in b['source_paths'].items():
 data=subprocess.check_output(['git','-C',str(REPO),'show',b['candidate_commit']+':'+path]); need(hashlib.sha256(data).hexdigest()==b['source_sha256'][path],'source blob '+path)
x=ET.parse(P/b['report_file']).getroot(); need(x.attrib.get('tests')=='9' and x.attrib.get('failures')=='0' and x.attrib.get('errors')=='0' and x.attrib.get('skipped')=='0','JUnit counters')
need(any('diagnosticsRedactEncryptedWalletSeed' in c.attrib.get('name','') for c in x.findall('testcase')),'redaction test absent')
rows=list(csv.DictReader((P/'review-response-template.csv').open(newline='',encoding='utf-8'))); need(len(rows)==1 and rows[0]['usage_id']=='U-PREF-MODEL-001' and not rows[0]['reviewer_disposition'] and not rows[0]['reviewer_rationale'],'review template')
print('Verified exact 7ed894f6 source/tree, capture, target provenance, comparison-only decision, 9/9 report, and blank one-row review template.')
