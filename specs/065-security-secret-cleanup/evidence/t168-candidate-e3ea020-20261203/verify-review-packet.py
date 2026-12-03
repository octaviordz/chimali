#!/usr/bin/env python3
"""Fail-closed integrity check for the T168 e3ea020 reviewer packet."""

from __future__ import annotations

import csv
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET


PACKET = pathlib.Path(__file__).resolve().parent
ROOT = PACKET.parents[3]
CANDIDATE = "e3ea020ad9e2610af0a0d21e9754615f0ec18751"
TREE = "53b4aa7e157181780fe75cd285e9dd16c8838448"
EXPECTED_REMOVED = {
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessor.kt",
    "feature/fido2/src/macrobenchmark/kotlin/com/chimali/fido2/performance/CredentialListScrollBenchmark.kt",
}
REVIEW_FIELDS = (
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_disposition",
    "reviewer_rationale",
)
NEW_USAGE = "U-APP-DIAGNOSTIC-VAULT-R8-001"
NEW_PATH = "app/proguard-rules-diagnostic-vault.pro"
RUN_ID = "67bfde68-3c5e-452c-a589-81780c0183b6"
TARGET_COMMIT = "f1fd56baf8641cea99edc7fafa8725fdda21044c"
BASELINE_RUN_ID = "5826020c-430c-4dc2-82cd-3bee8014a5ae"
BASELINE_DIGEST = "23a671910c4587f303ee542f4e8cfae3458521feaf89d715ba5f0b26f19e253f"
BASELINE_TARGET_TREE = "3a41f6da4b81d7d16e3d90afad6f1b0c9d881487"
BASELINE_TESTED_COMMIT = "7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6"
BASELINE_TESTED_TREE = "8830363360905650fdf8206b1e5f30a6b8a4d62c"
TARGET_INVENTORY_DIGEST = "9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c"
TARGET_COUNTERS_DIGEST = "10a2d3fb2fe0b33f997a19d0b22af5af9986c6c81731b9169c3118cafcdc12b7"
CLIPBOARD_DIR = "clipboard-process-termination-api29-api35-20261203"
CLIPBOARD_RUNS = {
    "e3-api29-scheduled-attempt-20261203": ("scheduled-attempt", "api29", "absent", None, "Verified", "Observed", "marker-not-present-at-observation"),
    "e3-api35-scheduled-attempt-20261203": ("scheduled-attempt", "api35", "absent", None, "Verified", "Observed", "marker-not-present-at-observation"),
    "e3-api29-process-term-20261203": ("process-termination", "api29", "marker-match", True, "Verified", "NoTerminalOutcomeObserved", "verified-absent-after-clear-request"),
    "e3-api35-process-term-20261203": ("process-termination", "api35", "marker-match", True, "Verified", "NoTerminalOutcomeObserved", "verified-absent-after-clear-request"),
    "e3-api29-process-death-20261203": ("process-death", "api29", "marker-match", True, "unavailable", "NoTerminalOutcomeObserved", "verified-absent-after-clear-request"),
    "e3-api35-process-death-20261203": ("process-death", "api35", "marker-match", True, "unavailable", "NoTerminalOutcomeObserved", "verified-absent-after-clear-request"),
}
CLIPBOARD_SOURCE_HASHES = {
    "app/src/clipboardAudit/java/com/chimali/security/ClipboardTargetCopyActivity.kt": "069d80cabe960d3d7c5db795bfd74e4138291169eb0231899c562ddb25d0ee66",
    "tools/security/run-clipboard-observation.ps1": "d3efa0c05e04939345a75bafa17f566cd6e3de8be5716b44d9a3c2ba91187252",
}
REVIEW_RESPONSE = "t168-independent-review-response-completed.csv"
REVIEW_DISPOSITION = "t168-independent-review-disposition.md"
REVIEW_FINDINGS = "t168-independent-security-review-findings.md"
REVIEW_MANIFEST = "t168-independent-review-final-SHA256SUMS.txt"
REVIEW_SUPPLEMENT_FILES = {REVIEW_RESPONSE, REVIEW_DISPOSITION, REVIEW_FINDINGS, REVIEW_MANIFEST}
REVIEW_MANIFEST_FILES = {
    "independent-review-packet.md",
    REVIEW_RESPONSE,
    REVIEW_DISPOSITION,
    REVIEW_FINDINGS,
}


