#!/usr/bin/env python3
"""Fail-closed verification for the 2cf0a99 T168 reviewer packet."""

import csv
import hashlib
import json
import pathlib
import re
import subprocess
import sys


ROOT = pathlib.Path(__file__).resolve().parent
COMMIT = "2cf0a99fd0a6cd834fa78d54af3f46afd49a9fce"
TREE = "e31e5db2b5642527429d2e9aa5380389d98a961f"
RUN_ID = "d7160b74-d02b-4149-8a40-a119394ddae7"
TARGET_COMMIT = "f1fd56baf8641cea99edc7fafa8725fdda21044c"
TARGET_RUN = "5826020c-430c-4dc2-82cd-3bee8014a5ae"
errors = []


def read_json(path: pathlib.Path):
    return json.loads(path.read_text(encoding="utf-8"))


checksums = ROOT / "SHA256SUMS.txt"
listed = {}
for line in checksums.read_text(encoding="utf-8").splitlines():
    match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
    if not match:
        errors.append("malformed SHA256SUMS.txt line")
        continue
    digest, relative = match.groups()
    if relative in listed:
        errors.append(f"duplicate checksum path: {relative}")
    listed[relative] = digest

actual = {
    path.relative_to(ROOT).as_posix(): path
    for path in ROOT.rglob("*")
    if path.is_file() and path != checksums
}
if set(listed) != set(actual):
    errors.append(
        f"checksum file set differs: unlisted={len(set(actual)-set(listed))}, "
        f"missing={len(set(listed)-set(actual))}"
    )
for relative, path in actual.items():
    if relative in listed:
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != listed[relative]:
            errors.append(f"checksum mismatch: {relative}")

run_root = ROOT / "candidate-run" / RUN_ID
manifest = read_json(run_root / "manifest.json")
if manifest.get("run_id") != RUN_ID:
    errors.append("candidate run ID mismatch")
if manifest.get("git", {}).get("source_commit") != COMMIT:
    errors.append("candidate commit mismatch")
if manifest.get("git", {}).get("source_tree") != TREE:
    errors.append("candidate tree mismatch")
if manifest.get("git", {}).get("target_commit") != TARGET_COMMIT:
    errors.append("candidate target commit mismatch")
if manifest.get("decisions", {}).get("collection") != "Complete":
    errors.append("candidate collection is not Complete")
if manifest.get("decisions", {}).get("tests") != "Passed":
    errors.append("candidate tests are not Passed")

decision = read_json(ROOT / "canonical-comparison" / "decision.json")
if decision.get("run_id") != RUN_ID or decision.get("decision_type") != "TransformedTargetComparisonOnly":
    errors.append("canonical decision is not bound to this transformed-target run")
expected_decisions = {
    "collection": "Complete",
    "tests": "Passed",
    "floors": "Passed",
    "comparison_compatibility": "Compatible",
    "regression": "Passed",
    "integration": "Unverified",
    "publication": "Pending",
}
for name, expected in expected_decisions.items():
    if decision.get("decisions", {}).get(name) != expected:
        errors.append(f"canonical decision {name} is not {expected}")
if decision.get("promotion_eligible") is not False or decision.get("comparison_only") is not True:
    errors.append("canonical decision is incorrectly marked promotable")

baseline_root = ROOT / "published-target-readback"
index = read_json(baseline_root / "baselines" / "current.json")
target_manifest = read_json(
    baseline_root / "runs" / TARGET_RUN / "manifest.json"
)
if index.get("run_id") != TARGET_RUN or target_manifest.get("run_id") != TARGET_RUN:
    errors.append("published target run identity mismatch")
if index.get("target_commit") != TARGET_COMMIT:
    errors.append("published target index commit mismatch")
if index.get("provenance") != "TransformedTargetComparison":
    errors.append("published target transformation provenance is missing")

proof = read_json(run_root / "removed-module-proof.json")
if proof.get("candidate_commit") != COMMIT or proof.get("candidate_tree") != TREE:
    errors.append("removed-module proof is not bound to this exact candidate")
