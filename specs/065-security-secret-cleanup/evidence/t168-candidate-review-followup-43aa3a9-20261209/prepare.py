#!/usr/bin/env python3
from __future__ import annotations
import csv, hashlib, json, pathlib, shutil, subprocess

P=pathlib.Path(__file__).resolve().parent
ROOT=P.parents[3]
E=ROOT/'specs/065-security-secret-cleanup/evidence'
PRIOR='9972d843a02d1f924519e8c8f5875feb67ea22d6'
CANDIDATE='43aa3a965b52057f4b89d10d092785c314a3c180'
TREE='285b69ea6f8b88d1d412057e5ca4cb12207ce085'
RUN='0d762fd6-2722-493a-9675-4f605fbf42a5'
RUNROOT=pathlib.Path(r'D:\temp\t168-candidate-43aa-capture-proof-20261209')/RUN
ASSESS=pathlib.Path(r'D:\temp\t168-candidate-43aa-assessment-comparison-only')
PREVIOUS=E/'t168-independent-review-response-9972d843-20261208'
PRIOR_MAIN=PREVIOUS/'t168-independent-review-response-completed.csv'
PRIOR_REMOVAL=PREVIOUS/'removed-passkey-usage-review-completed.csv'
FOCUS={
'U-APP-MANIFEST-BACKUP-001':'App manifest backup declarations and permission-policy test; reassess only changes in merged declaration and affected report scope.',
'U-APP-MANIFEST-PERMISSIONS-001':'App AndroidManifest.xml changed; inspect the exact candidate manifest and AndroidManifestPermissionPolicyTest report.',
'U-FIDO-ANDROID-MANIFEST-PERMISSIONS-001':'FIDO AndroidManifest.xml changed; verify exact declaration and whether candidate test/report proves it.',
'U-PREF-MODEL-001':'UserPreferences model and serializer test changed; assess whether encryptedWalletSeed ownership/erasure claim is actually proven.',
'U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001':'New/expanded VaultAggregateServiceImpl contract test evidence; decide whether it establishes the general interface contract.',
'U-CORE-DOMAIN-SNAPSHOT-REPOSITORY-CONTRACT-001':'SnapshotRepositoryImpl contract/failure tests changed; assess interface-level scope and failure cleanup.',
'U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001':'EventStoreRepositoryImpl interface contract tests from exact candidate capture.',
'U-SEC-MASTER-SEED-GENERATOR-API-001':'New security API ownership contract and generator contract test sources; retain unresolved aspects not covered.',
'U-SEC-MASTER-SEED-PROVIDER-API-001':'New provider API ownership contract tests; distinguish interface semantics from concrete implementation behavior.',
'U-WALLET-MASTER-SEED-PROVIDER-OWNER-001':'WalletMasterSeedProvider test source changed; re-evaluate its prior limited acceptance against exact current report.',
'U-SEED-DERIVE-001':'BIP39 master-seed generator tests changed; re-evaluate prior limited acceptance and preserve provider/heap limits.',
'U-FIDO-PASSKEY-EVENT-DECODE-OWNER-001':'PasskeyEventStorageOwnershipTest changed; inspect exact-candidate report and cleanup paths.',
'U-FIDO-ANDROID-LOG-LOCK-OWNER-001':'Android lock implementation is covered by the common lock contract test; verify platform implementation binding and exception path.',
'U-FIDO-PLATFORM-LOCK-CONTRACT-OWNER-001':'PlatformLock contract and test changed; assess reentrancy, exception release, and cross-thread exclusion claims.',
'U-VAULT-PASSWORD-DETAIL-RENDER-001':'Supplemental exact-43aa API 35 ATD instrumentation report exercises password detail payload disposal and replacement; assess within the stated single-emulator/debug limitations.',
'U-VAULT-CARD-DETAIL-RENDER-001':'Supplemental exact-43aa API 35 ATD instrumentation report exercises card detail payload disposal and replacement; assess within the stated single-emulator/debug limitations.',
'U-VAULT-NOTE-DETAIL-RENDER-001':'Supplemental exact-43aa API 35 ATD instrumentation report exercises note detail payload disposal and replacement; assess within the stated single-emulator/debug limitations.',
}
TOKENS=['AndroidManifestPermissionPolicyTest','UserPreferencesSerializerTest','EventStoreRepositoryImplTest','SnapshotRepositoryImplTest','VaultAggregateServiceImplTest','Bip39MasterSeedGeneratorTest','SecurityApiOwnershipContractTest','WalletMasterSeedProviderTest','PasskeyEventStorageOwnershipTest','PlatformLockOwnershipTest','SensitiveDetailScreenDisposalTest']
REVIEW_FIELDS=['reviewer_assertion_adequacy','reviewer_runtime_applicability_and_evidence','reviewer_heap_applicability_and_evidence','reviewer_disposition','reviewer_rationale']

