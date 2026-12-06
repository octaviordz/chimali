#!/usr/bin/env python3
"""Fail-closed integrity and identity check for the 01b1d8a review packet."""
import csv
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

PACKET = pathlib.Path(__file__).resolve().parent
COMMIT = "01b1d8ac76f4be3e93498b2fcd1b8f995861d1ca"
TREE = "5e9342d1a4030efc643a985853cf1d85e5bce902"
RUN = "ed64c21a-7130-4c12-af91-1b949e1b8076"
TARGET = "f1fd56baf8641cea99edc7fafa8725fdda21044c"
TESTED_TARGET = "7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6"
TESTED_TREE = "8830363360905650fdf8206b1e5f30a6b8a4d62c"
TARGET_RUN = "5826020c-430c-4dc2-82cd-3bee8014a5ae"

def sha(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""): h.update(block)
    return h.hexdigest()

def validate_heap_evidence() -> list[str]:
    errors: list[str] = []
    evidence = PACKET / "heap-api29-api35-20261206"
    manifest_path = evidence / "heap-evidence-manifest.json"
    if not manifest_path.is_file():
        return ["candidate heap evidence manifest is missing"]
    heap = json.loads(manifest_path.read_text(encoding="utf-8"))
    if heap.get("schema") != "chimali.t168.candidate-heap-evidence.v1": errors.append("candidate heap evidence schema mismatch")
    if heap.get("candidate") != {"commit": COMMIT, "tree": TREE}: errors.append("candidate heap evidence identity mismatch")
    capture = heap.get("capture", {})
    if (capture.get("runCount"), capture.get("checkpointCount"), capture.get("instrumentationPasses"), capture.get("instrumentationFailures"), capture.get("cleanupErrors")) != (10, 40, 10, 0, 0): errors.append("candidate heap capture totals mismatch")
    if capture.get("rawHprofFilesAreNotIncludedInGit") is not True or capture.get("rawMarkerDictionariesAreNotIncludedInGit") is not True: errors.append("raw heap artifacts are not explicitly excluded from Git")
    raw_dir = pathlib.Path(capture.get("rawArtifactDirectory", ""))
    if not raw_dir.is_absolute() or PACKET.resolve() in raw_dir.resolve().parents: errors.append("raw heap artifact directory is not external to the packet")
    allowed_acl = {("NT AUTHORITY\\SYSTEM", "FullControl", "Allow"), ("LOQ15IRX10-3\\octav", "FullControl", "Allow")}
    acl = {(x.get("identity"), x.get("rights"), x.get("type")) for x in capture.get("rawArtifactAcl", [])}
    if acl != allowed_acl: errors.append("raw heap artifact ACL is not restricted to the recorded operator and SYSTEM")
    runs = heap.get("runs", [])
    if len(runs) != 10 or sum(len(x.get("checkpoints", [])) for x in runs) != 40: errors.append("candidate heap run/checkpoint inventory mismatch")
    analysis_files: set[str] = set()
    source_hashes = {
        "app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt": heap.get("deviceBuild", {}).get("androidTestSource", {}).get("sha256"),
        "tools/security/run-heap-capture.ps1": heap.get("deviceBuild", {}).get("captureScript", {}).get("sha256"),
        "tools/security/HeapMarkerInspector.java": heap.get("analysisTool", {}).get("source", {}).get("sha256"),
    }
    for source_path, expected_hash in source_hashes.items():
        blob = subprocess.run(["git", "show", f"{COMMIT}:{source_path}"], capture_output=True)
        if blob.returncode or hashlib.sha256(blob.stdout).hexdigest() != expected_hash: errors.append(f"candidate heap source binding mismatch: {source_path}")
    for run in runs:
        if run.get("instrumentationExitCode") != 0 or run.get("instrumentationResult") != "OK (1 test)" or run.get("cleanupErrors") != 0: errors.append(f"candidate heap run did not pass cleanly: {run.get('runId')}")
        if run.get("device", {}).get("apiLevel") not in (29, 35): errors.append(f"candidate heap device API is unexpected: {run.get('runId')}")
        for checkpoint in run.get("checkpoints", []):
            name = checkpoint.get("analysisFile", "")
            analysis_files.add(name)
            path = (evidence / name).resolve()
            if evidence.resolve() not in path.parents or not path.is_file(): errors.append(f"candidate heap analysis report is missing/escaping: {name}")
            elif sha(path) != checkpoint.get("analysisSha256"): errors.append(f"candidate heap analysis report digest mismatch: {name}")
            if checkpoint.get("positiveControlRooted") != 2: errors.append(f"candidate heap positive control reachability mismatch: {run.get('runId')} {checkpoint.get('checkpoint')}")
            if checkpoint.get("checkpoint") in ("disposed", "deleted", "terminal") and checkpoint.get("sensitiveMarkerRooted") != 0: errors.append(f"candidate heap terminal/disposal rooted marker count is nonzero: {run.get('runId')} {checkpoint.get('checkpoint')}")
            if checkpoint.get("checkpoint") == "active" and checkpoint.get("sensitiveMarkerRooted", 0) == 0: errors.append(f"candidate heap active owner marker was not reachable: {run.get('runId')}")
    actual_reports = {p.name for p in evidence.glob("*.heap-analysis.txt")}
    if len(analysis_files) != 40 or actual_reports != analysis_files: errors.append("candidate heap sanitized report inventory mismatch")
    if any(p.suffix == ".hprof" or "expected-markers" in p.name or "instrumentation.txt" in p.name for p in evidence.rglob("*")): errors.append("raw heap or marker artifacts were copied into the review packet")
    cleanup = heap.get("postCaptureCleanup", {})
    if len(cleanup.get("devices", [])) != 2 or any(x.get("uninstalled") is not True or x.get("absenceVerified") is not True for x in cleanup.get("devices", [])): errors.append("candidate heap isolated audit package cleanup is not verified")
    return errors

