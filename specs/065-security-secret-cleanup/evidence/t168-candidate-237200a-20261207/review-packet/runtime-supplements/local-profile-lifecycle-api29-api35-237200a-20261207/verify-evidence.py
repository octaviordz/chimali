import hashlib, json, pathlib, sys, xml.etree.ElementTree as ET
HERE=pathlib.Path(__file__).resolve().parent
PACKET=HERE.parents[1]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 m=json.loads((HERE/"evidence-manifest.json").read_text(encoding="utf-8-sig"))
 cap_path=PACKET/"candidate-run"/"manifest.json"; cap=json.loads(cap_path.read_text(encoding="utf-8-sig"))
 inv=json.loads((PACKET/"t168-candidate-source-inventory.json").read_text(encoding="utf-8-sig")); summary=json.loads((PACKET/"packet-summary.json").read_text(encoding="utf-8-sig"))
 if m["candidate"]["commit"]!=summary["candidate_commit"] or m["candidate"]["tree"]!=summary["candidate_tree"]: raise ValueError("supplement candidate differs from packet")
 if cap["run_id"]!=m["canonicalCaptureRunId"] or cap["git"]["source_commit"]!=m["candidate"]["commit"] or cap["git"]["source_tree"]!=m["candidate"]["tree"]: raise ValueError("capture identity mismatch")
 if sha(cap_path)!=m["captureManifestSha256"]: raise ValueError("capture manifest digest mismatch")
 indexed={x["path"]:x["sha256"] for x in inv["files"]}
 for source in m["sourceBindings"]:
  if indexed.get(source["path"])!=source["sha256"]: raise ValueError("source hash differs from candidate inventory: "+source["path"])
 expected=set(m["testCases"])
 if len(expected)!=7 or len(m["deviceRuns"])!=2: raise ValueError("unexpected suite/device cohort size")
 for run in m["deviceRuns"]:
  report=HERE/run["report"]; root=ET.parse(report).getroot()
  if root.tag!="testsuites": raise ValueError("unexpected JUnit root")
  suites=root.findall("testsuite")
  if len(suites)!=1: raise ValueError("expected one suite per report")
  suite=suites[0]; totals=(suite.attrib.get("name"),suite.attrib.get("tests"),suite.attrib.get("failures"),suite.attrib.get("errors"),suite.attrib.get("skipped"))
  if totals!=(m["suite"],"7","0","0","0"): raise ValueError("unexpected JUnit totals/name: "+run["report"])
  cases={c.attrib.get("name") for c in suite.findall("testcase")}
  if cases!=expected or len(suite.findall("testcase"))!=7: raise ValueError("test case set mismatch: "+run["report"])
  device=suite.find("properties/property[@name='device']")
  if device is None or device.attrib.get("value")!=run["serial"]: raise ValueError("device serial mismatch: "+run["report"])
  if sha(report)!=run["reportSha256"]: raise ValueError("report hash mismatch: "+run["report"])
  if any(run[k]!=v for k,v in (("tests",7),("failures",0),("errors",0),("skipped",0),("gradleTaskExitCode",0))): raise ValueError("failed device run recorded")
 if m["cleanup"]["fido2TargetAndTestPackagesAbsentAfterRun"] is not True: raise ValueError("test package cleanup not verified")
 print("PASS: exact candidate/capture/tree and source inventory bindings; API 29/API 35 JUnit reports (14/14); report/device/test hashes and cleanup record")
if __name__=="__main__":
 try: main()
 except Exception as e: print("ERROR:",e,file=sys.stderr); sys.exit(1)
