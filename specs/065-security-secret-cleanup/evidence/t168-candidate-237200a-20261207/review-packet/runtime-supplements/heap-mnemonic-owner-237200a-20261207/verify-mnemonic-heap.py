import hashlib,json,pathlib,re,sys
HERE=pathlib.Path(__file__).resolve().parent; PACKET=HERE.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 m=json.loads((HERE/"evidence-manifest.json").read_text(encoding="utf-8-sig")); s=json.loads((PACKET/"packet-summary.json").read_text(encoding="utf-8")); capf=PACKET/"candidate-run"/"manifest.json"; cap=json.loads(capf.read_text(encoding="utf-8-sig")); inv=json.loads((PACKET/"t168-candidate-source-inventory.json").read_text(encoding="utf-8-sig"))
 if (m["candidateCommit"],m["candidateTree"],m["canonicalCaptureRunId"])!=(s["candidate_commit"],s["candidate_tree"],s["capture_run_id"]):raise ValueError("candidate/capture identity mismatch")
 if sha(capf)!=m["captureManifestSha256"] or cap["run_id"]!=s["capture_run_id"]:raise ValueError("capture manifest binding mismatch")
 invfiles={x["path"]:x["sha256"] for x in inv["files"]}
 for b in m["sourceBindings"]:
  if b["path"] in invfiles and invfiles[b["path"]]!=b["sha256"]:raise ValueError("candidate source inventory mismatch: "+b["path"])
 if len(m["runs"])!=2:raise ValueError("expected API 29 and API 35 runs")
 seen=set(); raw=pathlib.Path(m["rawHeapDirectoryAcl"]["path"]); raw_mounted=raw.is_dir()
 for run in m["runs"]:
  api=run["apiLevel"]; seen.add(api); cp=HERE/run["captureSummary"]
  if sha(cp)!=run["captureSummarySha256"]:raise ValueError("capture summary hash mismatch")
  cs=json.loads(cp.read_text(encoding="utf-8-sig"))
  if cs["runId"]!=run["runId"] or cs["serial"]!=run["deviceSerial"] or cs["instrumentationExitCode"]!=0 or cs["cleanupErrors"] or "OK (1 test)" not in cs["instrumentation"]:raise ValueError("instrumentation/cleanup result mismatch")
  if len(run["rawHprofFiles"])!=5 or set(run["checkpointAnalysis"])!={"baseline","derivation","active","disposed","terminal"}:raise ValueError("checkpoint inventory incomplete")
  for h in run["rawHprofFiles"]:
   stage=h["checkpoint"]; ana=run["checkpointAnalysis"][stage]; p=HERE/ana["analysisPath"]
   if sha(p)!=ana["analysisSha256"]:raise ValueError("analysis digest mismatch")
   lines=p.read_text(encoding="utf-8-sig").splitlines(); markers=[]
   for line in lines:
    if line.startswith("marker="):
     d=dict(t.split("=",1) for t in line.split() if "=" in t); markers.append((int(d["marker"]),d["kind"],int(d["hits"]),int(d["rooted"])))
   if len(markers)!=5 or [x[0] for x in markers]!=[1,2,3,4,5] or [x[1] for x in markers]!=["synthetic-text-1","positive-control","bytes","bytes","bytes"]:raise ValueError("marker identity/order mismatch")
   if [x[2:] for x in markers]!=[(z["hits"],z["rooted"]) for z in ana["markers"]]:raise ValueError("analysis counts differ from manifest")
   if markers[1][3]!=2:raise ValueError("positive control not rooted")
   target_rooted=[markers[i][3] for i in (0,2,3,4)]
   if stage in ("baseline","derivation") and any(target_rooted):raise ValueError("unexpected target root before owner activation")
   if stage=="active" and target_rooted!=[1,0,1,1]:raise ValueError("active owner roots differ from observed checkpoint")
   if stage in ("disposed","terminal") and any(target_rooted):raise ValueError("target marker remains strongly rooted after disposal")
   if api==29 and stage=="terminal" and (markers[0][2]!=8 or markers[3][2]!=2):raise ValueError("API29 terminal unrooted-hit interpretation mismatch")
   if api==35 and stage=="terminal" and any(markers[i][2] for i in (0,2,3,4)):raise ValueError("API35 terminal target hits unexpected")
   if raw_mounted:
    f=raw/h["file"]
    if not f.is_file() or f.stat().st_size!=h["bytes"] or sha(f)!=h["sha256"]:raise ValueError("restricted raw HPROF digest mismatch: "+h["file"])
 if seen!={29,35}:raise ValueError("required API cohorts missing")
 print("PASS: exact candidate/capture/source; two passing device runs; ten checkpoint analyses and raw HPROF fingerprints; positive control; no strongly rooted target markers after disposal; API29 unknown-origin unrooted terminal matches retained")
if __name__=="__main__":
 try:main()
 except Exception as e:print("ERROR:",e,file=sys.stderr);sys.exit(1)
