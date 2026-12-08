#!/usr/bin/env python3
"""Verify the focused candidate-bound API ownership reassessment packet."""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
COMMIT = "2dff86bde4b08cc1d4bcc955236d8c47daec9b79"
TREE = "92504c43008ea75a665267ec87784cde0c1657ab"
OLD_COMMIT = "9972d843a02d1f924519e8c8f5875feb67ea22d6"
TEST_PATH = "core/security/src/androidHostTest/kotlin/com/chimali/core/security/impl/SecurityApiOwnershipContractTest.kt"
EXPECTED_CASES = {
    "metadata token API borrows mutable text and returns independent caller owned tokens()",
    "master seed generator API borrows mnemonic and returns distinct caller owned arrays()",
    "encrypted metadata API borrows inputs and returns independent owned buffers()",
}
REPORT_ARTIFACT = "reports/tests/core/security/build/test-results/testAndroidHostTest/TEST-com.chimali.core.security.impl.SecurityApiOwnershipContractTest.xml"


def fail(message: str) -> None:
    raise SystemExit(f"T168 API ownership candidate packet failed: {message}")


def digest(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(REPO), *args], text=True).strip()


def main() -> None:
    binding = json.loads((HERE / "bindings.json").read_text(encoding="utf-8"))
    manifest_path = HERE / "capture/manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    decision_path = HERE / "comparison/decision.json"
    decision = json.loads(decision_path.read_text(encoding="utf-8"))
    current_index = json.loads((HERE / "baseline/current.json").read_text(encoding="utf-8"))
    target_binding = json.loads((HERE / "baseline/target-baseline-binding.json").read_text(encoding="utf-8"))
    target_manifest = json.loads((HERE / "baseline/target-baseline-manifest.json").read_text(encoding="utf-8"))
    removal = json.loads((HERE / "capture/removed-module-proof.json").read_text(encoding="utf-8"))

    tree = git("rev-parse", f"{COMMIT}^{{tree}}")
    if binding.get("candidate_commit") != COMMIT or binding.get("candidate_tree") != TREE or tree != TREE:
        fail("candidate commit/tree identity mismatch")
    if binding.get("capture_run_id") != manifest.get("run_id") or manifest.get("purpose") != "Candidate":
        fail("capture run or purpose does not match the packet")
    git_record = manifest.get("git", {})
    if git_record.get("source_commit") != COMMIT or git_record.get("source_tree") != TREE:
        fail("capture manifest is not bound to the exact candidate commit/tree")
    if git_record.get("target_commit") != target_binding.get("original_target_commit"):
        fail("candidate capture target differs from the reviewed target binding")
    if digest(manifest_path) != binding.get("capture_manifest_sha256"):
        fail("capture manifest digest mismatch")
    if digest(HERE / "capture/changed-paths.txt") != binding.get("capture_changed_paths_sha256"):
        fail("captured changed-path list digest mismatch")

    source = (HERE / "SecurityApiOwnershipContractTest.kt").read_bytes()
    candidate_source = subprocess.check_output(["git", "-C", str(REPO), "show", f"{COMMIT}:{TEST_PATH}"])
    if source != candidate_source or digest(HERE / "SecurityApiOwnershipContractTest.kt") != binding.get("test_source_sha256"):
        fail("maintained test source does not match the candidate Git blob")
    production_paths = [
        path
        for path in git("diff", "--name-only", OLD_COMMIT, COMMIT).splitlines()
        if any(marker in f"/{path}/" for marker in ("/src/main/", "/src/commonMain/", "/src/androidMain/", "/src/iosMain/"))
    ]
    if production_paths:
        fail(f"production source changed since the reviewed candidate: {production_paths[:8]}")

    report = HERE / "capture/api-contract-junit.xml"
    report_root = ET.parse(report).getroot()
    counts = {key: int(report_root.attrib.get(key, "-1")) for key in ("tests", "failures", "errors", "skipped")}
    if counts != {"tests": 3, "failures": 0, "errors": 0, "skipped": 0}:
        fail(f"JUnit counters mismatch: {counts}")
    if report_root.attrib.get("name") != "com.chimali.core.security.impl.SecurityApiOwnershipContractTest":
        fail("unexpected JUnit suite name")
    cases = {case.attrib.get("name") for case in report_root.findall("testcase")}
    if cases != EXPECTED_CASES:
        fail(f"JUnit test cases mismatch: {cases}")
    report_digest = digest(report)
    if report_digest != binding.get("capture_report_sha256"):
        fail("included JUnit report digest mismatch")
    artifacts = {item.get("path"): item.get("sha256") for item in manifest.get("artifacts", [])}
    if artifacts.get(REPORT_ARTIFACT) != report_digest:
        fail("JUnit report digest does not match the capture manifest")
    if not any(task.get("task_path") == ":core:security:testAndroidHostTest" and task.get("executed") and not task.get("failed") for task in manifest.get("workload", {}).get("host_test_tasks", [])):
        fail("capture manifest does not record the security Android Host test task as passed")

    if digest(decision_path) != binding.get("decision_sha256") or decision.get("run_id") != manifest.get("run_id"):
        fail("comparison decision digest or run identity mismatch")
    if decision.get("manifest_digest") != digest(manifest_path):
        fail("comparison decision does not bind the captured manifest")
    if decision.get("decision_type") != "TransformedTargetComparisonOnly" or decision.get("comparison_only") is not True:
        fail("decision is not explicitly transformed-target comparison-only")
    decisions = decision.get("decisions", {})
    if decision.get("comparison_result") != "Passed" or decisions.get("collection") != "Complete" or decisions.get("tests") != "Passed" or decisions.get("floors") != "Passed" or decisions.get("comparison_compatibility") != "Compatible" or decisions.get("regression") != "Passed":
        fail("candidate floors or comparison/regression checks did not pass")
    if decision.get("promotion_eligible") is not False or decisions.get("publication") != "Pending" or decisions.get("integration") != "Unverified":
        fail("comparison-only limits are absent or altered")

    if digest(HERE / "baseline/current.json") != binding.get("baseline_index_sha256"):
        fail("published baseline index digest mismatch")
    if current_index.get("provenance") != "TransformedTargetComparison" or current_index.get("run_id") != target_binding.get("baseline_run_id"):
        fail("current accepted baseline index does not match the reviewed transformed target")
    if digest(HERE / "baseline/target-baseline-binding.json") != binding.get("target_binding_sha256"):
        fail("target baseline binding digest mismatch")
    if current_index.get("target_commit") != target_binding.get("original_target_commit") or current_index.get("tested_commit") != target_binding.get("tested_target_commit"):
        fail("original target/tested target identities differ from the accepted index")
    if target_manifest.get("git", {}).get("target_commit") != target_binding.get("original_target_commit") or target_manifest.get("git", {}).get("source_commit") != target_binding.get("tested_target_commit"):
        fail("retained target capture manifest does not match the target binding")

    if removal.get("candidate_commit") != COMMIT or removal.get("candidate_tree") != TREE:
        fail("removed-module proof is not bound to this candidate")
    if removal.get("target_original_commit") != target_binding.get("original_target_commit") or removal.get("target_tested_commit") != target_binding.get("tested_target_commit"):
        fail("removed-module proof target identities mismatch")
    if digest(HERE / "baseline/target-inventory.json") != binding.get("target_inventory_sha256") or removal.get("target_inventory_digest") != binding.get("target_inventory_sha256"):
        fail("removed-module proof target inventory digest mismatch")
    if digest(HERE / "baseline/target-counters.json") != binding.get("target_counters_sha256") or removal.get("target_counters_digest") != binding.get("target_counters_sha256"):
        fail("removed-module proof target counters digest mismatch")
    if not any(entry.get("module_path") == ":core:bluetooth" and entry.get("disposition") == "RemovedFromCandidate" and entry.get("candidate_project_absent") and entry.get("candidate_source_absent") for entry in removal.get("removed_modules", [])):
        fail("legitimate :core:bluetooth removal disposition is missing")

    for line in (HERE / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        expected, relative = line.split(" *", 1)
        if digest(HERE / relative) != expected:
            fail(f"packet checksum mismatch: {relative}")
    print("PASS: exact candidate, API test source, capture run, and JUnit report are bound")
    print("PASS: three interface ownership contract cases passed with no failures/errors/skips")
    print("PASS: transformed-target floors, compatibility, and regression passed; promotion remains disabled")
    print("PASS: accepted target identities and exact removed-module proof match the candidate")
    print("PASS: packet checksums match; no reviewer disposition or release approval is asserted")


if __name__ == "__main__":
    main()