def validate_coverage_records(
    capture: dict,
    decision: dict,
    resolution: dict,
    removal_proof: dict,
    manifest_digest: str,
) -> list[str]:
    """Validate that the exact candidate capture and comparison are bound together."""
    errors: list[str] = []
    git_identity = capture.get("git", {})
    if capture.get("run_id") != RUN_ID or capture.get("purpose") != "Candidate":
        errors.append("candidate coverage run identity or purpose mismatch")
    if git_identity.get("source_commit") != CANDIDATE or git_identity.get("source_tree") != TREE:
        errors.append("candidate coverage source identity mismatch")
    if git_identity.get("target_commit") != TARGET_COMMIT:
        errors.append("candidate coverage target identity mismatch")
    capture_decisions = capture.get("decisions", {})
    if capture_decisions.get("collection") != "Complete" or capture_decisions.get("tests") != "Passed":
        errors.append("candidate coverage collection or test result is not passing")
    suites = capture.get("suites", [])
    if len(suites) != 303 or sum(int(suite.get("tests", 0)) for suite in suites) != 1936:
        errors.append("candidate coverage suite or test count mismatch")
    if any(int(suite.get("failures", 0)) or int(suite.get("errors", 0)) for suite in suites):
        errors.append("candidate coverage contains failed or errored tests")
    if any(int(suite.get("skipped", 0)) and suite.get("required") is True for suite in suites):
        errors.append("a required candidate coverage suite contains skipped tests")

    if decision.get("run_id") != RUN_ID or decision.get("manifest_digest") != manifest_digest:
        errors.append("canonical decision is not bound to the candidate manifest")
    if decision.get("decision_type") != "TransformedTargetComparisonOnly":
        errors.append("canonical decision is not explicitly comparison-only")
    decision_states = decision.get("decisions", {})
    expected_states = {
        "collection": "Complete",
        "tests": "Passed",
        "floors": "Passed",
        "comparison_compatibility": "Compatible",
        "regression": "Passed",
        "integration": "Unverified",
        "publication": "Pending",
    }
    for name, expected in expected_states.items():
        if decision_states.get(name) != expected:
            errors.append(f"canonical decision state mismatch: {name}")
    if decision.get("comparison_result") != "Passed" or decision.get("comparison_only") is not True:
        errors.append("canonical comparison result or comparison-only flag mismatch")
    if decision.get("promotion_eligible") is not False or decision.get("overall_passed") is not False:
        errors.append("comparison-only decision incorrectly permits promotion or overall acceptance")
    repository = decision.get("repository", {})
    if repository.get("InstructionPercent") != "68.288" or repository.get("Passed") is not True:
        errors.append("repository aggregate result mismatch")

    if resolution.get("run_id") != BASELINE_RUN_ID or resolution.get("target_commit") != TARGET_COMMIT:
        errors.append("accepted baseline resolution identity mismatch")
    if resolution.get("bundle_digest") != BASELINE_DIGEST:
        errors.append("accepted baseline bundle digest mismatch")
    if resolution.get("provenance") != "TransformedTargetComparison" or resolution.get("comparison_only") is not True:
        errors.append("accepted baseline is not marked transformed-target comparison-only")

    if removal_proof.get("candidate_commit") != CANDIDATE or removal_proof.get("candidate_tree") != TREE:
        errors.append("removed-module proof candidate identity mismatch")
    if removal_proof.get("target_original_commit") != TARGET_COMMIT:
        errors.append("removed-module proof target identity mismatch")
    removals = removal_proof.get("removed_modules", [])
    if len(removals) != 1 or removals[0].get("module_path") != ":core:bluetooth" or removals[0].get("disposition") != "RemovedFromCandidate":
        errors.append("removed-module proof disposition mismatch")

    return errors


def validate_removed_module_binding(
    proof: dict,
    baseline_index: dict,
    baseline_manifest: dict,
    inventory_digest: str,
    counters_digest: str,
) -> list[str]:
    """Require a deleted-module claim to match the published target artifacts."""
    errors: list[str] = []
    target = baseline_index
    tested = baseline_manifest.get("git", {})
    transform = tested.get("target_transform", {})
    if (
        target.get("provenance") != "TransformedTargetComparison"
        or target.get("run_id") != BASELINE_RUN_ID
        or target.get("bundle_digest") != BASELINE_DIGEST
        or target.get("target_commit") != TARGET_COMMIT
        or target.get("target_tree") != BASELINE_TARGET_TREE
        or target.get("tested_commit") != BASELINE_TESTED_COMMIT
        or target.get("tested_tree") != BASELINE_TESTED_TREE
    ):
        errors.append("published transformed-target index identity mismatch")
    if (
        baseline_manifest.get("run_id") != BASELINE_RUN_ID
        or baseline_manifest.get("purpose") != "Comparison"
        or tested.get("original_target_commit") != TARGET_COMMIT
        or tested.get("original_target_tree") != BASELINE_TARGET_TREE
        or tested.get("source_commit") != BASELINE_TESTED_COMMIT
        or tested.get("source_tree") != BASELINE_TESTED_TREE
        or baseline_manifest.get("toolchain", {}).get("android_gradle_plugin") != "9.5.1"
        or transform.get("tested_commit") != BASELINE_TESTED_COMMIT
        or transform.get("tested_tree") != BASELINE_TESTED_TREE
    ):
        errors.append("published transformed-target manifest identity mismatch")
    if inventory_digest != TARGET_INVENTORY_DIGEST or counters_digest != TARGET_COUNTERS_DIGEST:
        errors.append("published target inventory or counters digest mismatch")
    if (
        proof.get("target_original_commit") != TARGET_COMMIT
        or proof.get("target_original_tree") != BASELINE_TARGET_TREE
        or proof.get("target_tested_commit") != BASELINE_TESTED_COMMIT
        or proof.get("target_tested_tree") != BASELINE_TESTED_TREE
        or proof.get("target_inventory_digest") != inventory_digest
        or proof.get("target_counters_digest") != counters_digest
    ):
        errors.append("removed-module proof is not bound to the published target artifacts")
    if proof.get("candidate_commit") != CANDIDATE or proof.get("candidate_tree") != TREE:
        errors.append("removed-module proof candidate identity mismatch")
    removals = proof.get("removed_modules", [])
    if len(removals) != 1 or removals[0].get("module_path") != ":core:bluetooth" or removals[0].get("disposition") != "RemovedFromCandidate":
        errors.append("removed-module proof disposition mismatch")
    return errors


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(ROOT), *args], stderr=subprocess.DEVNULL)