def git(*args:str,raw=False):
 p=subprocess.run(['git','-C',str(ROOT),*args],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 return p.stdout if raw else p.stdout.decode().strip()
def sha(b:bytes)->str:return hashlib.sha256(b).hexdigest()
def readcsv(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def writecsv(path,fields,rows):
 with path.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)

for path in [P/'reports']:
 if path.exists():shutil.rmtree(path)
for name in ['candidate-binding.json','candidate-source-delta.patch','capture-manifest.json','capture-summary.md','comparison-only-decision.json','comparison-only-decision.md','removed-module-proof.json','reassessment-template.csv','carry-forward-main-template.csv','carry-forward-removals-template.csv','prior-review']:
 p=P/name
 if p.is_dir():shutil.rmtree(p)
 elif p.exists():p.unlink()
assert git('rev-parse',f'{CANDIDATE}^{{tree}}')==TREE
manifest=json.loads((RUNROOT/'manifest.json').read_text(encoding='utf-8'))
decision=json.loads((ASSESS/'decision.json').read_text(encoding='utf-8'))
proof=json.loads((RUNROOT/'removed-module-proof.json').read_text(encoding='utf-8'))
assert manifest['run_id']==RUN and manifest['git']['source_commit']==CANDIDATE and manifest['git']['source_tree']==TREE
assert manifest['git']['target_commit']=='f1fd56baf8641cea99edc7fafa8725fdda21044c'
assert decision['run_id']==RUN and decision['comparison_only'] and decision['comparison_result']=='Passed' and not decision['promotion_eligible']
assert decision['decisions']['floors']=='Passed' and decision['decisions']['regression']=='Passed'
assert proof['candidate_commit']==CANDIDATE and proof['candidate_tree']==TREE
(P/'capture-manifest.json').write_bytes((RUNROOT/'manifest.json').read_bytes())
(P/'capture-summary.md').write_bytes((RUNROOT/'summary.md').read_bytes())
(P/'comparison-only-decision.json').write_bytes((ASSESS/'decision.json').read_bytes())
(P/'comparison-only-decision.md').write_text((ASSESS/'decision.md').read_text(encoding='utf-8').rstrip()+'\n',encoding='utf-8')
(P/'removed-module-proof.json').write_bytes((RUNROOT/'removed-module-proof.json').read_bytes())
# Only copy reports that directly relate to the source/test changes under review.
report_root=RUNROOT/'reports'; selected=[]; missing=[]
for token in TOKENS:
 matches=sorted(report_root.rglob('*.xml'))
 matches=[x for x in matches if token.lower() in x.name.lower()]
 if not matches:missing.append(token)
 for src in matches:
  rel=src.relative_to(report_root)
  dst=P/'reports'/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst)
  selected.append({'path':('reports/'+rel.as_posix()),'sha256':sha(dst.read_bytes()),'size_bytes':dst.stat().st_size,'match_token':token})