if proof.get("target_original_commit") != TARGET_COMMIT:
    errors.append("removed-module proof target identity mismatch")
removed = proof.get("removed_modules", [])
if len(removed) != 1 or removed[0].get("module_path") != ":core:bluetooth":
    errors.append("expected exact :core:bluetooth removal proof")

with (ROOT / "t168-independent-review-response-template.csv").open(
    encoding="utf-8-sig", newline=""
) as stream:
    rows = list(csv.DictReader(stream))
if len(rows) != 348:
    errors.append(f"expected 348 reviewer rows, found {len(rows)}")
reviewer_fields = (
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_disposition",
    "reviewer_rationale",
)
if any(row.get(field, "").strip() for row in rows for field in reviewer_fields):
    errors.append("reviewer template contains a nonblank reviewer disposition")
summary = read_json(ROOT / "crosswalk-summary.json")
if summary.get("candidate_commit") != COMMIT or summary.get("candidate_tree") != TREE:
    errors.append("review crosswalk identity mismatch")
if summary.get("rows") != len(rows):
    errors.append("review crosswalk row count mismatch")

inventory = read_json(ROOT / "t168-candidate-source-inventory-2cf0a99.json")
if inventory.get("commit") != COMMIT or inventory.get("tree") != TREE:
    errors.append("candidate source inventory identity mismatch")
if len(inventory.get("files", [])) != 731 or len(inventory.get("usages", [])) != 637:
    errors.append("candidate source inventory counts differ from reviewed packet")

heap_root = ROOT / "heap-api29-api35-20261205"
heap_manifest = read_json(heap_root / "heap-evidence-manifest.json")
if heap_manifest.get("candidate", {}).get("commit") != COMMIT or heap_manifest.get("candidate", {}).get("tree") != TREE:
    errors.append("heap evidence candidate identity mismatch")
if heap_manifest.get("candidate", {}).get("captureRun") != RUN_ID:
    errors.append("heap evidence coverage capture identity mismatch")
heap_runs = heap_manifest.get("capture", {}).get("runs", [])
if len(heap_runs) != 10:
    errors.append(f"expected ten candidate-bound heap runs, found {len(heap_runs)}")
heap_checkpoints = 0
for heap_run in heap_runs:
    if heap_run.get("instrumentationExitCode") != 0 or heap_run.get("instrumentationResult") != "OK (1 test)" or heap_run.get("cleanupErrors") != 0:
        errors.append(f"heap run did not pass cleanly: {heap_run.get('runId')}")
    for checkpoint in heap_run.get("checkpoints", []):
        heap_checkpoints += 1
        analysis_path = heap_root / checkpoint.get("analysisFile", "")
        if not analysis_path.is_file():
            errors.append(f"missing sanitized heap analysis: {checkpoint.get('analysisFile')}")
        elif hashlib.sha256(analysis_path.read_bytes()).hexdigest() != checkpoint.get("analysisSha256"):
            errors.append(f"sanitized heap analysis hash mismatch: {checkpoint.get('analysisFile')}")
if heap_checkpoints != 40:
    errors.append(f"expected 40 candidate-bound HPROF analyses, found {heap_checkpoints}")
with (heap_root / "heap-results.csv").open(encoding="utf-8-sig", newline="") as stream:
    heap_rows = list(csv.DictReader(stream))
if len(heap_rows) != 40:
    errors.append(f"expected 40 heap result rows, found {len(heap_rows)}")
for heap_row in heap_rows:
    if int(heap_row.get("positive_control_rooted_hits", "0")) < 1:
        errors.append(f"heap positive control was not strongly rooted: {heap_row.get('run_id')} {heap_row.get('checkpoint')}")
    if heap_row.get("checkpoint") in {"disposed", "deleted", "terminal"} and int(heap_row.get("strongly_rooted_synthetic_hits", "-1")) != 0:
        errors.append(f"synthetic marker remained rooted after disposal: {heap_row.get('run_id')} {heap_row.get('checkpoint')}")