def validate_clipboard_evidence() -> list[str]:
    errors: list[str] = []
    evidence = PACKET / "clipboard-api29-api35-20261206"
    manifest_path = evidence / "clipboard-evidence-manifest.json"
    if not manifest_path.is_file():
        return ["candidate clipboard evidence manifest is missing"]
    clipboard = json.loads(manifest_path.read_text(encoding="utf-8"))
    if clipboard.get("schema") != "chimali.t168.candidate-clipboard-evidence.v1": errors.append("candidate clipboard evidence schema mismatch")
    if clipboard.get("candidate") != {"commit": COMMIT, "tree": TREE}: errors.append("candidate clipboard evidence identity mismatch")
    capture = clipboard.get("capture", {})
    runs = capture.get("runs", [])
    if capture.get("runCount") != 6 or len(runs) != 6: errors.append("candidate clipboard run count mismatch")
    if capture.get("artifactsContainSyntheticTokenValues") is not False: errors.append("candidate clipboard token values are not explicitly excluded")
    raw_dir = pathlib.Path(capture.get("rawOutputDirectory", ""))
    if not raw_dir.is_absolute() or PACKET.resolve() in raw_dir.resolve().parents: errors.append("raw clipboard output directory is not external to the packet")
    allowed_acl = {("NT AUTHORITY\\SYSTEM", "FullControl", "Allow"), ("LOQ15IRX10-3\\octav", "FullControl", "Allow")}
    acl = {(x.get("identity"), x.get("rights"), x.get("type")) for x in capture.get("rawOutputAcl", [])}
    if acl != allowed_acl: errors.append("raw clipboard output ACL is not restricted to the recorded operator and SYSTEM")
    expected_sources = {
        "app/src/clipboardAudit/java/com/chimali/security/ClipboardTargetCopyActivity.kt",
        "app/src/androidTest/java/com/chimali/security/ClipboardObserverActivity.java",
        "app/src/androidTest/kotlin/com/chimali/security/ClipboardObserverIsolationTest.kt",
        "app/src/androidTest/AndroidManifest.xml",
        "tools/security/run-clipboard-observation.ps1",
        "tools/security/clipboard-observation-classification.ps1",
    }
    bindings = clipboard.get("build", {}).get("sourceBindings", {})
    if set(bindings) != expected_sources: errors.append("candidate clipboard source binding inventory mismatch")
    for source_path, binding in bindings.items():
        blob = subprocess.run(["git", "show", f"{COMMIT}:{source_path}"], capture_output=True)
        if blob.returncode or hashlib.sha256(blob.stdout).hexdigest() != binding.get("sha256"): errors.append(f"candidate clipboard source binding mismatch: {source_path}")
    artifacts: set[str] = set()
    seen: set[tuple[int, str]] = set()
    for run in runs:
        api = run.get("device", {}).get("apiLevel")
        case = run.get("case")
        if api not in (29, 35) or case not in ("scheduled-attempt", "process-termination", "process-death"): errors.append(f"candidate clipboard run identity is invalid: {run.get('runId')}")
        if (api, case) in seen: errors.append(f"duplicate candidate clipboard scenario: API {api} {case}")
        seen.add((api, case))
        name = run.get("artifact", "")
        artifacts.add(name)
        path = (evidence / name).resolve()
        if evidence.resolve() not in path.parents or not path.is_file(): errors.append(f"candidate clipboard observation is missing/escaping: {name}")
        elif sha(path) != run.get("artifactSha256"): errors.append(f"candidate clipboard observation digest mismatch: {name}")
        if run.get("cleanupSucceeded") is not True or run.get("syntheticMarkerCleanupStatus") not in ("marker-not-present-at-observation", "verified-absent-after-clear-request"): errors.append(f"candidate clipboard synthetic cleanup is not verified: {run.get('runId')}")
        if case == "scheduled-attempt" and (not str(run.get("status", "")).startswith("Passed") or run.get("observation") != "absent" or run.get("timingVerification") != "Verified"): errors.append(f"scheduled clipboard result mismatch: API {api}")
        if case == "process-termination" and (not str(run.get("status", "")).startswith("Observed") or run.get("observation") != "marker-match" or run.get("timingVerification") != "Verified"): errors.append(f"process-termination clipboard result mismatch: API {api}")
        if case == "process-death" and (not str(run.get("status", "")).startswith("Unverified") or run.get("observation") != "marker-match" or run.get("terminalOutcomeStatus") != "NoTerminalOutcomeObserved"): errors.append(f"process-death clipboard result mismatch: API {api}")
    if len(seen) != 6: errors.append("candidate clipboard API/scenario matrix is incomplete")
    if {p.name for p in evidence.glob("clipboard-observation-*.json")} != artifacts: errors.append("candidate clipboard observation file inventory mismatch")
    for path in evidence.glob("clipboard-observation-*.json"):
        text = path.read_text(encoding="utf-8")
        if re.search(r"(?i)\b[0-9a-f]{64}\b", text) or re.search(r'(?i)"[^\"]*(token|secret|clipboardText)[^\"]*"\s*:', text): errors.append(f"synthetic clipboard marker/token content found in packet artifact: {path.name}")
    cleanup = clipboard.get("postCaptureCleanup", {})
    if len(cleanup.get("devices", [])) != 2 or any(x.get("uninstalled") is not True or x.get("absenceVerified") is not True for x in cleanup.get("devices", [])): errors.append("candidate clipboard audit package cleanup is not verified")
    return errors

