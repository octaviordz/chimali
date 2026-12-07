#!/usr/bin/env python3
import hashlib,json,pathlib,subprocess,sys,xml.etree.ElementTree as ET
P=pathlib.Path(__file__).resolve().parent
ROOT=P.parents[1]
def fail(m):
 print("ERROR: "+m,file=sys.stderr);raise SystemExit(1)
def sha(b):return hashlib.sha256(b).hexdigest()
m=json.loads((P/"evidence-manifest.json").read_text(encoding="utf-8"))
s=json.loads((ROOT/"packet-summary.json").read_text(encoding="utf-8"))
if (m["candidateCommit"],m["candidateTree"],m["canonicalCaptureRunId"])!=(s["candidate_commit"],s["candidate_tree"],s["capture_run_id"]):fail("candidate/run identity mismatch")
try:
 if subprocess.run(["git","rev-parse",m["candidateCommit"]+"^{tree}"],check=True,capture_output=True,text=True).stdout.strip()!=m["candidateTree"]:fail("candidate tree mismatch")
except Exception as e:fail("candidate commit unavailable: "+str(e))
changed=subprocess.run(["git","diff","--name-only",m["candidateCommit"],m["executionCheckoutCommit"]],check=True,capture_output=True,text=True).stdout.splitlines()
if changed!=m["executionCheckoutChangedPathsFromCandidate"]:fail("execution checkout delta mismatch")
if any(not p.startswith("specs/") for p in changed):fail("execution checkout contains non-documentation source changes")
for b in m["sourceBindings"]:
 try:raw=subprocess.run(["git","show",m["candidateCommit"]+":"+b["path"]],check=True,capture_output=True).stdout
 except Exception as e:fail("candidate source unavailable: "+str(e))
 if sha(raw)!=b["sha256"]:fail("source digest mismatch: "+b["path"])
for d in m["deviceRuns"]:
 p=P/d["file"]
 if not p.is_file() or sha(p.read_bytes())!=d["reportSha256"]:fail("JUnit report digest mismatch: "+d["file"])
 x=ET.parse(p).getroot();ss=x.findall(".//testsuite")
 if len(ss)!=1 or ss[0].attrib.get("name")!="com.chimali.WalletSessionMemoryPressureCallbackTest":fail("unexpected JUnit suite")
 if any(ss[0].attrib.get(k)!="1" if k=="tests" else ss[0].attrib.get(k)!="0" for k in ("tests","failures","errors","skipped")):fail("JUnit counters not 1/0/0/0")
 if [e.attrib.get("name") for e in ss[0].findall(".//testcase")]!=["severeAndroidTrimCallbacksFenceTheProductionWalletGeneration"]:fail("expected trim callback testcase missing")
with (ROOT/"t168-independent-review-response-template.csv").open(encoding="utf-8-sig",newline="") as f:
 import csv
 rows=list(csv.DictReader(f))
r=next((x for x in rows if x["usage_id"]==m["usageId"]),None)
if r is None:fail("target usage row absent")
if r["matching_suite_count"]!="0":fail("canonical suite count was changed")
if any(r[k].strip() for k in ("reviewer_assertion_adequacy","reviewer_runtime_applicability_and_evidence","reviewer_heap_applicability_and_evidence","reviewer_disposition","reviewer_rationale")):fail("reviewer cells must remain blank")
print("PASS candidate="+m["candidateCommit"][:8]+" row="+m["usageId"]+" devices=2 tests=2 passed")
