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
req(m["git"]["target_commit"]==b["target_commit"]==i["target_commit"],"target commit mismatch")
req(i["run_id"]==bm["run_id"]==b["accepted_target_run_id"] and i["provenance"]=="TransformedTargetComparison","accepted target binding mismatch")
req(bm["git"]["source_commit"]==i["tested_commit"] and bm["git"]["source_tree"]==i["tested_tree"] and bm["git"]["original_target_tree"]==i["target_tree"],"transformed target identity mismatch")
req(proof["candidate_commit"]==b["candidate_commit"] and proof["candidate_tree"]==b["candidate_tree"] and proof["target_original_commit"]==b["target_commit"],"removed-module proof mismatch")
for rel,h in b["candidate_source_sha256"].items():
 blob=subprocess.run(["git","-C",str(ROOT),"show",f"{b['candidate_commit']}:{rel}"],check=True,capture_output=True).stdout; req(hashlib.sha256(blob).hexdigest()==h,"candidate source mismatch: "+rel)
r=P/"reports/WalletMasterSeedProviderTest.xml"; arts=[a for a in m["artifacts"] if a["path"]==b["provider_report_path"]]; req(len(arts)==1 and arts[0]["sha256"]==sha(r)==b["provider_report_sha256"],"test report digest mismatch")
x=ET.parse(r).getroot(); req((x.get("tests"),x.get("failures"),x.get("errors"),x.get("skipped"))==("21","0","0","0"),"JUnit counters mismatch")
cases={c.get("name","") for c in x.findall("testcase")}
for name in b["contract_cases"]: req(name+"()" in cases,"required contract test missing: "+name)
s=[s for s in m["suites"] if s["suite_name"]=="com.chimali.fido2.data.crypto.WalletMasterSeedProviderTest"]; req(len(s)==1 and (s[0]["tests"],s[0]["successful"],s[0]["failed"],s[0]["errors"],s[0]["skipped"])==(21,21,0,0,0),"manifest suite counters mismatch")
req(d["run_id"]==b["capture_run_id"] and d["comparison_only"] is True and d["comparison_result"]=="Passed" and d["promotion_eligible"] is False and d["decisions"]["collection"]=="Complete" and d["decisions"]["tests"]=="Passed" and d["decisions"]["floors"]=="Passed" and d["decisions"]["comparison_compatibility"]=="Compatible" and d["decisions"]["regression"]=="Passed" and d["decisions"]["integration"]=="Unverified","comparison decision mismatch")
with (P/"review-response-template.csv").open(encoding="utf-8",newline="") as f: rows=list(csv.DictReader(f))
req(len(rows)==1 and rows[0]["usage_id"]=="U-SEC-MASTER-SEED-PROVIDER-API-001" and not rows[0]["reviewer_disposition"],"review template mismatch")
print("PASS: candidate, capture, baseline, removal proof, provider source/report, contract cases, comparison-only decision, reviewer template and packet checksums verified")