clipboard_root = ROOT / "clipboard-api29-api35-20261205"
clipboard_manifest = read_json(clipboard_root / "clipboard-evidence-manifest.json")
if clipboard_manifest.get("candidate", {}).get("commit") != COMMIT or clipboard_manifest.get("candidate", {}).get("tree") != TREE:
    errors.append("clipboard evidence candidate identity mismatch")
if clipboard_manifest.get("candidate", {}).get("coverageRun") != RUN_ID:
    errors.append("clipboard evidence coverage capture identity mismatch")
clipboard_runs = clipboard_manifest.get("runs", [])
if len(clipboard_runs) != 6:
    errors.append(f"expected six candidate-bound clipboard receipts, found {len(clipboard_runs)}")
expected_clipboard = {
    "c2f-api29-scheduled-20261205": ("scheduled-attempt", "Passed (scheduled cleanup request observed; clipboard independently observed as absent)"),
    "c2f-api35-scheduled-attempt-20261205": ("scheduled-attempt", "Passed (scheduled cleanup request observed; clipboard independently observed as absent)"),
    "c2f-api29-process-termination-20261205": ("process-termination", "Observed (ordinary process terminated; clipboard independently observed as marker-match after scheduled deadline)"),
    "c2f-api35-process-termination-20261205": ("process-termination", "Observed (ordinary process terminated; clipboard independently observed as marker-match after scheduled deadline)"),
    "c2f-api29-process-death-20261205": ("process-death", "Unverified (force-stop; no terminal cleanup outcome observed; clipboard independently observed as marker-match)"),
    "c2f-api35-process-death-20261205": ("process-death", "Unverified (force-stop; no terminal cleanup outcome observed; clipboard independently observed as marker-match)"),
}
seen_clipboard = set()
for clipboard_run in clipboard_runs:
    run_id = clipboard_run.get("runId")
    seen_clipboard.add(run_id)
    if run_id not in expected_clipboard:
        errors.append(f"unexpected clipboard run ID: {run_id}")
        continue
    case, status = expected_clipboard[run_id]
    if clipboard_run.get("case") != case or clipboard_run.get("status") != status:
        errors.append(f"clipboard outcome mismatch: {run_id}")
    receipt = clipboard_root / clipboard_run.get("receipt", "")
    if not receipt.is_file() or hashlib.sha256(receipt.read_bytes()).hexdigest() != clipboard_run.get("receiptSha256"):
        errors.append(f"clipboard receipt missing or hash mismatch: {run_id}")
    if clipboard_run.get("cleanupSucceeded") is not True:
        errors.append(f"clipboard harness cleanup failed: {run_id}")
    if clipboard_run.get("case") in {"process-termination", "process-death"} and clipboard_run.get("observation") != "marker-match":
        errors.append(f"clipboard marker persistence not observed: {run_id}")
    if clipboard_run.get("case") in {"process-termination", "process-death"} and clipboard_run.get("syntheticMarkerCleanupStatus") != "verified-absent-after-clear-request":
        errors.append(f"synthetic clipboard observer cleanup not verified: {run_id}")
    if clipboard_run.get("case") == "process-termination" and clipboard_run.get("scheduledDeadlineObserved") is not True:
        errors.append(f"clipboard deadline not observed after process termination: {run_id}")
if seen_clipboard != set(expected_clipboard):
    errors.append("candidate-bound clipboard run set is incomplete")
if clipboard_manifest.get("postCaptureCleanup", {}).get("targetAndObserverPackagesUninstalled") is not True:
    errors.append("clipboard audit package cleanup is not verified")

# Verify the candidate-bound behavioral follow-up reports referenced by the reviewer packet.
behavioral_followup = ROOT / "behavioral-followup-evidence.md"
if not behavioral_followup.is_file():
    errors.append("candidate behavioral follow-up evidence is missing")
else:
    followup_text = behavioral_followup.read_text(encoding="utf-8")
    for required_text in (
        COMMIT,
        TREE,
        RUN_ID,
        "hmac-secret",
        "remains unsupported",
        "T168 remains open",
        "production R8/signing",
    ):
        if required_text not in followup_text:
            errors.append(f"behavioral follow-up omits required scope statement: {required_text}")

