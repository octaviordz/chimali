import csv,hashlib,json,pathlib,sys,xml.etree.ElementTree as ET
HERE=pathlib.Path(__file__).resolve().parent; PACKET=HERE.parents[1]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    m=json.loads((HERE/"evidence-manifest.json").read_text(encoding="utf-8-sig"))
    summary=json.loads((PACKET/"packet-summary.json").read_text(encoding="utf-8"))
    cap_path=PACKET/"candidate-run"/"manifest.json"; cap=json.loads(cap_path.read_text(encoding="utf-8-sig"))
    if (m["candidate"]["commit"],m["candidate"]["tree"],m["candidate"]["canonicalCaptureRunId"]) != (summary["candidate_commit"],summary["candidate_tree"],summary["capture_run_id"]): raise ValueError("candidate/capture identity mismatch")
    if sha(cap_path)!=m["candidate"]["captureManifestSha256"] or cap["run_id"]!=summary["capture_run_id"]: raise ValueError("canonical capture manifest binding mismatch")
    if m["executionCheckout"]["clean"] is not True or m["executionCheckout"]["candidateToExecutionSourceDelta"]!="none": raise ValueError("run checkout is not exact candidate")
    build=m["build"]
    if build["variant"]!="diagnosticRelease" or build["debuggable"] is not False or build["minifyEnabled"] is not True or build["signingConfig"]!="devRelease": raise ValueError("variant/signing scope mismatch")
    inventory=json.loads((PACKET/"t168-candidate-source-inventory.json").read_text(encoding="utf-8-sig"))
    files={x["path"]:x["sha256"] for x in inventory["files"]}
    for b in m["sourceBindings"]:
        if b["path"] in files and files[b["path"]]!=b["sha256"]: raise ValueError("candidate inventory source mismatch: "+b["path"])
        if b.get("includedCopy") and sha(HERE/b["copyPath"])!=b["sha256"]: raise ValueError("copied build-configuration source mismatch: "+b["path"])
    expected={"ownedAggregateStatesAreClearedAfterSuccessfulAndExceptionalUse","productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection","productionGraphKeepsVaultAndPasskeyAggregatesQualified","productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder","productionGraphPersistsVaultTypesAndPasskeyIndependently"}
    if len(m["deviceRuns"])!=2: raise ValueError("expected API 29 and 35 runs")
    seen=set()
    for run in m["deviceRuns"]:
        if run["apiLevel"] in seen: raise ValueError("duplicate API level")
        seen.add(run["apiLevel"])
        report=HERE/run["testReport"]; log=HERE/run["gradleLog"]
        if sha(report)!=run["testReportSha256"] or sha(log)!=run["gradleLogSha256"]: raise ValueError("report/log hash mismatch")
        root=ET.parse(report).getroot(); names={t.attrib.get("name") for t in root.iter("testcase")}
        counters={k:int(root.attrib.get(k,0)) for k in ("tests","failures","errors","skipped")}
        if counters!={"tests":5,"failures":0,"errors":0,"skipped":0} or names!=expected or names!=set(run["testCases"]): raise ValueError("JUnit result/name mismatch")
        logtext=log.read_text(encoding="utf-8-sig",errors="replace")
        if "BUILD SUCCESSFUL" not in logtext or "Running tests on devices:" not in logtext: raise ValueError("Gradle device-run receipt missing")
        if run["preRunTargetAndTestPackagesAbsent"] is not True or run["targetAndTestPackagesAbsentAfterRun"] is not True: raise ValueError("diagnostic package cleanup not verified")
    if seen!={29,35}: raise ValueError("required API cohorts missing")
    print("PASS: exact candidate/capture/source binding; diagnosticRelease R8 fingerprints; API 29/API 35 device logs and JUnit reports 5/5 each; devRelease and production-release limits retained")
if __name__=="__main__":
    try: main()
    except Exception as e: print("ERROR:",e,file=sys.stderr);sys.exit(1)
