from __future__ import annotations
import argparse, csv, hashlib, json, shutil, subprocess, xml.etree.ElementTree as ET
from pathlib import Path

ap=argparse.ArgumentParser()
ap.add_argument('--repo',required=True); ap.add_argument('--run',required=True)
ap.add_argument('--prior',required=True); ap.add_argument('--baseline',required=True); ap.add_argument('--decision',required=True)
ap.add_argument('--out',required=True)
a=ap.parse_args()
repo=Path(a.repo).resolve(); run=Path(a.run).resolve(); prior=Path(a.prior).resolve()
baseline=Path(a.baseline).resolve(); out=Path(a.out).resolve()
def sha(b:bytes)->str:return hashlib.sha256(b).hexdigest()
def readcsv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def writecsv(p,rows,fields):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)
def git(*args):return subprocess.check_output(['git','-C',str(repo),*args])
commit='fa7073bcfef3d70b720731574c7ea66fe7136f89'
tree=git('rev-parse',f'{commit}^{{tree}}').decode().strip()
assert tree=='1d9117eb965771fea0ee58748531e1aa35fb3f4f',tree
manifest=json.loads((run/'manifest.json').read_text(encoding='utf-8-sig'))
decision=json.loads((Path(a.decision)).read_text(encoding='utf-8-sig'))
assert manifest['run_id']=='808f6e8c-bdcd-4805-afc1-49bc325d6a03'
assert manifest['git']['source_commit']==commit and manifest['git']['source_tree']==tree
assert manifest['decisions']['collection']=='Complete' and manifest['decisions']['tests']=='Passed'
assert decision['decision_type']=='TransformedTargetComparisonOnly' and decision['comparison_result']=='Passed'
assert decision['promotion_eligible'] is False and decision['decisions']['integration']=='Unverified'
reviewed=readcsv(prior/'reassessment-completed.csv')+readcsv(prior/'carry-forward-main-completed.csv')
removals=readcsv(prior/'carry-forward-removals-completed.csv')
assert len(reviewed)==348 and len({r['usage_id'] for r in reviewed})==348
assert len(removals)==6 and all(r['reviewer_carry_forward_decision']=='Accept carry-forward' for r in removals)
focus_ids={
 'U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001',
 'U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001',
 'U-CORE-DOMAIN-SNAPSHOT-REPOSITORY-CONTRACT-001',
 'U-SEC-MASTER-SEED-GENERATOR-API-001',
 'U-SEC-MASTER-SEED-PROVIDER-API-001',
 'U-APP-CLIPBOARD-DI-001',
}
prior_by_id={r['usage_id']:r for r in reviewed}
assert focus_ids.issubset(prior_by_id)
def prevsrc(r):
    return (r.get('candidate_source_path') or r.get('prior_source_path') or '').replace('\\','/')
def prevhash(r):
    return (r.get('candidate_source_sha256') or r.get('candidate43aa_source_sha256') or '').lower()
carry=[]; focus=[]
for r in reviewed:
    uid=r['usage_id']; path=prevsrc(r); expected=prevhash(r); current=''
    if path and expected:
        try: current=sha(git('show',f'{commit}:{path}'))
        except subprocess.CalledProcessError: current=''
    if uid in focus_ids:
        focus.append(r); continue
    if expected and current!=expected:
        raise SystemExit(f'Unfocused production source changed: {uid} {path} expected={expected} actual={current}')
    carry.append({'usage_id':uid,'prior_43aa_disposition':r.get('reviewer_disposition') or r.get('prior_9972_disposition'),'candidate_source_path':path,'prior_candidate_source_sha256':expected,'current_candidate_source_sha256':current,'reviewer_carry_forward_decision':'','reviewer_rationale':''})
