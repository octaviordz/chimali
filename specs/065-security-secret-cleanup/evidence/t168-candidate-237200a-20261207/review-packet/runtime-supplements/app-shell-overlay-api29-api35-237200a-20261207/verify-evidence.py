#!/usr/bin/env python3
"""Verify exact-candidate app shell overlay evidence."""
import csv,hashlib,json,pathlib,sys
P=pathlib.Path(__file__).resolve().parent; PACKET=P.parents[1]
def fail(s): print(s); return 1
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 m=json.loads((P/"evidence-manifest.json").read_text(encoding="utf-8")); summary=json.loads((PACKET/"packet-summary.json").read_text(encoding="utf-8")); inv=json.loads((PACKET/"t168-candidate-source-inventory.json").read_text(encoding="utf-8-sig")); identity=(summary["candidate_commit"],summary["candidate_tree"],summary["capture_run_id"]); actual=(m.get("candidateCommit"),m.get("candidateTree"),m.get("canonicalCaptureRunId"))
 if identity!=actual:return fail("candidate/tree/capture mismatch")
 if m.get("usageIds")!=["U-APP-SHELL-OVERLAY-001","U-APP-SHELL-OVERLAY-TEST-001"]:return fail("usage row mismatch")
 sources={x["path"]:x["sha256"] for x in inv["files"]}
 for k in ("productionSource","testSource"):
  s=m[k]
  if sources.get(s["path"])!=s["sha256"] or s["sha256"]!=s["candidateInventorySha256"]:return fail(f"candidate inventory mismatch: {s['path']}")
 runner=P/m["runner"]["packetCopy"]
 if not runner.is_file() or sha(runner)!=m["runner"]["sha256"]:return fail("runner hash mismatch")
 if len(m.get("runs",[]))!=2:return fail("expected two device runs")
 for r in m["runs"]:
  d=r["device"]
  if d["apiLevel"]!=d["expectedApiLevel"] or d["apiLevel"] not in (29,35):return fail("API level mismatch")
  if d["apiLevel"]==29 and (d["model"]!="Mi A2" or d["device"]!="jasmine_sprout"):return fail("API 29 device mismatch")
  if d["apiLevel"]==35 and "ATD" not in d["model"]:return fail("API 35 device mismatch")
  log=(P/r["transcriptPath"]).resolve()
  if not log.is_relative_to(P.resolve()) or not log.is_file() or sha(log)!=r["transcriptSha256"]:return fail("transcript hash/path mismatch")
  content=log.read_text(encoding="utf-8",errors="replace")
  if "OK (2 tests)" not in content or "Post-cleanup target packages: " not in content or "Post-cleanup test packages: " not in content:return fail("test pass or cleanup missing")
  if not r.get("postCleanupPackagesAbsent") or r.get("tests",{}).get("passed")!=2 or r["tests"].get("failures") or r["tests"].get("errors"):return fail("test outcomes/cleanup mismatch")
 fields=("reviewer_assertion_adequacy","reviewer_runtime_applicability_and_evidence","reviewer_heap_applicability_and_evidence","reviewer_disposition","reviewer_rationale")
 rows=list(csv.DictReader((PACKET/"t168-independent-review-response-template.csv").open(encoding="utf-8-sig",newline="")))
 for uid in m["usageIds"]:
  row=next((x for x in rows if x["usage_id"]==uid),None)
  if not row or any(row[f].strip() for f in fields):return fail(f"reviewer fields changed: {uid}")
 print("PASS: exact-candidate overlay lifecycle evidence verified on API 29 Mi A2 and API 35 ATD; two tests passed on each; reviewer dispositions remain blank.");return 0
if __name__=="__main__":sys.exit(main())
