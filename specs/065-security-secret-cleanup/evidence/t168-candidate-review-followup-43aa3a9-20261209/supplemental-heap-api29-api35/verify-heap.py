#!/usr/bin/env python3
from __future__ import annotations
import csv, hashlib, json, pathlib, re, subprocess, sys

P = pathlib.Path(__file__).resolve().parent
REPO = P.parents[4]
RAW = pathlib.Path(r"D:\temp\SEC065-heap-candidate-43aa3a9-20261209")
COMMIT = "43aa3a965b52057f4b89d10d092785c314a3c180"
TREE = "285b69ea6f8b88d1d412057e5ca4cb12207ce085"
SOURCE = "app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt"
FAILURES: list[str] = []

def fail(message: str) -> None:
    FAILURES.append(message)

def sha(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), *args], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.decode().strip()

manifest_path = P / "restricted-artifact-manifest.json"
results_path = P / "heap-results.csv"
if not manifest_path.is_file() or not results_path.is_file():
    raise SystemExit("FAIL: sanitized heap evidence files are missing; run build-heap-evidence.py")
m = json.loads(manifest_path.read_text(encoding="utf-8"))
if m.get("schema") != "ChimaliT168HeapSupplementV1" or m.get("candidate_commit") != COMMIT or m.get("candidate_tree") != TREE:
    fail("candidate schema/identity mismatch")
if git("rev-parse", f"{COMMIT}^{{tree}}") != TREE:
    fail("candidate tree does not resolve")
if git("show", f"{COMMIT}:{SOURCE}"):
    source_bytes = subprocess.run(["git", "-C", str(REPO), "show", f"{COMMIT}:{SOURCE}"], check=True, stdout=subprocess.PIPE).stdout
    if hashlib.sha256(source_bytes).hexdigest() != m.get("source", {}).get("sha256"):
        fail("committed heap test source digest mismatch")
if m.get("source", {}).get("path") != SOURCE:
    fail("source path mismatch")
analyzer_bytes = subprocess.run(["git", "-C", str(REPO), "show", f"{COMMIT}:tools/security/HeapMarkerInspector.java"], check=True, stdout=subprocess.PIPE).stdout
if hashlib.sha256(analyzer_bytes).hexdigest() != m.get("heap_inspector", {}).get("sha256"):
    fail("heap inspector is not bound to candidate source")

artifacts = m.get("restricted_artifacts", [])
if len(artifacts) < 100:
    fail("restricted artifact manifest unexpectedly small")
roles: dict[str, int] = {}
for entry in artifacts:
    p = pathlib.Path(entry["path"])
    roles[entry["role"]] = roles.get(entry["role"], 0) + 1
    if not p.is_file() or p.stat().st_size != entry["size_bytes"] or sha(p) != entry["sha256"]:
        fail("restricted artifact missing or changed: " + p.name)
if roles.get("restricted-hprof") != 40 or roles.get("restricted-analysis-output") != 40 or roles.get("restricted-marker-dictionary") != 10 or roles.get("capture-summary") != 10:
    fail("restricted artifact role counts mismatch")

