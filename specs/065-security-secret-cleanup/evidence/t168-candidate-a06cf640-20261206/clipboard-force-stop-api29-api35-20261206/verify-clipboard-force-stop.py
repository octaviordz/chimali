#!/usr/bin/env python3
from __future__ import annotations
import hashlib, json, pathlib, subprocess, sys
HERE=pathlib.Path(__file__).resolve().parent
ROOT=HERE.parents[4]
MANIFEST=HERE/"clipboard-force-stop-evidence-manifest.json"
def sha(data:bytes)->str:return hashlib.sha256(data).hexdigest()
def git(*args:str)->str:return subprocess.check_output(["git","-C",str(ROOT),*args],stderr=subprocess.DEVNULL).decode().strip()
def blob(commit:str,path:str)->bytes:return subprocess.check_output(["git","-C",str(ROOT),"show",f"{commit}:{path}"],stderr=subprocess.DEVNULL)
def read(name:str)->dict:return json.loads((HERE/name).read_text(encoding="utf-8-sig"))
def main()->None:
 m=read("clipboard-force-stop-evidence-manifest.json"); c=m["candidate"]; build=m["build"]; coll=m["collector"]
 if git("rev-parse",f"{c['commit']}^{{tree}}")!=c["tree"]: raise ValueError("candidate tree mismatch")
 if git("rev-parse",f"{coll['commit']}^{{tree}}")!=coll["tree"]: raise ValueError("collector commit/tree mismatch")
 for path,digest in build["candidateSourceBindings"].items():
  if sha(blob(c["commit"],path))!=digest: raise ValueError(f"candidate source hash mismatch: {path}")
 for path,digest in coll["sourceBindings"].items():
  if sha(blob(coll["commit"],path))!=digest: raise ValueError(f"collector source hash mismatch: {path}")
 for name,digest in m["artifacts"].items():
  if sha((HERE/name).read_bytes())!=digest: raise ValueError(f"artifact hash mismatch: {name}")
 for name,entry in (("targetApk",build["targetApk"]),("androidTestApk",build["androidTestApk"])):
  path=ROOT/entry["path"]
  if not path.is_file() or sha(path.read_bytes())!=entry["sha256"]: raise ValueError(f"{name} hash mismatch or APK unavailable")
 for name in ("clipboard-observation-api29-force-stop.json","clipboard-observation-api35-force-stop.json"):
  d=read(name); obs=d.get("observation") or {}; ready=d.get("targetReady") or {}; cleanup=d.get("testCleanup") or {}
  if d.get("case")!="process-death" or d.get("timingVerification")!="Verified" or d.get("scheduledDeadlineObserved") is not True: raise ValueError(f"deadline not verified: {name}")
  if d.get("targetForceStopped") is not True or d.get("attemptOutcomeObserved") is not False or d.get("terminalOutcomeStatus")!="NoTerminalOutcomeObserved": raise ValueError(f"force-stop/app outcome semantics mismatch: {name}")
  if obs.get("classification")!="marker-match" or obs.get("sensitiveFlag") is not True or int(obs.get("elapsedRealtimeMs",-1))<int(ready.get("scheduledElapsedMs",0)): raise ValueError(f"expected post-deadline sensitive marker observation missing: {name}")
  if cleanup.get("cleanupOutcome")!="clear-request-submitted" or cleanup.get("classification")!="absent" or d.get("syntheticMarkerCleanupStatus")!="verified-absent-after-clear-request": raise ValueError(f"ownership-checked observer cleanup not verified: {name}")
  if not str(d.get("status","")).startswith("Unverified (force-stop; no terminal cleanup outcome observed"): raise ValueError(f"false app-cleanup disposition: {name}")
 pre=read("clipboard-observation-api29-preflight-failure-excluded.json")
 if pre.get("failedAt")!="device-preflight" or pre.get("failureCode")!="ObserverPreflightFailed" or pre.get("targetReady") is not None: raise ValueError("excluded preflight attempt is not correctly bounded")
 receipt=read("device-post-run-cleanup.json")
 if receipt.get("targetAndTestPackagesAbsentOnBothDevices") is not True or any(not pkg.get("pmPathAbsent") or not pkg.get("pmListAbsent") for dev in receipt.get("devices",[]) for pkg in dev.get("packages",[])): raise ValueError("post-run audit package cleanup receipt invalid")
 sums={}
 for line in (HERE/"SHA256SUMS.txt").read_text(encoding="ascii").splitlines(): d,n=line.split("  ",1); sums[n]=d
 expected={"README.md","verify-clipboard-force-stop.py","clipboard-force-stop-evidence-manifest.json",*m["artifacts"].keys()}
 if set(sums)!=expected: raise ValueError("SHA256SUMS artifact set mismatch")
 for name,digest in sums.items():
  if sha((HERE/name).read_bytes())!=digest: raise ValueError(f"SHA256SUMS mismatch: {name}")
 raw=pathlib.Path(m["rawOutput"]["directory"])
 if not raw.is_dir(): raise ValueError("restricted raw output directory unavailable")
 if sys.platform=="win32":
  ps=f"(Get-Acl -LiteralPath '{raw}').AreAccessRulesProtected"
  got=subprocess.check_output(["pwsh","-NoProfile","-Command",ps],text=True).strip().lower()
  if got!="true": raise ValueError("raw output directory ACL inheritance is enabled")
 print("PASS: exact candidate and collector bindings, two verified post-deadline force-stop observations, truthful Unverified app outcomes, ownership-checked observer cleanup, excluded preflight failure, APK/source/artifact hashes, post-run package absence, and raw ACL")
if __name__=="__main__":
 try: main()
 except (OSError,ValueError,KeyError,subprocess.CalledProcessError,json.JSONDecodeError) as e: print(f"ERROR: {e}",file=sys.stderr); raise SystemExit(1)
