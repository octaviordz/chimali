#!/usr/bin/env python3
import csv,hashlib,json,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
P=Path(__file__).resolve().parent
ROOT=Path(subprocess.run(["git","-C",str(P),"rev-parse","--show-toplevel"],check=True,text=True,capture_output=True).stdout.strip())
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def req(ok,msg):
 if not ok: raise SystemExit("FAIL: "+msg)
for line in (P/"SHA256SUMS.txt").read_text().splitlines():
 h,rel=line.split("  ",1); req(sha(P/rel)==h,"checksum mismatch: "+rel)
b=json.loads((P/"candidate-binding.json").read_text()); m=json.loads((P/"capture-manifest.json").read_text()); d=json.loads((P/"assessment/comparison-only-decision.json").read_text()); i=json.loads((P/"baseline/current.json").read_text()); bm=json.loads((P/"baseline/manifest.json").read_text()); proof=json.loads((P/"removed-module-proof.json").read_text())
req(m["run_id"]==b["capture_run_id"] and m["git"]["source_commit"]==b["candidate_commit"] and m["git"]["source_tree"]==b["candidate_tree"],"candidate/capture identity mismatch")
req(sha(P/"capture-manifest.json")==b["capture_manifest_sha256"],"capture manifest digest mismatch")
req(m["git"]["target_commit"]==b["target_commit"]==i["target_commit"],"target commit mismatch")
req(i["run_id"]==bm["run_id"]==b["accepted_target_run_id"] and i["provenance"]=="TransformedTargetComparison","accepted target binding mismatch")
req(bm["git"]["source_commit"]==i["tested_commit"] and bm["git"]["source_tree"]==i["tested_tree"] and bm["git"]["original_target_tree"]==i["target_tree"],"transformed target identity mismatch")
req(proof["candidate_commit"]==b["candidate_commit"] and proof["candidate_tree"]==b["candidate_tree"] and proof["target_original_commit"]==b["target_commit"],"removed-module proof mismatch")
req(sha(P/"removed-module-proof.json")==b["removed_module_proof_sha256"],"removed-module proof digest mismatch")
for rel,h in b["candidate_source_sha256"].items():
 blob=subprocess.run(["git","-C",str(ROOT),"show",f"{b['candidate_commit']}:{rel}"],check=True,capture_output=True).stdout; req(hashlib.sha256(blob).hexdigest()==h,"candidate source mismatch: "+rel)
 req(sha(P/"sources"/Path(rel).name)==h,"packet source copy mismatch: "+rel)
checks=[("provider",b["provider_report_path"],"reports/WalletMasterSeedProviderTest.xml",b["provider_report_sha256"],b["provider_suite"],b["contract_cases"]),("generator",b["generator_report_path"],"reports/Bip39MasterSeedGeneratorTest.xml",b["generator_report_sha256"],b["generator_suite"],b["generator_contract_cases"])]
checks += [(r["suite_name"],r["report_path"],r["local_path"],r["report_sha256"],{"suite_name":r["suite_name"],"tests":r["tests"]},r["required_cases"]) for r in b["additional_reports"]]
for label,path,local,digest,suite,cases in checks:
 r=P/local; arts=[a for a in m["artifacts"] if a["path"]==path]; req(len(arts)==1 and arts[0]["sha256"]==sha(r)==digest,label+" report digest mismatch")
 x=ET.parse(r).getroot(); req((x.get("tests"),x.get("failures"),x.get("errors"),x.get("skipped"))==(str(suite["tests"]),"0","0","0"),label+" JUnit counters mismatch")
 names={c.get("name","").removesuffix("()") for c in x.findall("testcase")}
 for name in cases: req(name in names,label+" required contract test missing: "+name)
 s=[s for s in m["suites"] if s["suite_name"]==suite["suite_name"]]; req(len(s)==1 and (s[0]["tests"],s[0]["successful"],s[0]["failed"],s[0]["errors"],s[0]["skipped"])==(suite["tests"],suite["tests"],0,0,0),label+" manifest suite counters mismatch")
req(d["run_id"]==b["capture_run_id"] and d["comparison_only"] is True and d["comparison_result"]=="Passed" and d["promotion_eligible"] is False and d["decisions"]["collection"]=="Complete" and d["decisions"]["tests"]=="Passed" and d["decisions"]["floors"]=="Passed" and d["decisions"]["comparison_compatibility"]=="Compatible" and d["decisions"]["regression"]=="Passed" and d["decisions"]["publication"]=="Pending" and d["decisions"]["integration"]=="Unverified","comparison decision mismatch")
with (P/"review-response-template.csv").open(encoding="utf-8",newline="") as f: rows=list(csv.DictReader(f))
expected={"U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001","U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001","U-CORE-DOMAIN-SNAPSHOT-REPOSITORY-CONTRACT-001","U-CRYPTO-AES-GCM-API-001","U-CRYPTO-HMAC-API-001","U-SEC-MASTER-SEED-GENERATOR-API-001","U-SEC-MASTER-SEED-PROVIDER-API-001"}
req({r["usage_id"] for r in rows}==expected,"review template row set mismatch")
orig=ROOT/"specs/065-security-secret-cleanup/evidence/t168-candidate-9972d843-20261208/t168-independent-review-response-template.csv"
with orig.open(encoding="utf-8-sig",newline="") as f: template={r["usage_id"]:r for r in csv.DictReader(f)}
for r in rows:
 req(all(r[k]==template[r["usage_id"]][k] for k in r if not k.startswith("reviewer_")),"packet-owned template fields changed: "+r["usage_id"])
 req(all(not v for k,v in r.items() if k.startswith("reviewer_")),"reviewer template is not blank: "+r["usage_id"])
print("PASS: exact candidate/capture, transformed target, removal proof, seven API rows, six JUnit suites, source/report bindings, decision and packet checksums verified")
