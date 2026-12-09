from __future__ import annotations
import csv, hashlib, json, xml.etree.ElementTree as ET
from pathlib import Path
HERE=Path(__file__).resolve().parent

def sha(p:Path)->str:return hashlib.sha256(p.read_bytes()).hexdigest()
def require(ok:bool,msg:str):
    if not ok: raise SystemExit('FAIL: '+msg)
# Validate complete packet manifest, reject missing, changed, duplicate, or escaping entries.
sums=HERE/'SHA256SUMS.txt'; listed={}
for line in sums.read_text(encoding='utf-8-sig').splitlines():
    if not line.strip(): continue
    parts=line.split(None,1); require(len(parts)==2 and len(parts[0])==64,'malformed checksum line')
    name=parts[1].strip().lstrip('*'); p=(HERE/name).resolve()
    require(HERE.resolve() in p.parents and p.is_file(),'unsafe/missing checksum path '+name)
    require(name not in listed,'duplicate checksum path '+name); listed[name]=parts[0].lower()
actual={p.relative_to(HERE).as_posix() for p in HERE.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt'}
require(actual==set(listed),'checksum inventory differs from packet files')
for n,h in listed.items():require(sha(HERE/n)==h,'checksum mismatch '+n)
b=json.loads((HERE/'binding.json').read_text(encoding='utf-8-sig'))
m=json.loads((HERE/'evidence/capture-manifest.json').read_text(encoding='utf-8-sig'))
d=json.loads((HERE/'evidence/comparison-only-decision.json').read_text(encoding='utf-8-sig'))
require(b['schema']=='ChimaliT168InterfaceContractReviewAddendumV1','unsupported binding schema')
require(b['candidate_commit']=='fa7073bcfef3d70b720731574c7ea66fe7136f89' and b['candidate_tree']=='1d9117eb965771fea0ee58748531e1aa35fb3f4f','candidate identity mismatch')
require(m['run_id']==b['capture_run_id']=='808f6e8c-bdcd-4805-afc1-49bc325d6a03','capture run mismatch')
require(m['git']['source_commit']==b['candidate_commit'] and m['git']['source_tree']==b['candidate_tree'],'capture source identity mismatch')
require(m['git']['target_commit']=='f1fd56baf8641cea99edc7fafa8725fdda21044c','original target commit mismatch')
require(m['decisions']['collection']=='Complete' and m['decisions']['tests']=='Passed','capture was not complete/passing')
require(d['run_id']==b['capture_run_id'] and d['decision_type']=='TransformedTargetComparisonOnly','comparison decision binding mismatch')
require(d['comparison_result']=='Passed' and d['promotion_eligible'] is False and d['decisions']['publication']=='Pending' and d['decisions']['integration']=='Unverified','comparison/release limits changed')
require(sha(HERE/'evidence/capture-manifest.json')==b['capture_manifest_sha256'],'capture manifest digest mismatch')
require(sha(HERE/'evidence/comparison-only-decision.json')==b['decision_sha256'],'comparison decision digest mismatch')
# Verify transformed target readback and authenticated owner acceptance record.
idx=json.loads((HERE/'baseline/current.json').read_text(encoding='utf-8-sig'))
accept=HERE/'baseline/target-refresh-acceptance.json'; bm=json.loads((HERE/'baseline/manifest.json').read_text(encoding='utf-8-sig'))
require(idx['run_id']==b['target_baseline_run_id'] and idx['bundle_digest']==b['target_baseline_bundle_digest'],'baseline index mismatch')
require(idx['provenance']=='TransformedTargetComparison' and idx['refresh_method']=='OwnerReviewedAgp951TransformedTargetRefresh','baseline provenance mismatch')
require(sha(accept)==idx['refresh_record_digest'],'owner acceptance record digest mismatch')
require(bm['git']['original_target_commit']=='f1fd56baf8641cea99edc7fafa8725fdda21044c' and bm['toolchain']['android_gradle_plugin']=='9.5.1','target transform/AGP provenance mismatch')
require(json.loads(accept.read_text(encoding='utf-8-sig'))['review_type']=='AcceptedTargetRefresh','target refresh was not accepted')
pub=json.loads((HERE/'baseline/target-publication-receipt.json').read_text(encoding='utf-8-sig'))
require(pub['run_id']==b['target_baseline_run_id'] and pub['bundle_digest']==b['target_baseline_bundle_digest'] and pub['status']=='Published' and pub['content_readback_verified'] is True,'target publication/readback receipt mismatch')
# Bind exact candidate removal proof to the published target inventory and counters.
p=json.loads((HERE/'evidence/removed-module-proof.json').read_text(encoding='utf-8-sig'))
inv=HERE/'baseline/inventory.json'; cnt=HERE/'baseline/counters.json'
require(p['candidate_commit']==b['candidate_commit'] and p['candidate_tree']==b['candidate_tree'],'removal proof candidate mismatch')
require(p['target_tested_commit']==idx['tested_commit'] and p['target_tested_tree']==idx['tested_tree'],'removal proof tested target mismatch')
target_artifacts={x['path']:x['sha256'] for x in bm['artifacts']}
require(target_artifacts.get('inventory.json')==sha(inv) and target_artifacts.get('counters.json')==sha(cnt),'published target file digests differ from manifest')
require(p['target_inventory_digest']==sha(inv) and p['target_counters_digest']==sha(cnt),'removal proof target inventory/counters digest mismatch')
require([x['module_path'] for x in p['removed_modules']]==[':core:bluetooth'],'removed-module disposition mismatch')
target_counters=json.loads(cnt.read_text(encoding='utf-8-sig'))
for module in p['removed_modules']:
    target_rows=[x for x in target_counters['modules'] if x['module_path']==module['module_path']]
    require(len(target_rows)==1,'removed module absent/duplicated in target counters')
    for kind in ('instruction','branch'):
        require(module['target_'+kind]==target_rows[0][kind],'removed module target counts changed')
# Verify source snapshots and exact report files/counters.
# Confirm the copied bytes match their recorded Git blob identities.
import hashlib as _hashlib
for item in b['sources']:
    data=(HERE/'sources'/item['path']).read_bytes()
    git_blob=_hashlib.sha1(b'blob '+str(len(data)).encode()+b'\x00'+data).hexdigest()
    require(git_blob==item['git_blob'],'Git blob identity mismatch '+item['path'])
for item in b['sources']:
    require(sha(HERE/'sources'/item['path'])==item['sha256'],'source snapshot mismatch '+item['path'])
for item in b['reports']:
    captured=[x for x in m['artifacts'] if x['path']==item['path']]
    require(len(captured)==1 and captured[0]['sha256']==item['sha256'],'report not bound by candidate capture manifest '+item['path'])
    path=HERE/item['path']; require(sha(path)==item['sha256'],'report digest mismatch '+item['path'])
    suite=ET.parse(path).getroot()
    for field in ('tests','failures','errors','skipped'):require(int(suite.attrib.get(field,'0'))==item[field],f"report {field} mismatch {item['path']}")
for item in b.get('supplemental_reports',[]):
    path=HERE/item['path']; require(path.is_file() and sha(path)==item['sha256'],'supplemental report digest mismatch '+item['path'])
    suite=ET.parse(path).getroot()
    for field in ('tests','failures','errors','skipped'):require(int(suite.attrib.get(field,'0'))==item[field],f"supplemental report {field} mismatch {item['path']}")
    cases=[f"{x.attrib.get('classname','')}#{x.attrib.get('name','')}" for x in suite.iter('testcase')]
    require(cases==[item['testcase']],'supplemental test method mismatch '+item['path'])
execution_path=HERE/'supplemental-app-clipboard-di/execution.json'
execution=json.loads(execution_path.read_text(encoding='utf-8-sig'))
require(sha(execution_path)==b['supplemental_execution_sha256'],'supplemental execution record digest mismatch')
require(execution['candidate_commit']==b['candidate_commit'] and execution['candidate_tree']==b['candidate_tree'],'supplemental candidate identity mismatch')
require(execution['canonical_capture_run_id']==b['capture_run_id'] and execution['device']['api_level']==35,'supplemental run/device binding mismatch')
require(execution['test']['class']=='com.chimali.di.VaultPasskeyWiringTest' and execution['test']['method']=='productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder','supplemental test identity mismatch')
require(execution['test']['tests']==1 and execution['test']['passed']==1 and not any(execution['test'][x] for x in ('failures','errors','skipped')),'supplemental test result is not a clean 1/1 pass')
require(execution['gradle_transcript']['build_successful'] is True,'supplemental Gradle transcript lacks success marker')
require(sha(HERE/'supplemental-app-clipboard-di/gradle-output.txt')==execution['gradle_transcript']['sha256'],'supplemental Gradle transcript digest mismatch')
require(execution['report']['sha256']==b['supplemental_reports'][0]['sha256'],'supplemental execution/report digest mismatch')
require('connectedShrunkDebugAndroidTest' in execution['gradle_command'] and execution['test']['method'] in execution['gradle_command'],'supplemental invocation does not select the reviewed test')
# All requested reviewer fields remain blank; row sets are complete and unique.
def rows(name):
    with (HERE/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
focused=rows('reassessment-template.csv'); carry=rows('carry-forward-main-template.csv'); removed=rows('carry-forward-removals-template.csv')
require(len(focused)==6 and {r['usage_id'] for r in focused}==set(b['focused_rows']),'focused rows mismatch')
review_fields=['reviewer_assertion_adequacy','reviewer_runtime_and_evidence','reviewer_heap_and_evidence','reviewer_disposition','reviewer_rationale']
require(all(not r[f].strip() for r in focused for f in review_fields),'focused reviewer fields are not blank')
require(len(carry)==342 and len({r['usage_id'] for r in carry})==342,'main carry-forward set mismatch')
require(len(removed)==6 and len({r['usage_id'] for r in removed})==6,'removed path set mismatch')
require(all(not r['reviewer_carry_forward_decision'].strip() and not r['reviewer_rationale'].strip() for r in carry+removed),'carry-forward fields are not blank')
require(len({r['usage_id'] for r in focused+carry})==348,'main usage set does not total 348 unique rows')
print('PASS: checksums; exact candidate/capture; transformed target acceptance; removed-module proof; source/report bindings; 6 focused + 342 carry-forward + 6 removal templates')
