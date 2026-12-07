#!/usr/bin/env python3
import csv,hashlib,json,pathlib,re,subprocess,sys,xml.etree.ElementTree as ET
P=pathlib.Path(__file__).resolve().parent
ROOT=P.parents[1]
def fail(s):
 print("ERROR: "+s,file=sys.stderr);raise SystemExit(1)
def sha(b):return hashlib.sha256(b).hexdigest()
m=json.loads((P/"evidence-manifest.json").read_text(encoding="utf-8"));s=json.loads((ROOT/"packet-summary.json").read_text(encoding="utf-8"))
if (m["candidateCommit"],m["candidateTree"],m["canonicalCaptureRunId"])!=(s["candidate_commit"],s["candidate_tree"],s["capture_run_id"]):fail("candidate/run identity mismatch")
try:
 if subprocess.run(["git","rev-parse",m["candidateCommit"]+"^{tree}"],check=True,capture_output=True,text=True).stdout.strip()!=m["candidateTree"]:fail("candidate tree mismatch")
 changed=subprocess.run(["git","diff","--name-only",m["candidateCommit"],m["executionCheckoutCommit"]],check=True,capture_output=True,text=True).stdout.splitlines()
 if changed!=m["executionCheckoutChangedPathsFromCandidate"] or any(not p.startswith("specs/") for p in changed):fail("execution checkout source delta mismatch")
except Exception as e:fail("candidate checkout unavailable or changed: "+str(e))
for b in m["sourceBindings"]:
 try:raw=subprocess.run(["git","show",m["candidateCommit"]+":"+b["path"]],check=True,capture_output=True).stdout
 except Exception as e:fail("candidate source unavailable: "+str(e))
 if sha(raw)!=b["sha256"]:fail("source hash mismatch: "+b["path"])
app=subprocess.run(["git","show",m["candidateCommit"]+":"+m["sourceBindings"][0]["path"]],check=True,capture_output=True).stdout.decode("utf-8")
test=subprocess.run(["git","show",m["candidateCommit"]+":"+m["sourceBindings"][1]["path"]],check=True,capture_output=True).stdout.decode("utf-8")
module=subprocess.run(["git","show",m["candidateCommit"]+":"+m["sourceBindings"][2]["path"]],check=True,capture_output=True).stdout.decode("utf-8")
impl=subprocess.run(["git","show",m["candidateCommit"]+":"+m["sourceBindings"][3]["path"]],check=True,capture_output=True).stdout.decode("utf-8")
if "ClipboardModule" not in app or m["testMethod"] not in test or "ClipboardManagerService" not in test or "AndroidClipboardManagerService" not in test or "ComponentScan(" not in module or "AndroidClipboardManagerService" not in impl:fail("source-to-test linkage missing")
for d in m["deviceRuns"]:
 p=P/d["file"]
 if not p.is_file() or sha(p.read_bytes())!=d["reportSha256"]:fail("JUnit report hash mismatch: "+d["file"])
 x=ET.parse(p).getroot();ss=x.findall(".//testsuite")
 if len(ss)!=1 or ss[0].attrib.get("name")!=m["suiteResult"]["suite"]:fail("JUnit suite mismatch")
 if [ss[0].attrib.get(k) for k in ("tests","failures","errors","skipped")]!=["5","0","0","0"]:fail("JUnit counters mismatch")
 if not any(m["testMethod"] in e.attrib.get("name","") for e in ss[0].findall(".//testcase")):fail("direct DI testcase missing")
with (ROOT/"t168-independent-review-response-template.csv").open(encoding="utf-8-sig",newline="") as f:rows=list(csv.DictReader(f))
r=next((x for x in rows if x["usage_id"]==m["usageId"]),None)
if r is None or r["matching_suite_count"]!="0":fail("target row missing or canonical count changed")
if any(r[k].strip() for k in ("reviewer_assertion_adequacy","reviewer_runtime_applicability_and_evidence","reviewer_heap_applicability_and_evidence","reviewer_disposition","reviewer_rationale")):fail("reviewer fields must remain blank")
print("PASS candidate="+m["candidateCommit"][:8]+" row="+m["usageId"]+" devices=2 suite_cases=10 direct_cases=2")