def fail(message: str) -> None:
    raise ValueError(message)


def validate_heap_manifest(manifest: dict, heap_dir: pathlib.Path) -> list[str]:
    """Validate exact-candidate heap provenance and sanitized report bindings."""
    errors: list[str] = []
    if manifest.get("schema") != "chimali.t168.candidate-heap-evidence.v1":
        errors.append("heap evidence schema mismatch")
    candidate = manifest.get("candidate", {})
    if candidate.get("commit") != CANDIDATE or candidate.get("tree") != TREE:
        errors.append("heap evidence candidate identity mismatch")

    capture = manifest.get("capture", {})
    runs = manifest.get("runs", [])
    expected_methods = {
        "api29": {
            "activityDisposalClearsSyntheticMnemonicOwnerWithoutRetainingLifecycleObjects",
            "credentialManagementDisposalClearsSyntheticPasskeyIdentityOwners",
            "vaultRepositoryDeleteClearsSyntheticReturnedStateOwners",
            "vaultDetailDisposalClearsSyntheticNoteAndStoredItemOwners",
            "vaultPasswordAndCardDisposalClearsSyntheticPayloadOwners",
        },
        "api35": {
            "activityDisposalClearsSyntheticMnemonicOwnerWithoutRetainingLifecycleObjects",
            "credentialManagementDisposalClearsSyntheticPasskeyIdentityOwners",
            "vaultRepositoryDeleteClearsSyntheticReturnedStateOwners",
            "vaultDetailDisposalClearsSyntheticNoteAndStoredItemOwners",
            "vaultPasswordAndCardDisposalClearsSyntheticPayloadOwners",
        },
    }
    seen: dict[str, set[str]] = {"api29": set(), "api35": set()}
    checkpoint_count = 0
    outputs: set[str] = set()
    for run in runs:
        device = run.get("device", {})
        api = str(device.get("apiLevel", ""))
        tag = "api29" if api == "29" else "api35" if api == "35" else ""
        method = str(run.get("testMethod", "")).split("#")[-1]
        if not tag or method not in expected_methods.get(tag, set()):
            errors.append(f"unexpected heap run device or test: {run.get('runId')}")
        elif method in seen[tag]:
            errors.append(f"duplicate heap cohort: {tag}/{method}")
        else:
            seen[tag].add(method)
        if run.get("instrumentationExitCode") != 0 or run.get("instrumentationResult") != "OK (1 test)":
            errors.append(f"heap instrumentation did not pass: {run.get('runId')}")
        if run.get("cleanupErrors") != 0:
            errors.append(f"heap collector cleanup failed: {run.get('runId')}")
        if not re.fullmatch(r"[0-9a-f]{64}", str(run.get("markerDictionarySha256", ""))):
            errors.append(f"heap marker dictionary digest missing: {run.get('runId')}")
        for stage in run.get("checkpoints", []):
            checkpoint_count += 1
            hprof = str(stage.get("hprofFile", ""))
            output = str(stage.get("inspectorOutput", ""))
            if not hprof.endswith(".hprof") or pathlib.PurePath(hprof).name != hprof:
                errors.append(f"invalid raw HPROF path in manifest: {hprof}")
            if pathlib.PurePosixPath(output).name != output or output in outputs:
                errors.append(f"invalid or duplicate sanitized heap output path: {output}")
            outputs.add(output)
            if not re.fullmatch(r"[0-9a-f]{64}", str(stage.get("hprofSha256", ""))) or int(stage.get("hprofBytes", 0)) <= 0:
                errors.append(f"raw HPROF digest or size missing: {hprof}")
            if stage.get("markerDictionarySha256") != run.get("markerDictionarySha256"):
                errors.append(f"marker dictionary binding mismatch: {hprof}")
            if not re.fullmatch(r"[0-9a-f]{64}", str(stage.get("inspectorOutputSha256", ""))):
                errors.append(f"sanitized output digest missing: {output}")
            else:
                output_path = heap_dir / output
                if not output_path.is_file() or hashlib.sha256(output_path.read_bytes()).hexdigest() != stage.get("inspectorOutputSha256"):
                    errors.append(f"sanitized heap output digest mismatch: {output}")

    if len(runs) != 10 or any(seen[tag] != expected_methods[tag] for tag in expected_methods):
        errors.append("heap evidence must contain the five expected cohorts on API 29 and API 35")
    if checkpoint_count != 40 or capture.get("runCount") != 10 or capture.get("checkpointCount") != 40:
        errors.append("heap evidence run or checkpoint count mismatch")
    if capture.get("instrumentationPasses") != 10 or capture.get("instrumentationFailures") != 0 or capture.get("cleanupErrors") != 0:
        errors.append("heap evidence pass or cleanup totals mismatch")
    if capture.get("rawHprofFilesAreNotIncludedInGit") is not True:
        errors.append("raw heap artifacts must remain outside Git")
    if len(outputs) != 40 or {p.name for p in heap_dir.glob("*.heap-analysis.txt")} != outputs:
        errors.append("sanitized heap output file set mismatch")
    if list(heap_dir.glob("*.hprof")) or list(heap_dir.glob("*expected-markers*")):
        errors.append("raw heap or marker dictionary was copied into the review packet")

    cleanup = manifest.get("postCaptureCleanup", {})
    packages = set(cleanup.get("isolatedPackages", []))
    devices = cleanup.get("devices", [])
    if packages != {"com.chimali.heapaudit", "com.chimali.heapaudit.test"} or len(devices) != 2 or any(
        device.get("uninstalled") is not True or device.get("absenceVerified") is not True for device in devices
    ):
        errors.append("isolated heap audit package cleanup is not verified on both devices")
    return errors