expected_behavioral_reports = {
    "feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2Fido21FlagsTest.xml": {
        "sha256": "81caa6477615d11966ae514400966439f6e8fb046a4bc2865d316f54ee5787ba",
        "tests": 6,
        "cases": {"t056b getInfoResponse advertises implemented FIDO2_1 extensions only()"},
    },
    "feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.AssertionExtensionOutputProviderTest.xml": {
        "sha256": "812fb3878e01e5be2ccf3ac65b25702d5c73d19a2dd00ae3c9e5a8d3669d711b",
        "tests": 2,
        "cases": {"unsupported hmac-secret request produces no authenticator extension output()"},
    },
    "feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionSignedAuthenticatorDataTest.xml": {
        "sha256": "3a10adbfd6eb2adde807799f0e06e531cd7798c4c7b3e24a51bc92788249fa6c",
        "tests": 3,
        "cases": {"unsupported hmac-secret request signs an assertion without extension output()"},
    },
    "feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.PrfKeyDerivationZeroingTest.xml": {
        "sha256": "43da6ca7ebedd9ebc5f25c3e3168adeb2ef7e4732b830af3ac4d0ab9c8a97077",
        "tests": 1,
        "cases": {"PrfExtensionOutput clear() zeros all output buffers()"},
    },
}
local_profile_report = run_root / "reports/tests/feature/fido2/build/outputs/androidTest-results/connected/androidMain/TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml"
expected_local_profile_cases = {
    "foregroundOwnerCanEndWhileAuthenticatorOwnerKeepsWalletSessionAlive",
    "replacingEncryptedWalletFencesAdmittedAndroidProviderOwner",
    "androidProvidersGenerateAndVerifyAllSupportedCredentialSignatures",
    "encryptedProjectionReplacementRollsBackEarlierDeletionWhenInsertFails",
    "severeMemoryTrimLevelsFenceWalletOwnersAndPermitEncryptedReconstruction",
    "emptyEncryptedRecoveryStoreInitializesAndReconstructsTheSameWalletAndDatabase",
    "generationFenceDiscardsSynchronousP256DerivationResult",
}
if not local_profile_report.is_file():
    errors.append("candidate LocalProfileLifecycleTest report is missing")
else:
    if hashlib.sha256(local_profile_report.read_bytes()).hexdigest() != "2203b068cea7c660b26cdb7a3d02913b4beb9c168fd55d53c106c58be900a9d7":
        errors.append("candidate LocalProfileLifecycleTest report hash mismatch")
    try:
        import xml.etree.ElementTree as ET

        local_root = ET.parse(local_profile_report).getroot()
        local_cases = {
            case.get("name"): case
            for case in local_root.iter("testcase")
            if case.get("classname") == "com.chimali.fido2.data.crypto.LocalProfileLifecycleTest"
        }
        if set(local_cases) != expected_local_profile_cases:
            errors.append("candidate LocalProfileLifecycleTest case set changed")
        elif any(
            local_cases[name].find(tag) is not None
            for name in local_cases
            for tag in ("failure", "error", "skipped")
        ):
            errors.append("candidate LocalProfileLifecycleTest has a failed, errored, or skipped case")
    except ET.ParseError as exc:
        errors.append(f"invalid candidate LocalProfileLifecycleTest report: {exc}")