assert len(carry)==342 and len(focus)==6,(len(carry),len(focus))
for row in removals:
    path=(row.get('removed_source_path') or '').replace('\\','/')
    assert not path or subprocess.run(['git','-C',str(repo),'cat-file','-e',f'{commit}:{path}'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode!=0
# The only Kotlin source changes since reviewed candidate are the interface-typed tests listed below.
all_changed=[x.decode().replace('\\','/') for x in git('diff','--name-only','43aa3a965b52057f4b89d10d092785c314a3c180',commit,'--','*.kt').splitlines()]
changed=[x for x in all_changed if x.startswith(('core/','feature/'))]
expected_changed=[
'core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/SnapshotRepositoryImplTest.kt',
'feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyAggregateServiceImplTest.kt']
assert sorted(changed)==sorted(expected_changed),changed
mappings={
'U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001':{
 'source_paths':['core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/AggregateService.kt','core/data/src/main/kotlin/com/chimali/core/data/eventsourcing/VaultAggregateServiceImpl.kt','feature/fido2/src/commonMain/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyAggregateServiceImpl.kt'],
 'test_paths':['core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultAggregateServiceImplTest.kt','feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyAggregateServiceImplTest.kt'],
 'reports':['reports/tests/core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.VaultAggregateServiceImplTest.xml','reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyAggregateServiceImplTest.xml'],
 'scope':'Both active aggregate implementations are invoked through AggregateService-typed service properties; assess behavior covered by the 16/16 Vault and 18/18 Passkey suites. Concrete construction remains the fixture mechanism.'},
'U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001':{
 'source_paths':['core/domain/src/commonMain/kotlin/com/chimali/core/domain/repository/EventStoreRepository.kt','core/data/src/main/kotlin/com/chimali/core/data/eventsourcing/EventStoreRepositoryImpl.kt','feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyEventStoreRepositoryImpl.kt'],
 'test_paths':['core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/EventStoreRepositoryImplTest.kt','feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyEventStorageOwnershipTest.kt'],
 'reports':['reports/tests/core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.EventStoreRepositoryImplTest.xml','reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventStorageOwnershipTest.xml'],
 'scope':'Both active repository implementations have exact-candidate tests using EventStoreRepository-typed references for relevant operations; assess only the methods and ownership scenarios actually exercised by 9/9 and 24/24 suites.'},
'U-CORE-DOMAIN-SNAPSHOT-REPOSITORY-CONTRACT-001':{
 'source_paths':['core/domain/src/commonMain/kotlin/com/chimali/core/domain/repository/SnapshotRepository.kt','core/data/src/main/kotlin/com/chimali/core/data/eventsourcing/SnapshotRepositoryImpl.kt','feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/eventsourcing/PasskeySnapshotRepositoryImpl.kt'],
 'test_paths':['core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/SnapshotRepositoryImplTest.kt','feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyEventStorageOwnershipTest.kt'],
 'reports':['reports/tests/core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.SnapshotRepositoryImplTest.xml','reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventStorageOwnershipTest.xml'],
 'scope':'Both active repository implementations have exact-candidate tests using SnapshotRepository-typed references for relevant operations; assess only methods and ownership scenarios covered by the 9/9 and 24/24 suites.'},
'U-SEC-MASTER-SEED-GENERATOR-API-001':{
 'source_paths':['core/security/src/commonMain/kotlin/com/chimali/core/security/api/MasterSeedGenerator.kt','core/security/src/androidMain/kotlin/com/chimali/core/security/impl/Bip39MasterSeedGenerator.kt'],
 'test_paths':['core/security/src/androidHostTest/kotlin/com/chimali/core/security/impl/MasterSeedGeneratorContractTest.kt','core/security/src/androidHostTest/kotlin/com/chimali/core/security/impl/Bip39MasterSeedGeneratorTest.kt','core/security/src/androidHostTest/kotlin/com/chimali/core/security/impl/SecurityApiOwnershipContractTest.kt'],
 'reports':['reports/tests/core/security/build/test-results/testAndroidHostTest/TEST-com.chimali.core.security.impl.Bip39MasterSeedGeneratorTest.xml','reports/tests/core/security/build/test-results/testAndroidHostTest/TEST-com.chimali.core.security.impl.SecurityApiOwnershipContractTest.xml'],
 'scope':'The reusable abstract conformance suite accepts a MasterSeedGenerator interface reference and the production Android implementation inherits it; the direct API test also calls through the interface. Assess only the documented 24-word profile, borrowed mnemonic, independent caller-owned outputs and validation covered by these exact host reports. There is one production implementation in the included Android source set; no other platform implementation or runtime is claimed.'},
'U-SEC-MASTER-SEED-PROVIDER-API-001':{
 'source_paths':['core/security/src/commonMain/kotlin/com/chimali/core/security/api/MasterSeedProvider.kt','feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProvider.kt'],
 'test_paths':['feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/MasterSeedProviderContractTest.kt','feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProviderTest.kt'],
 'reports':['reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.WalletMasterSeedProviderTest.xml'],
'scope':'The reusable abstract conformance suite tests through a MasterSeedProvider reference and the production Android provider inherits it. Assess only the owner/generation fencing, independent getter ownership and import-buffer erasure cases exercised by the exact 21/21 host report. There is one production implementation in the included Android source set; no other platform implementation or runtime is claimed.'},
'U-APP-CLIPBOARD-DI-001':{
 'source_paths':['app/src/main/kotlin/com/chimali/ChimaliApplication.kt','core/common/src/commonMain/kotlin/com/chimali/core/clipboard/ClipboardManagerService.kt','core/common/src/commonMain/kotlin/com/chimali/core/clipboard/di/ClipboardModule.kt','core/common/src/androidMain/kotlin/com/chimali/core/clipboard/AndroidClipboardManagerService.kt'],
 'test_paths':['app/src/androidTest/kotlin/com/chimali/di/VaultPasskeyWiringTest.kt'],
 'reports':[],
 'supplemental_reports':['supplemental-app-clipboard-di/TEST-VaultPasskeyWiringTest.xml'],
 'scope':'The exact fa7073 candidate app instrumentation test resolves ClipboardManagerService from the running ChimaliApplication Koin graph and from isolated graphs in both core/feature module orders. Assess only DI binding resolution on API 35 ATD shrunkDebug (1/1); it does not test clipboard publication/cleanup, production R8/signing, or other platform/runtime behavior.'}}
assert {r['usage_id'] for r in focus}==focus_ids
(out/'evidence').mkdir(parents=True,exist_ok=True); (out/'sources').mkdir(exist_ok=True); (out/'reports').mkdir(exist_ok=True); (out/'baseline').mkdir(exist_ok=True); (out/'prior-review').mkdir(exist_ok=True)
# capture artifacts needed to independently bind this narrow addendum
for rel,name in [('manifest.json','capture-manifest.json'),('summary.md','capture-summary.md'),('counters.json','candidate-counters.json'),('inventory.json','candidate-inventory.json'),('removed-module-proof.json','removed-module-proof.json')]:
    shutil.copy2(run/rel,out/'evidence'/name)
shutil.copy2(Path(a.decision),out/'evidence/comparison-only-decision.json')
shutil.copy2(Path('D:/temp/t168-candidate-fa7073-assessment-comparison-only/decision.md'),out/'evidence/comparison-only-decision.md')
# Accepted target readback artifacts and authenticated owner acceptance receipt.
for rel,name in [('baselines/current.json','current.json'),('runs/5826020c-430c-4dc2-82cd-3bee8014a5ae/manifest.json','manifest.json'),('runs/5826020c-430c-4dc2-82cd-3bee8014a5ae/inventory.json','inventory.json'),('runs/5826020c-430c-4dc2-82cd-3bee8014a5ae/counters.json','counters.json'),('assessments/5826020c-430c-4dc2-82cd-3bee8014a5ae/target-refresh-acceptance.json','target-refresh-acceptance.json'),('target-publication-receipt.json','target-publication-receipt.json')]:
    src=baseline/rel
    if src.exists(): shutil.copy2(src,out/'baseline'/name)
# Preserve the predecessor disposition package as separate provenance.
for rel,name in [('reassessment-completed.csv','reassessment-completed.csv'),('carry-forward-main-completed.csv','carry-forward-main-completed.csv'),('carry-forward-removals-completed.csv','carry-forward-removals-completed.csv'),('reviewer-disposition.md','reviewer-disposition.md')]:
    shutil.copy2(prior/rel,out/'prior-review'/name)
# Selected sources and reports, bound to candidate Git objects and exact capture artifact hashes.
source_rows=[]; report_rows=[]; supplemental_report_rows=[]; new_focus=[]
for uid,spec in mappings.items():
    for path in spec['source_paths']+spec['test_paths']:
        data=git('show',f'{commit}:{path}')
        dest=out/'sources'/path; dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(data)
        source_rows.append({'path':path,'sha256':sha(data),'git_blob':git('rev-parse',f'{commit}:{path}').decode().strip()})
    for rel in spec.get('reports',[]):
        data=(run/rel).read_bytes(); dest=out/rel; dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(data)
        root=ET.fromstring(data); item={'path':rel,'sha256':sha(data),'tests':int(root.attrib['tests']),'failures':int(root.attrib['failures']),'errors':int(root.attrib.get('errors','0')),'skipped':int(root.attrib.get('skipped','0'))}
        report_rows.append(item)
    for rel in spec.get('supplemental_reports',[]):
        data=(out/rel).read_bytes()
        root=ET.fromstring(data); item={'path':rel,'sha256':sha(data),'tests':int(root.attrib['tests']),'failures':int(root.attrib['failures']),'errors':int(root.attrib.get('errors','0')),'skipped':int(root.attrib.get('skipped','0')),'testcase':'com.chimali.di.VaultPasskeyWiringTest#productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder'}
        supplemental_report_rows.append(item)
    pr=prior_by_id[uid]
    paths='; '.join(spec.get('reports',[])+spec.get('supplemental_reports',[]))
    detail=' '.join(spec['scope'].split())
    new_focus.append({'candidate_commit':commit,'candidate_tree':tree,'capture_run_id':manifest['run_id'],'usage_id':uid,'prior_43aa_disposition':pr.get('reviewer_disposition') or pr.get('prior_9972_disposition'),'candidate_source_path':prevsrc(pr),'candidate_source_sha256':prevhash(pr),'test_and_implementation_scope':detail,'exact_candidate_reports':paths,'reviewer_assertion_adequacy':'','reviewer_runtime_and_evidence':'','reviewer_heap_and_evidence':'','reviewer_disposition':'','reviewer_rationale':''})
writecsv(out/'reassessment-template.csv',new_focus,list(new_focus[0].keys()))
writecsv(out/'carry-forward-main-template.csv',carry,list(carry[0].keys()))
removed=[{'usage_id':r['usage_id'],'prior_43aa_disposition':r['reviewer_carry_forward_decision'] and r['prior_9972_disposition'] or r['prior_9972_disposition'],'removed_source_path':r['removed_source_path'],'reviewer_carry_forward_decision':'','reviewer_rationale':''} for r in removals]
writecsv(out/'carry-forward-removals-template.csv',removed,list(removed[0].keys()))
binding={'schema':'ChimaliT168InterfaceContractReviewAddendumV1','candidate_commit':commit,'candidate_tree':tree,'capture_run_id':manifest['run_id'],'capture_manifest_sha256':sha((out/'evidence/capture-manifest.json').read_bytes()),'decision_sha256':sha((out/'evidence/comparison-only-decision.json').read_bytes()),'target_baseline_run_id':'5826020c-430c-4dc2-82cd-3bee8014a5ae','target_baseline_bundle_digest':'23a671910c4587f303ee542f4e8cfae3458521feaf89d715ba5f0b26f19e253f','target_transform_record_digest':'f8d01a1eae1c28438be596a36d1cfbcd824a10817af286ad5566e8eba01caa6e','removed_module_proof_sha256':sha((out/'evidence/removed-module-proof.json').read_bytes()),'changed_kotlin_test_paths':changed,'focused_rows':sorted(focus_ids),'carry_forward_main_rows':len(carry),'carry_forward_removed_rows':len(removed),'sources':source_rows,'reports':report_rows,'supplemental_reports':supplemental_report_rows,'supplemental_execution_sha256':sha((out/'supplemental-app-clipboard-di/execution.json').read_bytes()),'previous_candidate_review':'43aa3a965b52057f4b89d10d092785c314a3c180 / 285b69ea6f8b88d1d412057e5ca4cb12207ce085','previous_overall_disposition':'Pending; 236 Accepted with limitations / 112 Unresolved; no promotion or release approval'}
(out/'binding.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'candidate':commit,'tree':tree,'run':manifest['run_id'],'focus_rows':len(new_focus),'carry_forward_main':len(carry),'carry_forward_removals':len(removed),'changed_kotlin_test_paths':changed,'reports':report_rows},indent=2))