def validate_heap_row_map(
    map_rows: list[dict], review_rows: list[dict], manifest: dict
) -> list[str]:
    """Keep the author navigation aid bound to current source rows and runs."""
    errors: list[str] = []
    if len(map_rows) != 15 or len({row.get("usage_id") for row in map_rows}) != 15:
        errors.append("heap author row map count or usage IDs are invalid")
    review_by_id = {row.get("usage_id"): row for row in review_rows}
    run_ids = {run.get("runId") for run in manifest.get("runs", [])}
    for row in map_rows:
        usage_id = row.get("usage_id", "")
        source_row = review_by_id.get(usage_id)
        if row.get("candidate_commit") != CANDIDATE or row.get("candidate_tree") != TREE:
            errors.append(f"heap author row map candidate identity mismatch: {usage_id}")
        if not source_row or any(
            row.get(field) != source_row.get(field)
            for field in ("candidate_source_path", "candidate_source_sha256")
        ):
            errors.append(f"heap author row map source binding mismatch: {usage_id}")
        ids = [value.strip() for value in row.get("candidate_heap_run_ids", "").split(";") if value.strip()]
        if not ids or any(run_id not in run_ids for run_id in ids):
            errors.append(f"heap author row map run binding mismatch: {usage_id}")
        if row.get("reviewer_disposition") != "Not provided; independent reviewer decides":
            errors.append(f"heap author row map contains a reviewer disposition: {usage_id}")
    return errors


def validate_heap_row_map_binding(binding: dict, filename: str, data: bytes, row_count: int) -> list[str]:
    if (
        binding.get("file") != filename
        or binding.get("rows") != row_count
        or binding.get("sha256") != hashlib.sha256(data).hexdigest()
    ):
        return ["heap author row map manifest binding mismatch"]
    return []