expected_behavioral_sources = {
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2Fido21FlagsTest.kt": (
        "f2cc882c0320c556ea1505c7e8207e34d0f46088",
        "983060758ac4179f327f45f7f661bb2e92f4f0da7265c7d9f72a7f666c17c422",
    ),
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/AssertionExtensionOutputProviderTest.kt": (
        "9fe49e2b6b56d7022f1a80c1fc4815d1f0711994",
        "7cbe6779b458539c55c8fb8cb6599ac5b75efb9638f0429594bf7a6c7d0974e9",
    ),
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/usecase/GetAssertionSignedAuthenticatorDataTest.kt": (
        "39f67590fb26083c462a403daaba878533e6ee7f",
        "400c730f49e5843c2ecaffdd1901e91a71577869e088a79d96d7f9c8a73476b7",
    ),
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/AssertionExtensionOutputProvider.kt": (
        "ebfa5961ebafd747834d039fcd9f8707ece60a96",
        "657107fb3ad0b14099495d1e632d2a735e2900c4fad58840d03255cbb2caa2f0",
    ),
    "app/src/androidTest/kotlin/com/chimali/di/VaultPasskeyWiringTest.kt": (
        "62dfa8d6546c798a74a8885ad2197d58b0122ad4",
        "796f80f1cb49ecba98a0d4d1a24c5b3861e40892bb910837fa7601b023a8ed02",
    ),
}
for source_path, (expected_blob, expected_sha256) in expected_behavioral_sources.items():
    try:
        source_bytes = subprocess.check_output(
            ["git", "cat-file", "blob", f"{COMMIT}:{source_path}"],
            cwd=ROOT,
            stderr=subprocess.DEVNULL,
        )
    except subprocess.CalledProcessError:
        errors.append(f"candidate behavioral source unavailable: {source_path}")
        continue
    actual_blob = subprocess.check_output(
        ["git", "rev-parse", f"{COMMIT}:{source_path}"],
        cwd=ROOT,
        text=True,
        stderr=subprocess.DEVNULL,
    ).strip()
    if actual_blob != expected_blob:
        errors.append(f"candidate behavioral source Git blob mismatch: {source_path}")
    if hashlib.sha256(source_bytes).hexdigest() != expected_sha256:
        errors.append(f"candidate behavioral source SHA-256 mismatch: {source_path}")

for suffix, expected in expected_behavioral_reports.items():
    report = run_root / "reports" / "tests" / suffix
    if not report.is_file():
        errors.append(f"missing candidate behavioral report: {suffix}")
        continue
    if hashlib.sha256(report.read_bytes()).hexdigest() != expected["sha256"]:
        errors.append(f"candidate behavioral report hash mismatch: {suffix}")
        continue
    try:
        import xml.etree.ElementTree as ET

        suite = ET.parse(report).getroot()
    except ET.ParseError as exc:
        errors.append(f"invalid candidate behavioral report {suffix}: {exc}")
        continue
    cases = {case.get("name"): case for case in suite.iter("testcase")}
    if len(cases) != expected["tests"]:
        errors.append(f"candidate behavioral report case count mismatch: {suffix}")
    if suite.get("failures") != "0" or suite.get("errors") != "0" or suite.get("skipped") != "0":
        errors.append(f"candidate behavioral report suite has failures, errors, or skips: {suffix}")
    if expected["cases"].difference(cases):
        errors.append(f"candidate behavioral test case missing: {suffix}")
    for name in expected["cases"].intersection(cases):
        case = cases[name]
        if case.find("failure") is not None or case.find("error") is not None or case.find("skipped") is not None:
            errors.append(f"candidate behavioral test did not pass: {suffix}::{name}")

vault_report = (
    run_root
    / "reports/tests/app/build/outputs/androidTest-results/connected/shrunkDebug"
    / "TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml"
)
if not vault_report.is_file():
    errors.append("candidate synthetic vault deletion report is missing")
else:
    if hashlib.sha256(vault_report.read_bytes()).hexdigest() != "4ee9755ab9061a63e04f78779f6f8417816309ef6da13f78f5489928984f7cc6":
        errors.append("candidate synthetic vault deletion report hash mismatch")
    try:
        import xml.etree.ElementTree as ET

        suite = ET.parse(vault_report).getroot()
        if (
            suite.get("tests") != "24"
            or suite.get("failures") != "0"
            or suite.get("errors") != "0"
            or suite.get("skipped") != "4"
        ):
            errors.append("candidate synthetic vault deletion report suite totals changed")
        matching = [
            case
            for case in suite.iter("testcase")
            if case.get("name") == "productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection"
        ]
        if len(matching) != 1:
            errors.append("expected one exact-candidate synthetic vault deletion test")
        elif any(matching[0].find(tag) is not None for tag in ("failure", "error", "skipped")):
            errors.append("exact-candidate synthetic vault deletion test did not pass")
    except ET.ParseError as exc:
        errors.append(f"invalid candidate synthetic vault deletion report: {exc}")

