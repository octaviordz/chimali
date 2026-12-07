import hashlib,json,pathlib,re,sys
HERE=pathlib.Path(__file__).resolve().parent; PACKET=HERE.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 m=json.loads((HERE/"evidence-manifest.json").read_text(encoding="utf-8-sig")); sm=json.loads((PACKET/"packet-summary.json").read_text(encoding="utf-8-sig")); cp=PACKET/"candidate-run"/"manifest.json"; cap=json.loads(cp.read_text(encoding="utf-8-sig")); inv=json.loads((PACKET/"t168-candidate-source-inventory.json").read_text(encoding="utf-8-sig"))
 if (m["candidateCommit"],m["candidateTree"],m["canonicalCaptureRunId"])!=(sm["candidate_commit"],sm["candidate_tree"],sm["capture_run_id"]):raise ValueError("candidate/capture differs from packet")
 if (cap["git"]["source_commit"],cap["git"]["source_tree"],cap["run_id"])!=(m["candidateCommit"],m["candidateTree"],m["canonicalCaptureRunId"]) or sha(cp)!=m["captureManifestSha256"]:raise ValueError("capture binding mismatch")
 ix={x["path"]:x["sha256"] for x in inv["files"]}
 for s in m["sourceBindings"]:
  if s["path"] not in ix or ix[s["path"]]!=s["sha256"]:raise ValueError("candidate inventory source mismatch: "+s["path"])
 raw=pathlib.Path(m["rawHeapDirectoryAcl"]["path"]); raw_present=raw.is_dir()
 if len(m["runs"])!=2:raise ValueError("expected API 29 and API 35 runs")
 for run in m["runs"]:
  if run["instrumentationExitCode"]!=0 or "OK (1 test)" not in (HERE/run["instrumentationLog"]).read_text(encoding="utf-8-sig"):raise ValueError("instrumentation result failed")
  if sha(HERE/run["instrumentationLog"])!=run["instrumentationLogSha256"]:raise ValueError("instrumentation log hash mismatch")
  cs=json.loads((HERE/run["captureSummary"]).read_text(encoding="utf-8-sig"))
  if cs["runId"]!=run["runId"] or cs["serial"]!=run["deviceSerial"] or cs["cleanupErrors"] or sha(HERE/run["captureSummary"])!=run["captureSummarySha256"]:raise ValueError("capture summary mismatch")
  if len(run["rawHprofFiles"])!=4 or set(run["checkpointAnalysis"])!={"baseline","active","deleted","terminal"}:raise ValueError("expected four complete checkpoints")
  for h in run["rawHprofFiles"]:
   stage=h["checkpoint"]; a=run["checkpointAnalysis"][stage]; p=HERE/h["analysisPath"]; t=p.read_text(encoding="utf-8-sig")
   if sha(p)!=h["analysisSha256"] or h["analysisPath"]!=a.get("analysisPath",h["analysisPath"]):raise ValueError("analysis hash/path mismatch")
   ms=re.findall(r"^marker=\d+ kind=([^ ]+) hits=(\d+) rooted=(\d+)$",t,re.M); expected=1 if stage=="active" else 0
   if len(ms)!=4 or [int(x[2]) for x in ms[:3]]!=[expected]*3 or int(ms[3][2])!=2:raise ValueError("analysis interpretation mismatch")
   if [int(x[1]) for x in ms[:3]]!=a["syntheticTargetMarkerHits"] or [int(x[2]) for x in ms[:3]]!=a["syntheticTargetMarkersRooted"] or int(ms[3][2])!=a["positiveControlRooted"]:raise ValueError("analysis counts differ from manifest")
   if raw_present:
    f=raw/h["file"]
    if not f.is_file() or f.stat().st_size!=h["bytes"] or sha(f)!=h["sha256"]:raise ValueError("restricted raw HPROF mismatch: "+h["file"])
 print("PASS: exact candidate/capture/source bindings; two 1/1 device runs; eight checkpoint analyses; "+("all eight restricted raw HPROFs verified" if raw_present else "raw HPROFs not mounted; digests retained"))
if __name__=="__main__":
 try:main()
 except Exception as e:print("ERROR:",e,file=sys.stderr);sys.exit(1)