def validate_clipboard_manifest(
    manifest: dict,
    clipboard_dir: pathlib.Path,
    candidate_sources: dict[str, bytes] | None = None,
) -> list[str]:
    """Validate exact-e3 synthetic clipboard receipts and post-capture cleanup."""
    errors: list[str] = []
    if manifest.get("schema") != "chimali.t168.candidate-clipboard-evidence.v1":
        errors.append("clipboard evidence schema mismatch")
    candidate = manifest.get("candidate", {})
    if candidate.get("commit") != CANDIDATE or candidate.get("tree") != TREE:
        errors.append("clipboard evidence candidate identity mismatch")
    capture = manifest.get("capture", {})
    if capture.get("syntheticOnly") is not True or capture.get("clipboardTextIncluded") is not False:
        errors.append("clipboard evidence must be synthetic and omit clipboard text")
    sources = {item.get("path"): item.get("sha256") for item in capture.get("sourceBindings", [])}
    if sources != CLIPBOARD_SOURCE_HASHES:
        errors.append("clipboard evidence source binding mismatch")
    if candidate_sources is not None:
        for path, expected in CLIPBOARD_SOURCE_HASHES.items():
            source = candidate_sources.get(path)
            if source is None or hashlib.sha256(source).hexdigest() != expected:
                errors.append(f"clipboard evidence does not match frozen candidate source: {path}")

    artifacts = {item.get("name"): item for item in capture.get("builtArtifacts", [])}
    expected_artifacts = {
        "clipboardAudit target APK": "57fe86767436afa834f23a7e2476e0796cffdf8c522b832d635a147cc7cf8511",
        "clipboardAudit observer test APK": "d3a257e03234045518bbcefb4b72355ca81629208fe7f2bee2c3d3891932af3",
    }
    if set(artifacts) != set(expected_artifacts) or any(
        artifacts[name].get("sha256") != digest or artifacts[name].get("includedInPacket") is not False
        for name, digest in expected_artifacts.items()
    ):
        errors.append("clipboard evidence built APK identity mismatch")

    runs = capture.get("runs", [])
    by_id = {run.get("runId"): run for run in runs}
    if len(runs) != 6 or set(by_id) != set(CLIPBOARD_RUNS):
        errors.append("clipboard evidence run set mismatch")
    expected_files: set[str] = set()
    for run_id, (case, api, classification, sensitive, timing, terminal, cleanup_status) in CLIPBOARD_RUNS.items():
        run = by_id.get(run_id)
        if not run:
            continue
        device = run.get("device", {})
        expected_api = 29 if api == "api29" else 35
        expected_serial = "2ac6876" if api == "api29" else "emulator-5554"
        if run.get("case") != case or device.get("apiLevel") != expected_api or device.get("adbSerial") != expected_serial:
            errors.append(f"clipboard evidence device/case mismatch: {run_id}")
        receipt = run.get("receipt", "")
        if pathlib.PurePosixPath(receipt).name != receipt.split("/")[-1] or ".." in pathlib.PurePosixPath(receipt).parts:
            errors.append(f"invalid clipboard receipt path: {run_id}")
            continue
        expected_files.add(receipt)
        path = clipboard_dir / pathlib.PurePosixPath(receipt)
        try:
            data = path.read_bytes()
            record = json.loads(data)
        except (OSError, json.JSONDecodeError):
            errors.append(f"clipboard receipt missing or invalid: {run_id}")
            continue
        if hashlib.sha256(data).hexdigest() != run.get("receiptSha256"):
            errors.append(f"clipboard receipt digest mismatch: {run_id}")
        observation = record.get("observation", {})
        if (
            record.get("runId") != run_id
            or record.get("case") != case
            or record.get("status") != run.get("expectedStatus")
            or observation.get("classification") != classification
            or observation.get("sensitiveFlag") != sensitive
            or record.get("timingVerification") != timing
            or record.get("terminalOutcomeStatus") != terminal
            or record.get("syntheticMarkerCleanupStatus") != cleanup_status
            or record.get("cleanupSucceeded") is not True
            or record.get("behaviorFailure") is not False
            or record.get("observationFailure") not in (None, False)
        ):
            errors.append(f"clipboard receipt outcome mismatch: {run_id}")
        if case == "process-termination" and (
            record.get("targetTerminationMethod") != "AmKillBackgroundProcess"
            or record.get("targetProcessKilled") is not True
            or record.get("targetBackgroundConfirmed") is not True
            or record.get("waitPastScheduledDeadline") is not True
            or record.get("scheduledDeadlineObserved") is not True
        ):
            errors.append(f"clipboard post-deadline process-termination proof mismatch: {run_id}")
        if case == "process-death" and record.get("targetForceStopped") is not True:
            errors.append(f"clipboard force-stop proof mismatch: {run_id}")

    actual_receipts = {
        path.relative_to(clipboard_dir).as_posix()
        for path in clipboard_dir.rglob("*.json")
        if path.name != "clipboard-evidence-manifest.json"
    }
    if actual_receipts != expected_files:
        errors.append("clipboard evidence receipt file set mismatch")

    cleanup = capture.get("postCaptureCleanup", {})
    if (
        set(cleanup.get("devices", [])) != {"2ac6876", "emulator-5554"}
        or set(cleanup.get("packages", [])) != {"com.chimali.clipboardaudit", "com.chimali.clipboardaudit.test"}
        or cleanup.get("allPackagesUninstalled") is not True
        or cleanup.get("allPackageAbsenceChecksPassed") is not True
    ):
        errors.append("clipboard audit package cleanup is not verified on both devices")
    return errors