# Recompute the report-name audit over every candidate-run JUnit XML file.
reports_root = run_root / "reports/tests"
report_files = report_suites = report_cases = report_failures = report_errors = report_skips = 0
malformed_reports = []
duplicate_report_identities = []
for report_path in reports_root.rglob("*.xml"):
    report_files += 1
    try:
        import xml.etree.ElementTree as ET

        report_root = ET.parse(report_path).getroot()
    except ET.ParseError as exc:
        malformed_reports.append(f"{report_path.relative_to(reports_root).as_posix()}: {exc}")
        continue
    suites = list(report_root.iter("testsuite"))
    if report_root.tag == "testsuite" and not suites:
        suites = [report_root]
    report_suites += len(suites)
    cases_in_report = list(report_root.iter("testcase"))
    report_cases += len(cases_in_report)
    for suite in suites:
        report_failures += int(suite.get("failures", "0"))
        report_errors += int(suite.get("errors", "0"))
        report_skips += int(suite.get("skipped", "0"))
    identities = {}
    for case in cases_in_report:
        identity = (case.get("classname", ""), case.get("name", ""))
        identities[identity] = identities.get(identity, 0) + 1
    duplicate_report_identities.extend(
        (report_path.relative_to(reports_root).as_posix(), identity, count)
        for identity, count in identities.items()
        if count > 1
    )
if (report_files, report_suites, report_cases, report_failures, report_errors, report_skips) != (269, 304, 1937, 0, 0, 4):
    errors.append("candidate JUnit report totals differ from the reviewed capture")
if malformed_reports:
    errors.append(f"candidate JUnit XML reports are malformed: {malformed_reports[:3]}")
if duplicate_report_identities:
    errors.append(f"candidate JUnit reports contain repeated class/name pairs: {duplicate_report_identities[:3]}")

expected_audit = {
    "candidate_commit": COMMIT,
    "candidate_tree": TREE,
    "capture_run": RUN_ID,
    "xml_report_files": 269,
    "test_suites": 304,
    "test_cases": 1937,
    "failures": 0,
    "errors": 0,
    "skips": 4,
    "malformed_xml_reports": 0,
    "duplicate_classname_name_pairs_within_report": 0,
}
audit_path = ROOT / "test-report-attribution-audit.json"
audit = read_json(audit_path) if audit_path.is_file() else {}
if audit != expected_audit:
    errors.append("test report attribution audit summary does not match exact-candidate XML reports")

review_instructions_path = ROOT / "independent-review-instructions.md"
if not review_instructions_path.is_file():
    errors.append("transferable independent-review instructions are missing")
else:
    review_instructions = review_instructions_path.read_text(encoding="utf-8")
    for required in (
        COMMIT,
        TREE,
        RUN_ID,
        "reviewer_assertion_adequacy",
        "t168-independent-review-response-completed.csv",
        "t168-independent-review-final-SHA256SUMS.txt",
    ):
        if required not in review_instructions:
            errors.append(f"reviewer instructions omit required identity/deliverable: {required}")