def main() -> int:
    errors: list[str] = []
    manifest_path = PACKET / "candidate-run" / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    git = manifest["git"]
    if (manifest.get("run_id"), git.get("source_commit"), git.get("source_tree")) != (RUN, COMMIT, TREE): errors.append("candidate run identity mismatch")
    if manifest.get("purpose") != "Candidate": errors.append("capture purpose is not Candidate")
    harness = manifest.get("harness", {})
    if harness.get("revision") != "72d7c2a363a380a006cbf4a086602cdb9892bfe6" or harness.get("tree") != "324b3a72d6701e425d8b827b458e393de64abfd4" or harness.get("clean") is not True: errors.append("trusted harness identity mismatch")
    artifacts = manifest.get("artifacts", [])
    for artifact in artifacts:
        path = (PACKET / "candidate-run" / artifact["path"]).resolve()
        if PACKET.resolve() not in path.parents or not path.is_file(): errors.append(f"missing/escaping capture artifact: {artifact.get('path')}"); continue
        if sha(path) != artifact.get("sha256"): errors.append(f"capture artifact hash mismatch: {artifact.get('path')}")
    decision = json.loads((PACKET / "canonical-comparison" / "decision.json").read_text(encoding="utf-8"))
    expected = ("TransformedTargetComparisonOnly", RUN, True, "Passed", False)
    actual = (decision.get("decision_type"), decision.get("run_id"), decision.get("comparison_only"), decision.get("comparison_result"), decision.get("promotion_eligible"))
    if actual != expected or decision.get("unmet_reasons") != []: errors.append("canonical comparison decision is not the expected passing comparison-only result")
    if decision.get("manifest_digest") != sha(manifest_path): errors.append("comparison decision does not bind the capture manifest digest")
    if decision.get("decisions", {}).get("comparison_compatibility") != "Compatible" or decision.get("decisions", {}).get("regression") != "Passed": errors.append("canonical compatibility/regression gate did not pass")
    target_root = PACKET / "published-target-readback"
    index = json.loads((target_root / "baselines" / "current.json").read_text(encoding="utf-8"))
    if index.get("run_id") != TARGET_RUN or index.get("target_commit") != TARGET or index.get("tested_commit") != TESTED_TARGET or index.get("tested_tree") != TESTED_TREE or index.get("provenance") != "TransformedTargetComparison": errors.append("accepted transformed target index identity mismatch")
    target_run = target_root / "runs" / TARGET_RUN
    target_manifest = json.loads((target_run / "manifest.json").read_text(encoding="utf-8"))
    if target_manifest.get("run_id") != TARGET_RUN or target_manifest.get("git", {}).get("original_target_commit") != TARGET or target_manifest.get("git", {}).get("source_commit") != TESTED_TARGET or target_manifest.get("git", {}).get("tested_tree") != TESTED_TREE: errors.append("published target run identity mismatch")
    target_artifacts = target_manifest.get("artifacts", [])
    for artifact in target_artifacts:
        path = (target_run / artifact["path"]).resolve()
        if target_root.resolve() not in path.parents or not path.is_file(): errors.append(f"missing/escaping target artifact: {artifact.get('path')}"); continue
        if sha(path) != artifact.get("sha256"): errors.append(f"target artifact hash mismatch: {artifact.get('path')}")
    receipt = json.loads((target_root / "target-publication-receipt.json").read_text(encoding="utf-8"))
    if receipt.get("run_id") != TARGET_RUN or receipt.get("bundle_digest") != index.get("bundle_digest") or receipt.get("status") != "Published" or receipt.get("content_readback_verified") is not True: errors.append("target publication receipt does not bind the accepted read-back")
    proof = json.loads((PACKET / "candidate-run" / "removed-module-proof.json").read_text(encoding="utf-8"))
    if proof.get("candidate_commit") != COMMIT or proof.get("candidate_tree") != TREE or proof.get("target_original_commit") != TARGET or proof.get("target_tested_commit") != TESTED_TARGET or proof.get("target_tested_tree") != TESTED_TREE: errors.append("removed-module proof identity mismatch")
    template = PACKET / "t168-independent-review-response-template.csv"
    with template.open(encoding="utf-8-sig", newline="") as stream: rows = list(csv.DictReader(stream))
    reviewer_fields = ("reviewer_assertion_adequacy", "reviewer_runtime_applicability_and_evidence", "reviewer_heap_applicability_and_evidence", "reviewer_disposition", "reviewer_rationale")
    if len(rows) != 348: errors.append(f"expected 348 review rows, found {len(rows)}")
    for number, row in enumerate(rows, start=2):
        if any(row.get(field, "").strip() for field in reviewer_fields): errors.append(f"reviewer-owned fields are not blank at CSV row {number}")
    xml = ET.parse(PACKET / "VaultDetailOwnershipTest.xml").getroot()
    if (xml.get("tests"), xml.get("failures"), xml.get("errors"), xml.get("skipped")) != ("12", "0", "0", "0"): errors.append("exact-candidate VaultDetailOwnershipTest report result mismatch")
    if sum(case.get("name", "").startswith("dismissalDuringLabelLookupSkipsDecryptionAndErasesFetchedItem[") for case in xml.findall("testcase")) != 3: errors.append("three parameterized dismissal regression cases are not present in exact-candidate XML")
    errors.extend(validate_heap_evidence())
    errors.extend(validate_clipboard_evidence())
    sums = PACKET / "SHA256SUMS.txt"
    if not sums.is_file(): errors.append("SHA256SUMS.txt is missing")
    else:
        listed: set[str] = set()
        for line in sums.read_text(encoding="utf-8").splitlines():
            if not line.strip(): continue
            digest, rel = line.split("  ", 1); rel = rel.replace("\\", "/"); listed.add(rel)
            path = (PACKET / pathlib.PurePosixPath(rel)).resolve()
            if PACKET.resolve() not in path.parents or not path.is_file(): errors.append(f"checksum path missing/escaping: {rel}")
            elif sha(path) != digest: errors.append(f"packet checksum mismatch: {rel}")
        actual_files = {p.relative_to(PACKET).as_posix() for p in PACKET.rglob("*") if p.is_file() and p != sums}
        if actual_files != listed: errors.append(f"checksum coverage mismatch: unlisted={len(actual_files-listed)} missing={len(listed-actual_files)}")
    source = subprocess.run([sys.executable, str(PACKET / "verify-candidate-source-inventory.py")], capture_output=True, text=True)
    if source.returncode: errors.append("source inventory verifier failed: " + source.stdout.strip() + " " + source.stderr.strip())
    print(f"run={RUN} artifacts={len(artifacts)} review_rows={len(rows)} errors={len(errors)}")
    for error in errors: print(error, file=sys.stderr)
    return 1 if errors else 0

if __name__ == "__main__": raise SystemExit(main())