def validate_independent_review_rows(
    review_rows: list[dict],
    packet_rows: list[dict],
    disposition_text: str,
    findings_text: str,
    packet_digest: str,
) -> list[str]:
    """Validate a separate reviewer-owned CSV without changing the author template."""
    errors: list[str] = []
    if len(review_rows) != 348 or len({row.get("usage_id") for row in review_rows}) != 348:
        errors.append("independent review response row count or usage IDs are invalid")
    if [row.get("usage_id") for row in review_rows] != [row.get("usage_id") for row in packet_rows]:
        errors.append("independent review response usage IDs or order differ from the packet")
    for field in REVIEW_FIELDS:
        if any(not (row.get(field) or "").strip() for row in review_rows):
            errors.append(f"independent review response contains blank field: {field}")
    for reviewer_row, packet_row in zip(review_rows, packet_rows):
        if any(
            reviewer_row.get(key) != packet_row.get(key)
            for key in packet_row
            if key not in REVIEW_FIELDS
        ):
            errors.append(f"independent reviewer changed packet-owned row data: {packet_row.get('usage_id')}")
            break

    dispositions = [row.get("reviewer_disposition", "") for row in review_rows]
    accepted = {row.get("usage_id") for row in review_rows if row.get("reviewer_disposition") == "Accepted with limitations"}
    unresolved = sum(value == "Unresolved" for value in dispositions)
    if len(accepted) != 16 or unresolved != 332 or set(dispositions) != {"Accepted with limitations", "Unresolved"}:
        errors.append("independent review disposition tally mismatch")

    accepted_section = ""
    if "## Accepted Limitations (16 Rows)" in disposition_text:
        accepted_section = disposition_text.split("## Accepted Limitations (16 Rows)", 1)[1].split("## Blocking Gaps", 1)[0]
    recorded_accepted = set(re.findall(r"`(U-[A-Z0-9-]+)`", accepted_section))
    if recorded_accepted != accepted:
        errors.append("independent review accepted-row list does not match completed response")

    identity_terms = (CANDIDATE, TREE, packet_digest)
    if any(term not in disposition_text for term in identity_terms):
        errors.append("independent review disposition is not bound to candidate and reviewed packet")
    if any(term not in findings_text for term in (CANDIDATE, TREE)):
        errors.append("independent review findings are not bound to candidate")
    if "Pending — Not approved for integration or release" not in disposition_text:
        errors.append("independent review disposition incorrectly implies integration/release approval")
    if "Pending" not in findings_text:
        errors.append("independent review findings disposition is missing")
    return errors


def validate_independent_review_manifest(review_dir: pathlib.Path) -> list[str]:
    """Verify reviewer-owned addendum hashes, including the packet reviewed."""
    errors: list[str] = []
    manifest_path = review_dir / REVIEW_MANIFEST
    try:
        entries: dict[str, str] = {}
        for line in manifest_path.read_text(encoding="ascii").splitlines():
            digest, relative = line.split("  ", 1)
            if relative in entries:
                errors.append(f"duplicate independent review manifest path: {relative}")
            entries[relative] = digest
        if set(entries) != REVIEW_MANIFEST_FILES:
            errors.append("independent review manifest file set mismatch")
        for relative, digest in entries.items():
            path = review_dir / pathlib.PurePosixPath(relative)
            if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
                errors.append(f"independent review artifact hash mismatch: {relative}")
    except (OSError, ValueError) as exc:
        errors.append(f"independent review hash manifest unreadable: {exc}")
    return errors


