#!/usr/bin/env python3
from __future__ import annotations
import csv,hashlib,json,pathlib,subprocess
P=pathlib.Path(__file__).resolve().parent
ROOT=P.parents[3]
E=ROOT/'specs/065-security-secret-cleanup/evidence'
PRIOR='9972d843a02d1f924519e8c8f5875feb67ea22d6'
CANDIDATE='43aa3a965b52057f4b89d10d092785c314a3c180'
TREE='285b69ea6f8b88d1d412057e5ca4cb12207ce085'
RUN='0d762fd6-2722-493a-9675-4f605fbf42a5'
REVIEW=['reviewer_assertion_adequacy','reviewer_runtime_applicability_and_evidence','reviewer_heap_applicability_and_evidence','reviewer_disposition','reviewer_rationale']
def fail(s):raise SystemExit('FAIL: '+s)
def req(ok,s):
 if not ok:fail(s)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def git(*args):return subprocess.run(['git','-C',str(ROOT),*args],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE).stdout.decode().strip()
def rows(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
b=json.loads((P/'candidate-binding.json').read_text(encoding='utf-8'))
req(b['schema']=='ChimaliT168CandidateReviewFollowupV1','schema mismatch')
req(b['candidate_commit']==CANDIDATE and b['candidate_tree']==TREE and b['capture_run_id']==RUN,'candidate/run binding mismatch')
req(git('rev-parse',f'{CANDIDATE}^{{tree}}')==TREE,'candidate tree does not resolve')
delta=git('diff','--name-only',PRIOR,CANDIDATE,'--','.',':!specs').splitlines()
req(delta==b['non_document_delta'] and len(delta)==17,'non-document source delta mismatch')
raw_patch=subprocess.run(['git','-C',str(ROOT),'diff','--binary',PRIOR,CANDIDATE,'--','.',':!specs'],check=True,stdout=subprocess.PIPE).stdout
patch=b'\n'.join(line.rstrip(b' \t') for line in raw_patch.splitlines())+(b'\n' if raw_patch.endswith(b'\n') else b'')
req(patch==(P/'candidate-source-delta.patch').read_bytes(),'source delta patch mismatch')
req(hashlib.sha256(patch).hexdigest()==b['source_delta_patch_sha256'],'patch digest mismatch')
m=json.loads((P/'capture-manifest.json').read_text(encoding='utf-8'))
d=json.loads((P/'comparison-only-decision.json').read_text(encoding='utf-8'))
pf=json.loads((P/'removed-module-proof.json').read_text(encoding='utf-8'))
req(digest(P/'capture-manifest.json')==b['capture_manifest_sha256'],'capture manifest digest mismatch')
req(digest(P/'comparison-only-decision.json')==b['comparison_decision_sha256'],'comparison decision digest mismatch')
req(digest(P/'comparison-only-decision.md')==b['comparison_decision_md_sha256'],'comparison decision markdown digest mismatch')
req(digest(P/'capture-summary.md')==b['capture_summary_sha256'],'capture summary digest mismatch')
req(digest(P/'removed-module-proof.json')==b['removed_module_proof_sha256'],'removed-module proof digest mismatch')
req(m['run_id']==RUN and m['git']['source_commit']==CANDIDATE and m['git']['source_tree']==TREE,'capture identity mismatch')
req(m['git']['target_commit']==b['target_commit'],'capture target mismatch')
req(d['run_id']==RUN and d['decision_type']=='TransformedTargetComparisonOnly' and d['comparison_only'],'comparison mode mismatch')
req(d['comparison_result']=='Passed' and not d['promotion_eligible'],'comparison outcome overclaimed')
req(d['decisions']['floors']=='Passed' and d['decisions']['regression']=='Passed' and d['decisions']['integration']=='Unverified' and d['decisions']['publication']=='Pending','decision gates mismatch')
req(pf['candidate_commit']==CANDIDATE and pf['candidate_tree']==TREE,'removed-module candidate binding mismatch')
supp=P/'supplemental-vault-detail-api35'
req(supp.is_dir(),'exact-candidate vault detail supplement missing')
subprocess.run(['python','-B',str(supp/'verify.py')],check=True)
sm=json.loads((supp/'evidence-manifest.json').read_text(encoding='utf-8'))
req(sm['candidate_commit']==CANDIDATE and sm['candidate_tree']==TREE and sm['report']['counts']=={'tests':6,'failures':0,'errors':0,'skipped':0},'vault detail supplement binding/result mismatch')
supp_dual=P/'supplemental-vault-detail-api29-api35'
req(supp_dual.is_dir(),'physical API 29 vault detail supplement missing')
subprocess.run(['python','-B',str(supp_dual/'verify.py')],check=True)
dm=json.loads((supp_dual/'evidence-manifest.json').read_text(encoding='utf-8'))
req(dm['candidate_commit']==CANDIDATE and dm['candidate_tree']==TREE and len(dm['reports'])==2 and all(x['counts']=={'tests':6,'failures':0,'errors':0,'skipped':0} for x in dm['reports']),'dual-device vault detail supplement binding/result mismatch')
clip=P/'supplemental-clipboard-process-term-api29'
req(clip.is_dir(),'exact-candidate clipboard process-termination supplement missing')
subprocess.run(['python','-B',str(clip/'verify-clipboard.py')],check=True)
cm=json.loads((clip/'evidence-manifest.json').read_text(encoding='utf-8'))
req(cm['candidate_commit']==CANDIDATE and cm['candidate_tree']==TREE and cm['run_id']=='t168-43aa-api29-process-term-20261209','clipboard supplement binding mismatch')
heap=P/'supplemental-heap-api29-api35'
req(heap.is_dir(),'exact-candidate heap supplement missing')
subprocess.run(['python','-B',str(heap/'verify-heap.py')],check=True)
hm=json.loads((heap/'restricted-artifact-manifest.json').read_text(encoding='utf-8'))
req(hm['candidate_commit']==CANDIDATE and hm['candidate_tree']==TREE and hm['hprof_count']==40 and hm['analysis_count']==40,'heap supplement binding/count mismatch')
req(hm['instrumentation_runs']==10 and hm['interpretation']['post_disposal_delete_terminal_rooted_target_markers']==0,'heap supplement outcome mismatch')
req(hm['interpretation']['checkpoints_with_unrooted_target_matches']==22 and hm['interpretation']['post_disposal_delete_terminal_checkpoints_with_unrooted_matches']==18 and hm['interpretation']['post_disposal_delete_terminal_checkpoint_count']==18,'heap unrooted-match limitation mismatch')
clip_rows={'U-CLIP-OBS-HOST-CTRL-027','U-CLIP-OBSERVER-ACTIVITY-001','U-CLIP-OBSERVER-ISOLATION-TEST-001','U-CLIP-OBSERVER-MANIFEST-001','U-CLIP-OBSERVER-TEST-MANIFEST-001','U-CLIP-TARGET-AUDIT-ACTIVITY-001','U-CLIP-TARGET-MANIFEST-001'}
heap_carry_rows={'U-APP-MNEMONIC-LEAK-TEST-001','U-MNEMONIC-DEVTOOLS-001','U-SEC-MNEMONIC-ERASABLE-OWNER-001','U-FIDO-CREDENTIAL-REMOVAL-EVENT-OWNER-001','U-FIDO-MANAGEMENT-ERROR-001','U-FIDO-MANAGEMENT-SEARCH-OWNER-001','U-VAULT-LIST-STATE-OWNER-001','U-VAULT-REPOSITORY-READ-OWNER-001'}
heap_focus_rows={'U-SEED-DERIVE-001','U-WALLET-MASTER-SEED-PROVIDER-OWNER-001','U-VAULT-PASSWORD-DETAIL-RENDER-001','U-VAULT-CARD-DETAIL-RENDER-001','U-VAULT-NOTE-DETAIL-RENDER-001'}
req(cm['observed_outcome']['target_terminal_cleanup']=='NoTerminalOutcomeObserved' and 'verified absent afterward' in cm['observed_outcome']['independent_observer_cleanup'],'clipboard cleanup claim overstates target behavior')
req(len(b['reports'])==10,'expected 10 selected exact-candidate report files')
for x in b['reports']:
 p=P/x['path'];req(p.is_file() and digest(p)==x['sha256'] and p.stat().st_size==x['size_bytes'],'report digest mismatch: '+x['path'])
req('SensitiveDetailScreenDisposalTest' in b['missing_from_capture_tokens'],'detail-disposal report absence from canonical capture not disclosed')
prior=P/'prior-review'; sums=prior/'t168-independent-review-final-SHA256SUMS.txt'
for line in sums.read_text(encoding='utf-8-sig').splitlines():
 if not line.strip():continue
 h,name=line.split(' *',1);q=prior/name;req(q.is_file() and digest(q)==h,'prior review digest mismatch: '+name)
main=rows(prior/'t168-independent-review-response-completed.csv')
removed=rows(prior/'removed-passkey-usage-review-completed.csv')
template=rows(prior/'t168-independent-review-response-template.csv')
focus=rows(P/'reassessment-template.csv');carry=rows(P/'carry-forward-main-template.csv');rem=rows(P/'carry-forward-removals-template.csv')
for row in carry:
 if row['usage_id'] in clip_rows:
  req('candidate43aa_supplemental_evidence' in row and 'supplemental-clipboard-process-term-api29/evidence-manifest.json' in row['candidate43aa_supplemental_evidence'],'clipboard supplement reference missing: '+row['usage_id'])
 else:
  req(not row.get('candidate43aa_supplemental_evidence','').strip(),'unexpected clipboard evidence mapping: '+row['usage_id'])
 if row['usage_id'] in heap_carry_rows:
  req('supplemental-heap-api29-api35/heap-results.csv' in row.get('candidate43aa_heap_evidence',''),'heap supplement reference missing: '+row['usage_id'])
 else:
  req(not row.get('candidate43aa_heap_evidence','').strip(),'unexpected heap evidence mapping: '+row['usage_id'])
 req(not row['reviewer_carry_forward_decision'] and not row['reviewer_rationale'],'carry-forward decision must remain blank')
req(len([x for x in carry if x['usage_id'] in clip_rows])==len(clip_rows),'clipboard evidence row mapping incomplete')
req(len([x for x in carry if x['usage_id'] in heap_carry_rows])==len(heap_carry_rows),'heap evidence row mapping incomplete')
req(len(main)==348 and len(removed)==6,'prior review counts mismatch')
req(len(template)==348,'prior blank template row count mismatch')
review_cols=[x for x in template[0] if x.startswith('reviewer_') or x.startswith('supplemental_')]
packet_cols=[x for x in template[0] if x not in review_cols]
req(all(all(a[k]==z[k] for k in packet_cols) for a,z in zip(template,main)),'prior reviewer response altered packet-owned columns')
req(all(all(x.get(k,'').strip() for k in REVIEW) for x in main),'prior reviewer response has blank core reviewer cells')
req({x['reviewer_disposition'] for x in removed}=={'Accepted with limitations'},'prior removed-source dispositions changed')
req(len(focus)==17 and len(carry)==331 and len(rem)==6,'review template counts mismatch')
req({x['usage_id'] for x in focus}|{x['usage_id'] for x in carry}=={x['usage_id'] for x in main},'main review rows not partitioned exactly')
req(not({x['usage_id'] for x in focus}&{x['usage_id'] for x in carry}),'duplicate main usage IDs')
for x in focus:
 req(all(not x[k].strip() for k in REVIEW),'focused reviewer fields must remain blank')
 if x['usage_id'] in heap_focus_rows:
  req('supplemental-heap-api29-api35/heap-results.csv' in x['exact_candidate_evidence_paths'],'focused heap evidence reference missing: '+x['usage_id'])
 for uid in ['U-VAULT-PASSWORD-DETAIL-RENDER-001','U-VAULT-CARD-DETAIL-RENDER-001','U-VAULT-NOTE-DETAIL-RENDER-001']:
  row=next(y for y in focus if y['usage_id']==uid)
  req('supplemental-vault-detail-api35/SensitiveDetailScreenDisposalTest.xml' in row['exact_candidate_evidence_paths'] and 'supplemental-vault-detail-api29-api35/api29-mi-a2.xml' in row['exact_candidate_evidence_paths'],'vault UI row omits exact-candidate detail reports: '+uid)
 path=x['candidate_source_path'];prior_hash=x['prior_source_sha256']
 if path and prior_hash:
  raw=subprocess.run(['git','-C',str(ROOT),'show',f'{CANDIDATE}:{path}'],check=True,stdout=subprocess.PIPE).stdout
  req(hashlib.sha256(raw).hexdigest()==x['candidate_source_sha256'],'focused source hash mismatch: '+x['usage_id'])
for x in carry:
 req(not x['reviewer_carry_forward_decision'] and not x['reviewer_rationale'],'carry-forward decision must remain blank')
 req(x['candidate43aa_source_status'] in ['PresentSameHash','RemovedAsPreviouslyReviewed'],'unknown carry-forward source status')
 if x['candidate43aa_source_status']=='PresentSameHash':
  raw=subprocess.run(['git','-C',str(ROOT),'show',f"{CANDIDATE}:{x['prior_source_path']}"],check=True,stdout=subprocess.PIPE).stdout
  req(hashlib.sha256(raw).hexdigest()==x['prior_source_sha256']==x['candidate43aa_source_sha256'],'carry-forward source hash mismatch: '+x['usage_id'])
for x in rem:req(not x['reviewer_carry_forward_decision'] and not x['reviewer_rationale'],'removal reviewer fields must remain blank')
expected={p.relative_to(P).as_posix() for p in P.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt'}
records={}
for line in (P/'SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines():
 h,n=line.split(' *',1);req(n not in records,'duplicate checksum path');records[n]=h
req(set(records)==expected,'checksum manifest file set mismatch')
for n,h in records.items():req(digest(P/n)==h,'packet checksum mismatch: '+n)
print(f'PASS: candidate {CANDIDATE[:7]}, run {RUN}, 17 source changes, 17 focused rows, 331 proposed carry-forwards, 6 removal rows, exact report/decision/proof digests, packet checksums')