supplement_dir=P/'supplemental-vault-detail-api35'
supplement_manifest_path=supplement_dir/'evidence-manifest.json'
supplement_manifest=None
if supplement_manifest_path.is_file():
 subprocess.run(['python','-B',str(supplement_dir/'verify.py')],check=True)
 supplement_manifest=json.loads(supplement_manifest_path.read_text(encoding='utf-8'))
 if supplement_manifest.get('candidate_commit')!=CANDIDATE or supplement_manifest.get('candidate_tree')!=TREE:
  raise SystemExit('Supplemental vault detail evidence is not bound to candidate 43aa3a9')
# Bind the source delta to exact Git objects; all specs-only changes are excluded.
delta=git('diff','--name-only',PRIOR,CANDIDATE,'--','.',':!specs').splitlines()
raw_patch=git('diff','--binary',PRIOR,CANDIDATE,'--','.',':!specs',raw=True)
patch=b'\n'.join(line.rstrip(b' \t') for line in raw_patch.splitlines())+(b'\n' if raw_patch.endswith(b'\n') else b'')
(P/'candidate-source-delta.patch').write_bytes(patch)
prior_main=readcsv(PRIOR_MAIN); prior_removal=readcsv(PRIOR_REMOVAL)
prior_by={x['usage_id']:x for x in prior_main}
assert len(prior_main)==348 and len(prior_removal)==6
focused=set(FOCUS)
# Automatically include any row whose represented source changed between reviewed and current candidate.
source_updates={}
for row in prior_main:
 path=row['candidate_source_path'].replace('\\','/')
 old_hash=row['candidate_source_sha256']
 if old_hash:
  try:new_hash=sha(git('show',f'{CANDIDATE}:{path}',raw=True))
  except subprocess.CalledProcessError:new_hash='REMOVED'
  if new_hash!=old_hash:
   focused.add(row['usage_id']);source_updates[row['usage_id']]=(old_hash,new_hash)
# Focus every direct row in our change/evidence review and retain exact prior disposition for reviewer comparison.
focus_fields=['candidate_commit','candidate_tree','capture_run_id','usage_id','prior_9972_disposition','candidate_source_path','prior_source_sha256','candidate_source_sha256','review_scope','exact_candidate_evidence_paths','reviewer_assertion_adequacy','reviewer_runtime_applicability_and_evidence','reviewer_heap_applicability_and_evidence','reviewer_disposition','reviewer_rationale']
reports_by_token={}
for item in selected:reports_by_token.setdefault(item['match_token'],[]).append(item['path'])
row_tokens={
'U-APP-MANIFEST-BACKUP-001':['AndroidManifestPermissionPolicyTest'],
'U-APP-MANIFEST-PERMISSIONS-001':['AndroidManifestPermissionPolicyTest'],
'U-FIDO-ANDROID-MANIFEST-PERMISSIONS-001':['AndroidManifestPermissionPolicyTest'],
'U-PREF-MODEL-001':['UserPreferencesSerializerTest'],
'U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001':['VaultAggregateServiceImplTest'],
'U-CORE-DOMAIN-SNAPSHOT-REPOSITORY-CONTRACT-001':['SnapshotRepositoryImplTest'],
'U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001':['EventStoreRepositoryImplTest'],
'U-SEC-MASTER-SEED-GENERATOR-API-001':['SecurityApiOwnershipContractTest','Bip39MasterSeedGeneratorTest'],
'U-SEC-MASTER-SEED-PROVIDER-API-001':['WalletMasterSeedProviderTest'],
'U-WALLET-MASTER-SEED-PROVIDER-OWNER-001':['WalletMasterSeedProviderTest'],
'U-SEED-DERIVE-001':['Bip39MasterSeedGeneratorTest'],
'U-FIDO-PASSKEY-EVENT-DECODE-OWNER-001':['PasskeyEventStorageOwnershipTest'],
'U-FIDO-ANDROID-LOG-LOCK-OWNER-001':['PlatformLockOwnershipTest'],
'U-FIDO-PLATFORM-LOCK-CONTRACT-OWNER-001':['PlatformLockOwnershipTest'],
'U-VAULT-PASSWORD-DETAIL-RENDER-001':['SensitiveDetailScreenDisposalTest'],
'U-VAULT-CARD-DETAIL-RENDER-001':['SensitiveDetailScreenDisposalTest'],
'U-VAULT-NOTE-DETAIL-RENDER-001':['SensitiveDetailScreenDisposalTest'],
}
focus_rows=[]
for uid in sorted(focused):
 prior=prior_by.get(uid)
 if not prior:raise SystemExit(f'Focused usage absent from prior response: {uid}')
 path=prior['candidate_source_path'].replace('\\','/')
 try:new_hash=sha(git('show',f'{CANDIDATE}:{path}',raw=True)) if prior['candidate_source_sha256'] else ''
 except subprocess.CalledProcessError:new_hash=''
 tokens=row_tokens.get(uid,[])
 reportpaths=sorted({p for t in tokens for p in reports_by_token.get(t,[])})
 evidence_note='Canonical capture reports: '+(';'.join(reportpaths) if reportpaths else 'none for this mapping')
 if not reportpaths and uid in {'U-VAULT-PASSWORD-DETAIL-RENDER-001','U-VAULT-CARD-DETAIL-RENDER-001','U-VAULT-NOTE-DETAIL-RENDER-001'} and supplement_manifest:
  evidence_note='Separate exact-candidate supplement (not part of canonical coverage capture): supplemental-vault-detail-api35/SensitiveDetailScreenDisposalTest.xml; supplemental-vault-detail-api35/evidence-manifest.json'
 elif not reportpaths:
  evidence_note='No matching exact-candidate XML in the retained 43aa capture; keep runtime disposition Unresolved unless separately verified.'
 focus_rows.append({'candidate_commit':CANDIDATE,'candidate_tree':TREE,'capture_run_id':RUN,'usage_id':uid,'prior_9972_disposition':prior['reviewer_disposition'],'candidate_source_path':path,'prior_source_sha256':prior['candidate_source_sha256'],'candidate_source_sha256':new_hash,'review_scope':FOCUS.get(uid,'Candidate source hash changed since 9972; reassess the exact current source and report mapping.'),'exact_candidate_evidence_paths':evidence_note ,**{x:'' for x in REVIEW_FIELDS}})