def main() -> int:
    errors: list[str] = []
    resolved = git("rev-parse", CANDIDATE).decode().strip()
    tree = git("rev-parse", f"{CANDIDATE}^{{tree}}").decode().strip()
    if resolved != CANDIDATE or tree != TREE:
        errors.append(f"candidate identity mismatch: {resolved}/{tree}")

    inventory_path = PACKET / "t168-candidate-source-inventory-e3ea020.json"
    inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
    if inventory.get("commit") != CANDIDATE or inventory.get("tree") != TREE:
        errors.append("source inventory candidate identity mismatch")
    if len(inventory.get("files", [])) != 732 or len(inventory.get("usages", [])) != 638:
        errors.append("source inventory count mismatch")

    blob_cache: dict[str, bytes | None] = {}

    def candidate_blob(path: str) -> bytes | None:
        if path not in blob_cache:
            try:
                blob_cache[path] = git("show", f"{CANDIDATE}:{path}")
            except subprocess.CalledProcessError:
                blob_cache[path] = None
        return blob_cache[path]

    for item in inventory.get("files", []):
        data = candidate_blob(item["path"])
        if data is None or hashlib.sha256(data).hexdigest() != item.get("sha256"):
            errors.append(f"inventory source hash mismatch: {item['path']}")

    csv_path = PACKET / "t168-independent-review-response-template.csv"
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 348 or len({row["usage_id"] for row in rows}) != 348:
        errors.append("review template count or usage IDs are invalid")
    removed: set[str] = set()
    for row in rows:
        data = candidate_blob(row["candidate_source_path"])
        if data is None:
            removed.add(row["candidate_source_path"])
            if row["candidate_source_sha256"]:
                errors.append(f"removed source has a nonblank candidate hash: {row['usage_id']}")
        elif hashlib.sha256(data).hexdigest() != row["candidate_source_sha256"]:
            errors.append(f"review source hash mismatch: {row['usage_id']}")
        if any(row.get(field, "").strip() for field in REVIEW_FIELDS):
            errors.append(f"reviewer field unexpectedly populated: {row['usage_id']}")
    if removed != EXPECTED_REMOVED:
        errors.append(f"unexpected removed-source set: {sorted(removed)}")

    new_row = next((row for row in rows if row["usage_id"] == NEW_USAGE), None)
    if new_row is None or new_row["candidate_source_path"] != NEW_PATH:
        errors.append("candidate-only diagnostic R8 row is missing")
    elif new_row["candidate_source_sha256"] != hashlib.sha256(candidate_blob(NEW_PATH) or b"").hexdigest():
        errors.append("candidate-only diagnostic R8 source hash mismatch")

    summary = json.loads((PACKET / "crosswalk-summary.json").read_text(encoding="utf-8"))
    if summary.get("candidate_commit") != CANDIDATE or summary.get("candidate_tree") != TREE:
        errors.append("crosswalk summary identity mismatch")
    if summary.get("rows") != 348 or summary.get("source_removed") != 2 or summary.get("source_added") != 1:
        errors.append("crosswalk summary counts mismatch")

    expected_reports = {
        "diagnosticrelease-vault-wiring-20261203/mi-a2-api29-results.xml",
        "diagnosticrelease-vault-wiring-20261203/api35-atd-results.xml",
    }
    for relative in expected_reports:
        xml_path = PACKET / relative
        try:
            root = ET.parse(xml_path).getroot()
            if (root.attrib.get("tests"), root.attrib.get("failures"), root.attrib.get("errors"), root.attrib.get("skipped")) != (
                "5",
                "0",
                "0",
                "0",
            ):
                errors.append(f"test result counts mismatch: {relative}")
        except (OSError, ET.ParseError) as exc:
            errors.append(f"test report unreadable: {relative}: {exc}")

    run_dir = PACKET / "candidate-run" / RUN_ID
    capture_path = run_dir / "manifest.json"
    decision_path = PACKET / "canonical-comparison" / "decision.json"
    resolution_path = PACKET / "canonical-comparison" / "accepted-baseline-resolution.json"
    removal_proof_path = run_dir / "removed-module-proof.json"
    try:
        capture = json.loads(capture_path.read_text(encoding="utf-8"))
        decision = json.loads(decision_path.read_text(encoding="utf-8"))
        resolution = json.loads(resolution_path.read_text(encoding="utf-8"))
        removal_proof = json.loads(removal_proof_path.read_text(encoding="utf-8"))
        manifest_digest = hashlib.sha256(capture_path.read_bytes()).hexdigest()
        errors.extend(validate_coverage_records(capture, decision, resolution, removal_proof, manifest_digest))
        published_root = ROOT / "specs/065-security-secret-cleanup/evidence/t162-retained-candidate-54e341fc-20261201/published-baseline"
        baseline_index = json.loads((published_root / "baselines/current.json").read_text(encoding="utf-8"))
        bundle_relative = pathlib.PurePosixPath(baseline_index["bundle_path"])
        if bundle_relative.is_absolute() or ".." in bundle_relative.parts:
            errors.append("published target bundle path escapes its evidence root")
        else:
            baseline_bundle = published_root.joinpath(*bundle_relative.parts).resolve()
            if not baseline_bundle.is_relative_to(published_root.resolve()):
                errors.append("published target bundle path escapes its evidence root")
            else:
                baseline_manifest = json.loads((baseline_bundle / "manifest.json").read_text(encoding="utf-8"))
                inventory_path = baseline_bundle / "inventory.json"
                counters_path = baseline_bundle / "counters.json"
                inventory_digest = hashlib.sha256(inventory_path.read_bytes()).hexdigest()
                counters_digest = hashlib.sha256(counters_path.read_bytes()).hexdigest()
                errors.extend(
                    validate_removed_module_binding(
                        removal_proof,
                        baseline_index,
                        baseline_manifest,
                        inventory_digest,
                        counters_digest,
                    )
                )
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"candidate coverage evidence unreadable: {exc}")

    coverage_summary = summary.get("candidate_coverage", {})
    if (
        coverage_summary.get("run_id") != RUN_ID
        or coverage_summary.get("decision") != "Passed"
        or coverage_summary.get("comparison_only") is not True
        or coverage_summary.get("promotion_eligible") is not False
    ):
        errors.append("crosswalk summary candidate coverage disposition mismatch")

    heap_manifest_path = PACKET / "heap-api29-api35-20261203" / "heap-evidence-manifest.json"
    try:
        heap_manifest = json.loads(heap_manifest_path.read_text(encoding="utf-8"))
        errors.extend(validate_heap_manifest(heap_manifest, heap_manifest_path.parent))
        row_map_path = heap_manifest_path.parent / "heap-evidence-row-map.csv"
        with row_map_path.open(encoding="utf-8-sig", newline="") as stream:
            row_map = list(csv.DictReader(stream))
        row_map_binding = heap_manifest.get("authorNavigationAid", {})
        errors.extend(
            validate_heap_row_map_binding(
                row_map_binding, row_map_path.name, row_map_path.read_bytes(), len(row_map)
            )
        )
        errors.extend(validate_heap_row_map(row_map, rows, heap_manifest))
        for key, candidate_path in (
            ("androidTestSource", "app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt"),
            ("captureScript", "tools/security/run-heap-capture.ps1"),
        ):
            fact = heap_manifest.get("deviceBuild", {}).get(key, {})
            source = candidate_blob(candidate_path)
            if source is None or hashlib.sha256(source).hexdigest() != fact.get("sha256"):
                errors.append(f"heap evidence candidate source binding mismatch: {candidate_path}")
        inspector_source = candidate_blob("tools/security/HeapMarkerInspector.java")
        if inspector_source is None or hashlib.sha256(inspector_source).hexdigest() != heap_manifest.get("analysisTool", {}).get("source", {}).get("sha256"):
            errors.append("heap evidence inspector source binding mismatch")
        if not heap_manifest.get("analysisTool", {}).get("compiledClass", {}).get("sha256"):
            errors.append("heap evidence compiled inspector identity is missing")
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"candidate heap evidence unreadable: {exc}")
    heap_summary = coverage_summary.get("heap_evidence", {})
    if (
        heap_summary.get("path") != "heap-api29-api35-20261203/README.md"
        or heap_summary.get("runs") != 10
        or heap_summary.get("checkpoints") != 40
        or heap_summary.get("row_map_rows") != 15
        or heap_summary.get("promotion_eligible") is not False
    ):
        errors.append("crosswalk summary candidate heap disposition mismatch")

    clipboard_dir = PACKET / CLIPBOARD_DIR
    try:
        clipboard_manifest = json.loads((clipboard_dir / "clipboard-evidence-manifest.json").read_text(encoding="utf-8"))
        candidate_sources = {path: candidate_blob(path) for path in CLIPBOARD_SOURCE_HASHES}
        errors.extend(validate_clipboard_manifest(clipboard_manifest, clipboard_dir, candidate_sources))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"candidate clipboard evidence unreadable: {exc}")
    clipboard_summary = coverage_summary.get("clipboard_evidence", {})
    if (
        clipboard_summary.get("path") != f"{CLIPBOARD_DIR}/README.md"
        or clipboard_summary.get("runs") != 6
        or clipboard_summary.get("scheduled_attempts_passed") != 2
        or clipboard_summary.get("ordinary_process_termination_observed") != 2
        or clipboard_summary.get("force_stop_unverified") != 2
        or clipboard_summary.get("promotion_eligible") is not False
    ):
        errors.append("crosswalk summary candidate clipboard disposition mismatch")

    review_present = {name for name in REVIEW_SUPPLEMENT_FILES if (PACKET / name).is_file()}
    review_summary = "review=not-yet-recorded"
    if review_present:
        if review_present != REVIEW_SUPPLEMENT_FILES:
            errors.append("independent review supplement is incomplete")
        else:
            errors.extend(validate_independent_review_manifest(PACKET))
            try:
                response_path = PACKET / REVIEW_RESPONSE
                with response_path.open(encoding="utf-8-sig", newline="") as stream:
                    review_rows = list(csv.DictReader(stream))
                disposition_text = (PACKET / REVIEW_DISPOSITION).read_text(encoding="utf-8")
                findings_text = (PACKET / REVIEW_FINDINGS).read_text(encoding="utf-8")
                packet_digest = hashlib.sha256((PACKET / "independent-review-packet.md").read_bytes()).hexdigest()
                errors.extend(
                    validate_independent_review_rows(
                        review_rows, rows, disposition_text, findings_text, packet_digest
                    )
                )
                accepted_count = sum(row.get("reviewer_disposition") == "Accepted with limitations" for row in review_rows)
                unresolved_count = sum(row.get("reviewer_disposition") == "Unresolved" for row in review_rows)
                review_summary = f"review_rows={len(review_rows)} accepted_limited={accepted_count} unresolved={unresolved_count}"
            except (OSError, UnicodeError, csv.Error) as exc:
                errors.append(f"independent review response unreadable: {exc}")

    manifest = PACKET / "SHA256SUMS.txt"
    listed: set[str] = set()
    for line in manifest.read_text(encoding="ascii").splitlines():
        digest, relative = line.split("  ", 1)
        listed.add(relative)
        path = PACKET / pathlib.PurePosixPath(relative)
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            errors.append(f"packet manifest mismatch: {relative}")
    actual = {
        path.relative_to(PACKET).as_posix()
        for path in PACKET.rglob("*")
        if path.is_file()
        and path != manifest
        and path.name not in REVIEW_SUPPLEMENT_FILES
        and "__pycache__" not in path.relative_to(PACKET).parts
    }
    if actual != listed:
        errors.append(f"packet manifest file set mismatch: missing={sorted(actual-listed)} extra={sorted(listed-actual)}")

    if errors:
        print("ERRORS:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(
        f"candidate={CANDIDATE} tree={TREE} inventory=732 files/638 usages "
        f"review_rows=348 removed_paths=2 reviewer_fields=blank diagnostic_reports=2 "
        f"coverage_run={RUN_ID} heap_runs=10 heap_checkpoints=40 heap_map_rows=15 comparison=Passed "
        f"clipboard_runs=6 {review_summary} comparison_only=true manifest_entries={len(listed)} errors=0"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, KeyError, json.JSONDecodeError, subprocess.CalledProcessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)

