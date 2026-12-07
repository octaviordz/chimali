#!/usr/bin/env python3
"""Verify candidate-bound HMAC/CTAP navigation evidence."""
import csv, hashlib, json, pathlib, sys, xml.etree.ElementTree as ET
P=pathlib.Path(__file__).resolve().parent
ROOT=P.parents[1]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 errors=[]; packet=ROOT; m=json.loads((P/"evidence-map.json").read_text(encoding="utf-8")); summary=json.loads((packet/"packet-summary.json").read_text(encoding="utf-8")); inv=json.loads((packet/"t168-candidate-source-inventory.json").read_text(encoding="utf-8-sig")); manifest=json.loads((packet/"candidate-run/manifest.json").read_text(encoding="utf-8-sig"));
 identity=(summary["candidate_commit"],summary["candidate_tree"],summary["capture_run_id"]); actual=(m.get("candidateCommit"),m.get("candidateTree"),m.get("captureRunId"));
 if identity!=actual or (manifest.get("git",{}).get("source_commit"),manifest.get("git",{}).get("source_tree"),manifest.get("run_id"))!=identity: errors.append("candidate/run identity mismatch")
 if m.get("schema")!="t168-hmac-secret-boundary-evidence/v1": errors.append("schema mismatch")
 sources={x["path"]:x["sha256"] for x in inv["files"]};
 for e in m.get("evidence",[]):
  for pkey,hkey,ikey in (("productionSourcePath","productionSourceSha256","productionSourceInventoryIncluded"),("testSourcePath","testSourceSha256","testSourceInventoryIncluded")):
   if e.get(ikey) and sources.get(e.get(pkey))!=e.get(hkey): errors.append(f"candidate source inventory mismatch: {e.get(pkey)}")
   if not e.get(ikey) and e.get(pkey) in sources: errors.append(f"source inventory inclusion flag mismatch: {e.get(pkey)}")
  rp=(packet/e["reportPath"]).resolve()
  if not rp.is_relative_to((packet/"candidate-run").resolve()) or not rp.is_file() or sha(rp)!=e.get("reportSha256"): errors.append(f"report path/hash mismatch: {e.get('reportPath')}"); continue
  x=ET.parse(rp).getroot(); counts={k:int(x.attrib.get(k,"0")) for k in ("tests","failures","errors","skipped")}
  if x.attrib.get("name")!=e.get("suite") or counts!=e.get("counters"): errors.append(f"suite counters mismatch: {e.get('reportPath')}")
  cases={c.attrib.get("name") for c in x.findall("testcase")}
  if not set(e.get("testCases",[])).issubset(cases): errors.append(f"test cases missing: {e.get('reportPath')}")
 rows=list(csv.DictReader((packet/"t168-independent-review-response-template.csv").open(encoding="utf-8-sig",newline=""))); row=next((r for r in rows if r["usage_id"]=="U-FIDO-HMAC-PROCESSOR-OWNER-001"),None)
 if not row or row["matching_suite_count"]!="1" or row["reviewer_disposition"]: errors.append("direct row or blank reviewer status changed")
 if m.get("protocolBoundary",{}).get("ctapHmacSecret","").startswith("Implemented"): errors.append("unsupported protocol represented as implemented")
 if errors: print("\n".join(errors)); return 1
 print(f"PASS: {len(m['evidence'])} exact-candidate HMAC/CTAP evidence mappings; source inventory, reports, counters, test cases, and blank reviewer disposition verified."); return 0
if __name__=="__main__": sys.exit(main())
