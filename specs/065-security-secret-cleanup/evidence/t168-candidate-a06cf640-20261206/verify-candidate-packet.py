#!/usr/bin/env python3
"""Fail-closed checks for the T168 candidate packet and exact run evidence."""
import csv
import hashlib
import json
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET

PACKET = pathlib.Path(__file__).resolve().parent
COMMIT = "a06cf6400fae57c991cbf2a4be97ded66fce269f"
TREE = "aeed8e59a53375f9da513773564584bb4ac2cd26"
RUN_ID = "4fb9a9c4-3022-42bf-a643-c39ee818afc4"
TARGET = "f1fd56baf8641cea99edc7fafa8725fdda21044c"
TARGET_RUN = "5826020c-430c-4dc2-82cd-3bee8014a5ae"
REVIEW_FIELDS = (
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_disposition",
    "reviewer_rationale",
)


def sha256(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    errors: list[str] = []
    checksum_file = PACKET / "SHA256SUMS.txt"
    if not checksum_file.is_file():
        errors.append("SHA256SUMS.txt is missing")
    else:
        listed: set[str] = set()
        for line in checksum_file.read_text(encoding="utf-8").splitlines():
            try:
                expected, relative = line.split("  ", 1)
                path = (PACKET / relative).resolve()
                if not path.is_relative_to(PACKET.resolve()) or not path.is_file():
                    errors.append(f"missing or escaping checksum path: {relative}")
                    continue
                listed.add(relative.replace("\\", "/"))
                if sha256(path) != expected:
                    errors.append(f"checksum mismatch: {relative}")
            except ValueError:
                errors.append(f"malformed checksum line: {line}")
        actual = {
            path.relative_to(PACKET).as_posix()
            for path in PACKET.rglob("*")
            if path.is_file() and path != checksum_file
        }
        if listed != actual:
            errors.append(f"checksum file set mismatch: listed={len(listed)} actual={len(actual)}")

    run = PACKET / "candidate-run"
    manifest_path = run / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if (manifest.get("run_id") != RUN_ID or manifest.get("purpose") != "Candidate" or
            manifest.get("git", {}).get("source_commit") != COMMIT or
            manifest.get("git", {}).get("source_tree") != TREE or
            manifest.get("git", {}).get("target_commit") != TARGET):
        errors.append("capture run identity does not match the packet candidate/target")
    artifacts = manifest.get("artifacts", [])
    if not artifacts:
        errors.append("capture manifest has no artifact records")
    for artifact in artifacts:
        path = run / artifact.get("path", "")
        if not path.is_file() or sha256(path) != artifact.get("sha256"):
            errors.append(f"capture artifact missing or mismatched: {artifact.get('path')}")

    decision_path = PACKET / "canonical-comparison" / "decision.json"
    decision = json.loads(decision_path.read_text(encoding="utf-8"))
    if (decision.get("run_id") != RUN_ID or
            decision.get("manifest_digest") != sha256(manifest_path) or
            decision.get("decision_type") != "TransformedTargetComparisonOnly" or
            decision.get("comparison_result") != "Passed" or
            decision.get("promotion_eligible") is not False or
            decision.get("decisions", {}).get("comparison_compatibility") != "Compatible" or
            decision.get("decisions", {}).get("regression") != "Passed" or
            decision.get("decisions", {}).get("floors") != "Passed" or
            decision.get("decisions", {}).get("integration") != "Unverified" or
            decision.get("unmet_reasons")):
        errors.append("canonical comparison decision is missing, mismatched, or not a limited pass")

    proof_path = run / "removed-module-proof.json"
    proof = json.loads(proof_path.read_text(encoding="utf-8"))
    if (proof.get("candidate_commit") != COMMIT or proof.get("candidate_tree") != TREE or
            proof.get("target_original_commit") != TARGET or
            proof.get("target_tested_commit") != "7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6" or
            proof.get("target_tested_tree") != "8830363360905650fdf8206b1e5f30a6b8a4d62c" or
            len(proof.get("removed_modules", [])) != 1 or
            proof["removed_modules"][0].get("module_path") != ":core:bluetooth" or
            proof["removed_modules"][0].get("disposition") != "RemovedFromCandidate"):
        errors.append("removed-module proof is not bound to the exact candidate and published target")

    prior_packet = PACKET.parent / "t168-candidate-01b1d8a-20261206"
    baseline_index_path = prior_packet / "published-target-readback" / "baselines" / "current.json"
    baseline_index = json.loads(baseline_index_path.read_text(encoding="utf-8"))
    baseline_run = prior_packet / "published-target-readback" / "runs" / TARGET_RUN / "manifest.json"
    baseline_manifest = json.loads(baseline_run.read_text(encoding="utf-8"))
    if (baseline_index.get("run_id") != TARGET_RUN or
            baseline_index.get("target_commit") != TARGET or
            baseline_index.get("provenance") != "TransformedTargetComparison" or
            baseline_manifest.get("run_id") != TARGET_RUN or
            baseline_manifest.get("git", {}).get("original_target_commit") != TARGET or
            baseline_manifest.get("git", {}).get("source_commit") != proof.get("target_tested_commit") or
            baseline_manifest.get("git", {}).get("tested_tree") != proof.get("target_tested_tree")):
        errors.append("published accepted target read-back does not match the candidate comparison/removal proof")

    response_path = PACKET / "t168-independent-review-response-template.csv"
    with response_path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 348:
        errors.append(f"expected 348 review rows; found {len(rows)}")
    if any(any(row.get(field, "").strip() for field in REVIEW_FIELDS) for row in rows):
        errors.append("reviewer-owned template cells must remain blank")

    report_mappings = subprocess.run(
        [sys.executable, str(PACKET / "refresh-current-report-mappings.py")],
        capture_output=True, text=True, check=False,
    )
    if report_mappings.returncode != 0:
        errors.append(f"candidate report mappings are stale or invalid: {report_mappings.stderr.strip() or report_mappings.stdout.strip()}")

    suite_name = "com.chimali.fido2.data.database.SensitiveSqlDelightQueriesTest"
    suite_path = PACKET / "candidate-run" / "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.database.SensitiveSqlDelightQueriesTest.xml"
    suite = ET.parse(suite_path).getroot()
    if (suite.tag != "testsuite" or suite.get("name") != suite_name or suite.get("tests") != "3" or
            suite.get("failures") != "0" or suite.get("errors") != "0" or suite.get("skipped") != "0"):
        errors.append("direct SQLDelight query test report is not a 3/3 pass")
    crosswalk_ids = {"U-CONSENT-SQL-001", "U-RP-SCHEMA-001", "U-FIDO-RP-STATISTICS-QUERY-REMOVAL-001", "U-PASSKEY-SCHEMA-001", "U-FIDO-CREDENTIAL-REPOSITORY-API-OWNER-001"}
    row_ids = {row.get("usage_id") for row in rows}
    if not crosswalk_ids.issubset(row_ids):
        errors.append("review template is missing one or more targeted usage rows")

    heap = subprocess.run(
        [sys.executable, str(PACKET / "heap-vaultviewmodel-delete-a06cf640-20261206" / "verify-heap-followup.py")],
        capture_output=True, text=True, check=False,
    )
    if heap.returncode != 0:
        errors.append(f"VaultViewModel heap follow-up verification failed: {heap.stderr.strip() or heap.stdout.strip()}")

    inventory_rationales = subprocess.run(
        [sys.executable, str(PACKET / "verify-candidate-inventory-rationales.py")],
        capture_output=True, text=True, check=False,
    )
    if inventory_rationales.returncode != 0:
        errors.append(f"candidate inventory rationale verification failed: {inventory_rationales.stderr.strip() or inventory_rationales.stdout.strip()}")

    local_profile = subprocess.run(
        [sys.executable, str(PACKET / "local-profile-device-api29-api35-20261207" / "verify-local-profile-evidence.py")],
        capture_output=True, text=True, check=False,
    )
    if local_profile.returncode != 0:
        errors.append(f"LocalProfile device follow-up verification failed: {local_profile.stderr.strip() or local_profile.stdout.strip()}")
    print(f"candidate={COMMIT} run={RUN_ID} capture_artifacts={len(artifacts)} review_rows={len(rows)} errors={len(errors)}")
    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