expected_inventory_mismatches = {
    (
        "core/common/src/commonMain/kotlin/com/chimali/core/common/datastore/UserPreferencesSerializer.kt",
        "aa59d2b7928cbab62ff606ce20f69754a4abbda4da0f5ed3cc11b5f741870cb1",
        "b9746dec26dfb8033eb3dd9f97fca5d543a39a148af1fcb82b6526372606abb9",
    ),
    (
        "core/common/src/commonTest/kotlin/com/chimali/core/common/datastore/UserPreferencesSerializerTest.kt",
        "3f22789e4cbda408ebf3f03135bebafdc1fda127033f2819ffbbac7abb3d5510",
        "71dcf64e7b16049a95a00cbbf05d7a39377ddb3769f9ce560eb65d2a90d1f219",
    ),
    (
        "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/LocalProfileLifecycleTest.kt",
        "cd1d41899bf83e34283c9b4238e4ee69b1cb89cac0bf5b3dcece38d8e0533b28",
        "ac1f24a30d948f914323f8675dfa7e77ad14f9b249ec7cfcfa6e96f6f0e10e8b",
    ),
    (
        "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/PrfKeyDerivationZeroingTest.kt",
        "c1dd50812f5a412faaa1791325c453599e8453b08b9dc336ef21ef3388600be9",
        "3c5f532e7a13c96bd9d9142f375c258a8b2dec3993606cd47ac3b7d538be0467",
    ),
    (
        "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/integration/AuthenticationConsentStateOwnershipTest.kt",
        "858d9a527c4540d74d11c0abdb5e30c5b3628f437c6bc624e6ef0d675125ffb7",
        "5d78a41767bb0643cf8853186e33ed46c68ed31c6079126621f4033e68c40490",
    ),
}
refresh_summary_path = ROOT / "inventory-refresh-summary.json"
refresh_summary = read_json(refresh_summary_path) if refresh_summary_path.is_file() else {}
if refresh_summary.get("candidate_commit") != COMMIT or refresh_summary.get("candidate_tree") != TREE:
    errors.append("candidate inventory refresh summary identity mismatch")
if refresh_summary.get("files") != 731 or refresh_summary.get("usages") != 637:
    errors.append("candidate inventory refresh summary counts mismatch")
reported_mismatches = {
    (item.get("path"), item.get("inventory_proposal_sha256"), item.get("candidate_sha256"))
    for item in refresh_summary.get("proposal_hash_mismatch", [])
}
if reported_mismatches != expected_inventory_mismatches:
    errors.append("historical candidate inventory proposal hash mismatches changed")
reinspected_rationales = set(refresh_summary.get("candidate_reinspected_rationales", []))
if any(path not in reinspected_rationales for path, _, _ in expected_inventory_mismatches):
    errors.append("a historical proposal hash mismatch lacks a manual candidate-specific rationale")
if set(refresh_summary.get("candidate_reinspected_usages", [])) != {
    "U-FIDO-LOCAL-PROFILE-DB-TEST-001",
    "U-FIDO-PRF-DERIVATION-TEST-OWNER-001",
}:
    errors.append("candidate inventory usage reassessments are incomplete")

inventory_by_path = {item["path"]: item for item in inventory.get("files", [])}
local_profile_inventory = inventory_by_path.get("feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/LocalProfileLifecycleTest.kt", {})
prf_inventory = inventory_by_path.get("feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/PrfKeyDerivationZeroingTest.kt", {})
if "seven passing LocalProfileLifecycleTest cases" not in local_profile_inventory.get("rationale", ""):
    errors.append("LocalProfileLifecycleTest source rationale is not candidate-specific")
if "PrfExtensionOutput.clear()" not in prf_inventory.get("rationale", ""):
    errors.append("PRF zeroing test source rationale is inaccurate")
usage_by_id = {item["usage_id"]: item for item in inventory.get("usages", [])}
local_profile_usage = usage_by_id.get("U-FIDO-LOCAL-PROFILE-DB-TEST-001", {})
prf_usage = usage_by_id.get("U-FIDO-PRF-DERIVATION-TEST-OWNER-001", {})
if COMMIT not in local_profile_usage.get("revision", "") or "seven LocalProfileLifecycleTest cases passing" not in local_profile_usage.get("status", ""):
    errors.append("LocalProfileLifecycleTest usage row is stale or lacks scoped candidate status")
if COMMIT not in prf_usage.get("revision", "") or "single synthetic cleanup test passing" not in prf_usage.get("status", ""):
    errors.append("PRF zeroing test usage row is stale or lacks candidate report status")
print(
    f"candidate={COMMIT} tree={TREE} run={RUN_ID} reviewer_rows={len(rows)} "
    f"source_files={len(inventory.get('files', []))} usages={len(inventory.get('usages', []))} "
    f"packet_files={len(actual)} errors={len(errors)}"
)
for error in errors:
    print(error, file=sys.stderr)
raise SystemExit(bool(errors))
