#!/usr/bin/env python3
"""Verify exact-candidate BouncyCastle diagnosticRelease evidence."""
import csv,hashlib,json,pathlib,sys
P=pathlib.Path(__file__).resolve().parent; PACKET=P.parents[1]
def fail(s):print(s);return 1
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 m=json.loads((P/"evidence-manifest.json").read_text(encoding="utf-8")); s=json.loads((PACKET/"packet-summary.json").read_text(encoding="utf-8")); inv=json.loads((PACKET/"t168-candidate-source-inventory.json").read_text(encoding="utf-8-sig")); identity=(s["candidate_commit"],s["candidate_tree"],s["capture_run_id"]); actual=(m.get("candidateCommit"),m.get("candidateTree"),m.get("canonicalCaptureRunId"))
 if identity!=actual:return fail("candidate/tree/capture mismatch")
 if m.get("usageIds")!=["U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001"]:return fail("usage row mismatch")
 sources={x["path"]:x["sha256"] for x in inv["files"]}
 for k in ("productionSource","testSource"):
  x=m[k]
  if sources.get(x["path"])!=x["sha256"] or x["sha256"]!=x["candidateInventorySha256"]:return fail(f"candidate source binding mismatch: {x['path']}")
 for path,dig in ((m["buildConfiguration"]["gradlePath"],m["buildConfiguration"]["gradleSha256"]),(m["buildConfiguration"]["diagnosticProbeRulesPath"],m["buildConfiguration"]["diagnosticProbeRulesSha256"])):
  if sources.get(path)!=dig:return fail(f"build source binding mismatch: {path}")
 runner=P/m["runner"]["packetCopy"]
 if not runner.is_file() or sha(runner)!=m["runner"]["sha256"]:return fail("runner script hash mismatch")
 if '(?m)^package:' not in runner.read_text(encoding="utf-8"):return fail("runner does not use exact package matching")
 b=m["buildConfiguration"]; buildfile=(P/b["buildLogPath"]).resolve()
 if not buildfile.is_relative_to(P.resolve()) or not buildfile.is_file() or sha(buildfile)!=b["buildLogSha256"]:return fail("build log hash/path mismatch")
 build=buildfile.read_text(encoding="utf-8",errors="replace")
 if "minifyDiagnosticReleaseWithR8" not in build or "BUILD SUCCESSFUL" not in build:return fail("diagnosticRelease R8 build not evidenced")
 if len(m.get("runs",[]))!=2:return fail("expected two device runs")
 seen=set()
 for r in m["runs"]:
  d=r["device"]; api=d["apiLevel"]; seen.add(api)
  if api!=d["expectedApiLevel"] or api not in (29,35):return fail("API level mismatch")
  if api==29 and (d["model"]!="Mi A2" or d["device"]!="jasmine_sprout"):return fail("API 29 device mismatch")
  if api==35 and "ATD" not in d["model"]:return fail("API 35 device mismatch")
  t=r["tests"]; log=(P/r["transcriptPath"]).resolve()
  if not log.is_relative_to(P.resolve()) or not log.is_file() or sha(log)!=r["transcriptSha256"]:return fail("transcript hash/path mismatch")
  content=log.read_text(encoding="utf-8",errors="replace")
  if "OK (3 tests)" not in content or "CredentialCryptoProviderTest:..." not in content:return fail("three passing test cases not evidenced")
  if t["tests"]!=3 or t["passed"]!=3 or t["failures"] or t["errors"] or t["skipped"]:return fail("test counts mismatch")
  if any(r["postCleanupPackagesAbsent"].values()):return fail("diagnostic package cleanup incomplete")
 if seen!={29,35}:return fail("expected API 29 and API 35")
 rows=list(csv.DictReader((PACKET/"t168-independent-review-response-template.csv").open(encoding="utf-8-sig",newline=""))); row=next((r for r in rows if r["usage_id"]==m["usageIds"][0]),None); fields=("reviewer_assertion_adequacy","reviewer_runtime_applicability_and_evidence","reviewer_heap_applicability_and_evidence","reviewer_disposition","reviewer_rationale")
 if not row or row["matching_suite_count"]!="0" or any(row[f].strip() for f in fields):return fail("canonical count/reviewer fields changed")
 print("PASS: diagnosticRelease BouncyCastle evidence bound to candidate 237200aa; 3 tests passed on API 29 and 35; scope and reviewer fields preserved.");return 0
if __name__=="__main__":sys.exit(main())
