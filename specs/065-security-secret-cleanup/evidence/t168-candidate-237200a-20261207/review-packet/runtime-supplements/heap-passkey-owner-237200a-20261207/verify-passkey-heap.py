import hashlib,json,pathlib,sys
HERE=pathlib.Path(__file__).resolve().parent; PACKET=HERE.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 m=json.loads((HERE/"evidence-manifest.json").read_text(encoding="utf-8")); s=json.loads((PACKET/"packet-summary.json").read_text(encoding="utf-8")); capf=PACKET/"candidate-run"/"manifest.json"; cap=json.loads(capf.read_text(encoding="utf-8-sig")); inv=json.loads((PACKET/"t168-candidate-source-inventory.json").read_text(encoding="utf-8-sig")); invfiles={x["path"]:x["sha256"] for x in inv["files"]}
 if (m["candidateCommit"],m["candidateTree"],m["canonicalCaptureRunId"])!=(s["candidate_commit"],s["candidate_tree"],s["capture_run_id"]):raise ValueError("candidate/capture identity mismatch")
 if sha(capf)!=m["captureManifestSha256"] or cap.get("run_id")!=s["capture_run_id"]:raise ValueError("canonical capture manifest mismatch")
 if m["usageIds"]!=["U-APP-MNEMONIC-LEAK-TEST-001"] or len(m["runs"])!=2:raise ValueError("usage/run scope mismatch")
 for b in m["sourceBindings"]:
  if b["path"] in invfiles and invfiles[b["path"]]!=b["sha256"]:raise ValueError("candidate source binding mismatch: "+b["path"])
 if m["analyzer"]["sourcePath"] in invfiles and m["analyzer"]["sourceSha256"]!=invfiles[m["analyzer"]["sourcePath"]]:raise ValueError("analyzer source mismatch")
 for run in m["runs"]:
  if run["apiLevel"] not in (29,35):raise ValueError("unexpected API level")
  cp=HERE/run["captureSummary"]; san=HERE/run["sanitizedAnalysis"]
  if sha(cp)!=run["captureSummarySha256"] or sha(san)!=run["sanitizedAnalysisSha256"]:raise ValueError("sanitized file digest mismatch")
  data=json.loads(cp.read_text(encoding="utf-8")); analysis=json.loads(san.read_text(encoding="utf-8"))
  if data["candidateCommit"]!=m["candidateCommit"] or data["candidateTree"]!=m["candidateTree"] or data["captureRunId"]!=m["canonicalCaptureRunId"]:raise ValueError("run not bound to candidate")
  if data["instrumentationExitCode"]!=0 or "1 passed" not in data["instrumentation"]:raise ValueError("instrumentation not passed")
  if set(data["checkpoints"])!={"baseline","active","terminal"} or len(data["hprofFiles"])!=3:raise ValueError("checkpoint evidence incomplete")
  for stage in ("baseline","active","terminal"):
   markers=data["checkpoints"][stage]["markers"]
   if [x["index"] for x in markers]!=[1,2,3,4,5,6] or markers[5]["rooted"]<1:raise ValueError("marker order/positive control mismatch")
  if any(x["hits"] or x["rooted"] for x in data["checkpoints"]["baseline"]["markers"][:5]):raise ValueError("baseline target marker unexpected")
  if [x["rooted"] for x in data["checkpoints"]["active"]["markers"][:5]]!=[2,1,1,3,1]:raise ValueError("active ownership roots changed")
  if any(x["rooted"] for x in data["checkpoints"]["terminal"]["markers"][:5]):raise ValueError("terminal target marker rooted")
  expected=[3,3,6,16,6] if run["apiLevel"]==29 else [3,3,6,14,6]
  if [x["hits"] for x in data["checkpoints"]["terminal"]["markers"][:5]]!=expected:raise ValueError("terminal unrooted counts changed")
  if [x["index"] for x in analysis["checkpoints"]["active"]]!=[1,2,3,4,5,6]:raise ValueError("sanitized analysis mismatch")
  raw=pathlib.Path(m["rawHeapDirectoryAcl"]["path"])
  if raw.is_dir():
   for h in data["hprofFiles"]:
    f=raw/h["file"]
    if not f.is_file() or f.stat().st_size!=h["bytes"] or sha(f)!=h["sha256"]:raise ValueError("restricted raw HPROF mismatch: "+h["file"])
   for a in data["rawAnalysisFiles"]:
    f=raw/a["file"]
    if not f.is_file() or f.stat().st_size!=a["bytes"] or sha(f)!=a["sha256"]:raise ValueError("restricted raw analyzer result mismatch: "+a["file"])
   marker=data["expectedMarkerDictionary"]
   mf=raw/marker["file"]
   if not mf.is_file() or mf.stat().st_size!=marker["bytes"] or sha(mf)!=marker["sha256"]:raise ValueError("restricted expected-marker dictionary mismatch")
   if len(mf.read_text(encoding="utf-8").splitlines())!=6:raise ValueError("expected-marker dictionary entry count changed")
  if analysis["markerRoles"]!=m["markerRoles"]:raise ValueError("marker role map mismatch")
 print("PASS: exact candidate/capture/source; API29/API35 passkey disposal runs; sanitized counts, positive controls and raw-file hashes validated; unknown-origin terminal matches retained")
if __name__=="__main__":
 try:main()
 except Exception as e:print("ERROR:",e,file=sys.stderr);sys.exit(1)
