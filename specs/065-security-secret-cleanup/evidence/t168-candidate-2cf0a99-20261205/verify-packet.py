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
print(
    f"candidate={COMMIT} tree={TREE} run={RUN_ID} reviewer_rows={len(rows)} "
    f"source_files={len(inventory.get('files', []))} usages={len(inventory.get('usages', []))} "
    f"packet_files={len(actual)} errors={len(errors)}"
)
for error in errors:
    print(error, file=sys.stderr)
raise SystemExit(bool(errors))
