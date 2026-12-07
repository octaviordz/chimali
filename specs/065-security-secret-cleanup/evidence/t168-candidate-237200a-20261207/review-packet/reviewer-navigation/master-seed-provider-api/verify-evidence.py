#!/usr/bin/env python3
import csv,hashlib,json,pathlib,re,subprocess,sys,xml.etree.ElementTree as ET
P=pathlib.Path(__file__).resolve().parent
ROOT=P.parents[1]
def fail(message):
    print("ERROR: "+message,file=sys.stderr)
    raise SystemExit(1)
def sha(data):
    return hashlib.sha256(data).hexdigest()
m=json.loads((P/"evidence-manifest.json").read_text(encoding="utf-8"))
s=json.loads((ROOT/"packet-summary.json").read_text(encoding="utf-8"))
for a,b in (("candidateCommit","candidate_commit"),("candidateTree","candidate_tree"),("captureRunId","capture_run_id")):
    if m[a]!=s[b]: fail("candidate/run identity mismatch")
try:
    actual=subprocess.run(["git","rev-parse",m["candidateCommit"]+"^{tree}"],check=True,capture_output=True,text=True).stdout.strip()
except Exception as exc:
    fail("candidate commit unavailable: "+str(exc))
if actual!=m["candidateTree"]: fail("candidate tree mismatch")
for name in ("interfaceSource","concreteImplementation","interfaceTypedTestSource"):
    item=m[name]
    try:
        raw=subprocess.run(["git","show",m["candidateCommit"]+":"+item["path"]],check=True,capture_output=True).stdout
    except Exception as exc:
        fail("candidate source unavailable: "+item["path"]+" "+str(exc))
    if sha(raw)!=item["sha256"]: fail("source hash mismatch: "+item["path"])
test=subprocess.run(["git","show",m["candidateCommit"]+":"+m["interfaceTypedTestSource"]["path"]],check=True,capture_output=True).stdout.decode("utf-8")
if not re.search(r"private\s+val\s+provider:\s*MasterSeedProvider\s*=\s*WalletMasterSeedProvider\s*\(",test): fail("test does not bind production provider through interface")
j=m["junitReport"]
report=ROOT/j["path"]
if not report.is_file() or sha(report.read_bytes())!=j["sha256"]: fail("candidate report missing/hash mismatch")
x=ET.parse(report).getroot()
if x.attrib.get("name")!=j["suite"]: fail("JUnit suite mismatch")
for attr,key in (("tests","tests"),("failures","failures"),("errors","errors"),("skipped","skipped")):
    if int(x.attrib.get(attr,-1))!=j[key]: fail("JUnit counter mismatch: "+attr)
names={e.attrib.get("name","").removesuffix("()") for e in x.findall(".//testcase")}
api=subprocess.run(["git","show",m["candidateCommit"]+":"+m["interfaceSource"]["path"]],check=True,capture_output=True).stdout.decode("utf-8")
for method,cases in m["apiMethodEvidence"].items():
    if not re.search(r"\b"+re.escape(method)+r"\s*\(",api): fail("interface member absent: "+method)
    if not set(cases).issubset(names): fail("mapped testcase absent for "+method)
with (ROOT/"t168-independent-review-response-template.csv").open(encoding="utf-8-sig",newline="") as stream:
    rows=list(csv.DictReader(stream))
row=next((r for r in rows if r["usage_id"]==m["usageId"]),None)
if row is None: fail("target usage row absent")
if row["matching_suite_count"]!="0": fail("canonical suite count changed")
for key in ("reviewer_assertion_adequacy","reviewer_runtime_applicability_and_evidence","reviewer_heap_applicability_and_evidence","reviewer_disposition","reviewer_rationale"):
    if row[key].strip(): fail("reviewer-owned field was populated: "+key)
print("PASS candidate={0} row={1} api_methods={2} junit_cases={3} reviewer_fields=blank".format(m["candidateCommit"][:8],m["usageId"],len(m["apiMethodEvidence"]),j["tests"]))