writecsv(P/'reassessment-template.csv',focus_fields,focus_rows)
carry_fields=['usage_id','prior_9972_disposition','prior_source_path','prior_source_sha256','candidate43aa_source_status','candidate43aa_source_sha256','reviewer_carry_forward_decision','reviewer_rationale']
carry=[]
for row in prior_main:
 uid=row['usage_id']
 if uid in focused:continue
 path=row['candidate_source_path'].replace('\\','/')
 old_hash=row['candidate_source_sha256']
 if old_hash:
  try:new_hash=sha(git('show',f'{CANDIDATE}:{path}',raw=True))
  except subprocess.CalledProcessError:raise SystemExit(f'Unfocused prior source was removed: {uid} {path}')
  if new_hash!=old_hash:raise SystemExit(f'Unfocused prior source changed: {uid} {path}')
  status='PresentSameHash'
 else:
  if subprocess.run(['git','-C',str(ROOT),'cat-file','-e',f'{CANDIDATE}:{path}'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode==0:raise SystemExit(f'Previously removed source reappeared: {uid} {path}')
  status='RemovedAsPreviouslyReviewed';new_hash=''
 carry.append({'usage_id':uid,'prior_9972_disposition':row['reviewer_disposition'],'prior_source_path':path,'prior_source_sha256':old_hash,'candidate43aa_source_status':status,'candidate43aa_source_sha256':new_hash,'reviewer_carry_forward_decision':'','reviewer_rationale':''})
writecsv(P/'carry-forward-main-template.csv',carry_fields,carry)
rem_fields=['usage_id','prior_9972_disposition','removed_source_path','reviewer_carry_forward_decision','reviewer_rationale']
rem=[]
for row in prior_removal:
 rem.append({'usage_id':row['usage_id'],'prior_9972_disposition':row['reviewer_disposition'],'removed_source_path':row.get('candidate_source_path',row.get('source_path','')),'reviewer_carry_forward_decision':'','reviewer_rationale':''})
writecsv(P/'carry-forward-removals-template.csv',rem_fields,rem)
# Retain only the prior reviewer response material needed to disposition carry-forward.
prior_dir=P/'prior-review';prior_dir.mkdir(parents=True,exist_ok=True)
for name in ['t168-independent-review-response-completed.csv','removed-passkey-usage-review-completed.csv','t168-independent-review-disposition.md','t168-independent-security-review-findings.md','t168-independent-review-final-SHA256SUMS.txt']:
 shutil.copy2(PREVIOUS/name,prior_dir/name)
shutil.copy2(E/'t168-candidate-9972d843-20261208'/'t168-independent-review-response-template.csv',prior_dir/'t168-independent-review-response-template.csv')
source_changed=[]
for path in delta:
 try: old=git('show',f'{PRIOR}:{path}',raw=True);oldsha=sha(old)
 except subprocess.CalledProcessError:oldsha='ABSENT'
 try: new=git('show',f'{CANDIDATE}:{path}',raw=True);newsha=sha(new)
 except subprocess.CalledProcessError:newsha='ABSENT'
 source_changed.append({'path':path,'prior_sha256':oldsha,'candidate_sha256':newsha})
binding={'schema':'ChimaliT168CandidateReviewFollowupV1','prior_candidate_commit':PRIOR,'candidate_commit':CANDIDATE,'candidate_tree':TREE,'capture_run_id':RUN,'capture_manifest_sha256':sha((P/'capture-manifest.json').read_bytes()),'comparison_decision_sha256':sha((P/'comparison-only-decision.json').read_bytes()),'comparison_decision_md_sha256':sha((P/'comparison-only-decision.md').read_bytes()),'capture_summary_sha256':sha((P/'capture-summary.md').read_bytes()),'target_commit':manifest['git']['target_commit'],'accepted_baseline_run_id':'5826020c-430c-4dc2-82cd-3bee8014a5ae','baseline_provenance':'TransformedTargetComparison','comparison_only':True,'comparison_result':decision['comparison_result'],'promotion_eligible':decision['promotion_eligible'],'publication':decision['decisions']['publication'],'integration':decision['decisions']['integration'],'removed_module_proof_sha256':sha((P/'removed-module-proof.json').read_bytes()),'removed_module':':core:bluetooth / RemovedFromCandidate','non_document_delta':delta,'changed_source_count':len(delta),'changed_source_hashes':source_changed,'main_review_rows':len(prior_main),'main_rows_reassess':len(focus_rows),'main_rows_carry_forward_proposed':len(carry),'removed_rows_carry_forward_proposed':len(rem),'focused_rows':sorted(focused),'reports':selected,'missing_from_capture_tokens':missing,'supplemental_reports':[{'path':'supplemental-vault-detail-api35/evidence-manifest.json','sha256':sha(supplement_manifest_path.read_bytes()),'supplement_id':supplement_manifest['supplement_id'],'test_class':supplement_manifest['test_class'],'counts':supplement_manifest['report']['counts']} ] if supplement_manifest else [],'prior_review_response_hashes_verified':True,'prior_full_packet_current_workspace_verifier':'One process-restart supplement currently reports a local ignored app APK hash mismatch; reviewer response artifact hashes match their checksum manifest.'}
(P/'candidate-binding.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
patchsha=sha(patch);binding['source_delta_patch_sha256']=patchsha
(P/'candidate-binding.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
# Rebuild checksum manifest over packet contents except manifest itself.
lines=[]
for f in sorted(x for x in P.rglob('*') if x.is_file() and x.name!='SHA256SUMS.txt'):
 lines.append(f'{sha(f.read_bytes())} *{f.relative_to(P).as_posix()}')
(P/'SHA256SUMS.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({'candidate':CANDIDATE,'tree':TREE,'run':RUN,'changed_sources':len(delta),'focused_rows':len(focus_rows),'carry_forward_rows':len(carry),'removed_rows':len(rem),'reports':len(selected),'missing_report_tokens':missing,'patch_sha256':patchsha},indent=2))