expected_rows: dict[tuple[str,str], dict[str,str]] = {}
with results_path.open(encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        key=(row["run_id"],row["checkpoint"])
        if key in expected_rows: fail("duplicate results row")
        expected_rows[key]=row
if len(expected_rows) != 40:
    fail("expected 40 sanitized result rows")
if sha(results_path) != m.get("results_csv_sha256"):
    fail("results CSV digest mismatch")

expected_keys=set()
for entry in artifacts:
    if entry["role"] != "capture-summary": continue
    sp=pathlib.Path(entry["path"])
    summary=json.loads(sp.read_text(encoding="utf-8"))
    run=summary["runId"]
    if summary.get("instrumentationExitCode") != 0 or summary.get("cleanupErrors") or not re.search(r"OK \(1 test\)",summary.get("instrumentation","")):
        fail("instrumentation did not pass 1/1 or cleanup was incomplete: " + run)
    for stage in summary["stages"]:
        hprof=sp.parent/stage["file"]
        analysis=hprof.with_suffix(".heap-analysis.txt")
        checkpoint=hprof.stem.rsplit("_",1)[-1]
        key=(run,checkpoint); expected_keys.add(key)
        row=expected_rows.get(key)
        if row is None: fail("checkpoint missing from sanitized results: " + hprof.name); continue
        if not hprof.is_file() or sha(hprof).upper()!=stage["sha256"].upper(): fail("capture HPROF digest mismatch: " + hprof.name)
        parsed=[]
        for line in analysis.read_text(encoding="utf-8",errors="replace").splitlines():
            x=re.match(r"marker=\d+ kind=([a-zA-Z0-9_-]+) hits=(\d+) rooted=(\d+)$",line)
            if x: parsed.append((x.group(1),int(x.group(2)),int(x.group(3))))
        target=[x for x in parsed if x[0]!="positive-control"]
        positive=[x for x in parsed if x[0]=="positive-control"]
        if len(positive)!=1 or positive[0][2]<1: fail("positive control absent/unrooted: " + hprof.name)
        rooted=sum(x[2] for x in target)
        if checkpoint=="active" and rooted<1: fail("active target has no rooted match: " + hprof.name)
        if checkpoint in {"disposed","deleted","terminal"} and rooted!=0: fail("post-disposal target retains rooted match: " + hprof.name)
        actual={
            "candidate_commit":COMMIT,"candidate_tree":TREE,"run_id":run,
            "device":"Mi A2" if summary["serial"]=="2ac6876" else "Android Test ATD",
            "api_level":"29" if summary["serial"]=="2ac6876" else "35",
            "cohort":run.split("_")[1],"checkpoint":checkpoint,
            "hprof_file":hprof.name,"hprof_size_bytes":str(hprof.stat().st_size),"hprof_sha256":sha(hprof),
            "analysis_file":analysis.name,"analysis_sha256":sha(analysis),
            "target_marker_kinds":str(len(target)),"target_hits_total":str(sum(x[1] for x in target)),
            "target_rooted_total":str(rooted),"positive_control_hits":str(positive[0][1]),
            "positive_control_rooted":str(positive[0][2]),
        }
        if any(row.get(k)!=v for k,v in actual.items()): fail("sanitized result does not match analyzer output: " + hprof.name)
if expected_keys != set(expected_rows): fail("sanitized rows do not exactly match captures")
if sum(int(x["target_hits_total"])>0 and int(x["target_rooted_total"])==0 for x in expected_rows.values()) != 22:
    fail("unrooted target-match checkpoint tally changed")
if sum(x["checkpoint"] in {"disposed","deleted","terminal"} and int(x["target_hits_total"])>0 and int(x["target_rooted_total"])==0 for x in expected_rows.values()) != 18:
    fail("post-disposal unrooted-match tally changed")

for name, info in m.get("apk_artifacts",{}).items():
    p=pathlib.Path(info["restricted_path"])
    if not p.is_file() or sha(p)!=info["sha256"] or p.stat().st_size!=info["size_bytes"]:
        fail("preserved candidate APK digest mismatch: " + name)
for c in m.get("heap_inspector",{}).get("compiled_classes",[]):
    p=pathlib.Path(c["path"])
    if not p.is_file() or sha(p)!=c["sha256"]: fail("compiled heap inspector artifact changed")

acl=subprocess.run(["icacls",str(RAW),"/T","/C"],text=True,capture_output=True)
if acl.returncode: fail("restricted ACL listing command failed")
domain_user=subprocess.run(["whoami"],text=True,capture_output=True).stdout.strip()
acl_rules=[]
for line in acl.stdout.splitlines():
    if ":(" not in line: continue
    if re.search(re.escape("NT AUTHORITY\\SYSTEM")+r":",line,re.I): identity="NT AUTHORITY\\SYSTEM"
    elif re.search(re.escape(domain_user)+r":",line,re.I): identity=domain_user
    else: fail("restricted ACL contains an unexpected principal"); continue
    match=re.search(re.escape(identity)+r":((?:\([A-Z]+\))+)",line,re.I)
    if not match: fail("restricted ACL entry could not be parsed"); continue
    rights=match.group(1)
    if "(I)" in rights or not rights.endswith("(F)"):
        fail("restricted ACL has inherited or non-FullControl access")
    acl_rules.append((identity,rights))
if len(acl_rules)<200 or set(x[0] for x in acl_rules)!={"NT AUTHORITY\\SYSTEM",domain_user}:
    fail("restricted ACL rule coverage/principals mismatch")

# Confirm no exact synthetic marker bytes were copied into the Git packet, without printing marker content.
tracked_text=[x for x in P.rglob("*") if x.is_file() and x.name!="SHA256SUMS.txt"]
packet_text=[x.read_bytes() for x in tracked_text if x.suffix.lower() in {".md",".csv",".py",".ps1",".json",".txt"}]
for entry in artifacts:
    if entry["role"]!="restricted-marker-dictionary": continue
    for raw_line in pathlib.Path(entry["path"]).read_bytes().splitlines():
        token=raw_line.strip()
        if len(token)<8: continue
        if any(token in content for content in packet_text): fail("synthetic marker material appears in a packet text file")

if FAILURES:
    for item in FAILURES: print("FAIL:",item)
    raise SystemExit(f"FAIL: {len(FAILURES)} heap evidence verification error(s)")
print("PASS: exact candidate/tree, 40 HPROFs, 40 sanitized analysis summaries, 10 successful instrumentation runs, candidate APKs, analyzer, restricted ACL, and sanitized CSV verified.")
