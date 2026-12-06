#!/usr/bin/env python3
"""Fail-closed verification for the T168 candidate 9321715 evidence packet."""

import csv
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET


PACKET = pathlib.Path(__file__).resolve().parent
REPO = PACKET.parents[3]
COMMIT = "93217150a2639b59cfc425922eb9e28996c28bf0"
TREE = "ff52d8c8c27220b4bf4e83778bf36a0fea4824b5"
RUN_ID = "1d32ed62-c8db-4f5b-a3f6-c4ebd9fe683d"
TARGET_COMMIT = "f1fd56baf8641cea99edc7fafa8725fdda21044c"
TARGET_TESTED_COMMIT = "7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6"
TARGET_TESTED_TREE = "8830363360905650fdf8206b1e5f30a6b8a4d62c"
TARGET_RUN = "5826020c-430c-4dc2-82cd-3bee8014a5ae"
CLIPBOARD_CONTROLLER_HASHES = {
    "b64a7644f82818c8b09d1e4d9afc1e3b386a4310026d5c5fa523ce174d18eab4",
    "eaf5eb31980e47f512d015771ec9152cdd45e9b0796b56832e05611e8d4d4c66",
}
CLIPBOARD_CLASSIFIER_HASHES = {
    "5e7673ce29c9266d259f0fed0e8992ea93c61879e6e22e1dc401231ba70b04b4",
    "0a900a0bd1e71dab5cfc9bfdc9f12ce7e3e77baf7b6f8e9ebcec7d032f393c7f",
}
ERRORS: list[str] = []


def read_json(path: pathlib.Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_clipboard_manifest(path: pathlib.Path) -> list[str]:
    """Validate candidate binding and packet-receipt/tool hashes for one manifest."""
    errors: list[str] = []
    try:
        data = read_json(path)
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{path.name}: unreadable clipboard manifest: {exc}"]

    candidate = data.get("candidate", {})
    if candidate.get("commit") != COMMIT or candidate.get("tree") != TREE:
        errors.append(f"{path.name}: candidate commit/tree mismatch")
    runs = data.get("runs")
    if runs is None:
        runs = data.get("capture", {}).get("runs", [])
    if not isinstance(runs, list) or not runs:
        return errors + [f"{path.name}: no clipboard runs"]

    root = path.parent.resolve()
    for index, run in enumerate(runs):
        label = f"{path.name}: run {index + 1}"
        receipt_name = run.get("receipt", run.get("receipt_file"))
        if not isinstance(receipt_name, str) or not receipt_name:
            errors.append(f"{label}: missing receipt path")
            continue
        receipt_path = (root / pathlib.Path(receipt_name)).resolve()
        if root not in receipt_path.parents or not receipt_path.is_file():
            errors.append(f"{label}: receipt is missing or escapes manifest directory")
            continue
        packet_digest = run.get("packet_receipt_sha256", run.get("receipt_sha256"))
        if not isinstance(packet_digest, str) or not re.fullmatch(r"[0-9a-f]{64}", packet_digest):
            errors.append(f"{label}: missing or malformed packet receipt digest")
        elif sha256(receipt_path) != packet_digest:
            errors.append(f"{label}: packet receipt digest mismatch")
        for field, allowed in (
            ("controller_sha256", CLIPBOARD_CONTROLLER_HASHES),
            ("classifier_sha256", CLIPBOARD_CLASSIFIER_HASHES),
        ):
            value = run.get(field)
            if value not in allowed:
                errors.append(f"{label}: unrecognized {field}")
    return errors


def git_blob(revision: str, path: str) -> bytes | None:
    proc = subprocess.run(
        ["git", "-C", str(REPO), "show", f"{revision}:{path}"],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    return proc.stdout if proc.returncode == 0 else None


def main() -> int:
    checksum_path = PACKET / "SHA256SUMS.txt"
    listed: dict[str, str] = {}
    for line in checksum_path.read_text(encoding="ascii").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if not match:
            ERRORS.append("malformed checksum line")
            continue
        digest, rel = match.groups()
        if rel in listed:
            ERRORS.append(f"duplicate checksum path: {rel}")
        listed[rel] = digest
    actual = {
        p.relative_to(PACKET).as_posix(): p
        for p in PACKET.rglob("*")
        if p.is_file() and p != checksum_path
    }
    if set(listed) != set(actual):
        ERRORS.append(
            f"checksum file set mismatch: unlisted={len(set(actual)-set(listed))}, "
            f"missing={len(set(listed)-set(actual))}"
        )
    for rel, path in actual.items():
        if rel in listed and sha256(path) != listed[rel]:
            ERRORS.append(f"checksum mismatch: {rel}")

    for manifest_rel in (
        "clipboard-api29-20261205/clipboard-evidence-manifest.json",
        "clipboard-api35-evidence-manifest.json",
    ):
        ERRORS.extend(validate_clipboard_manifest(PACKET / manifest_rel))

    run_root = PACKET / "candidate-run" / RUN_ID
    manifest = read_json(run_root / "manifest.json")
    git_info = manifest.get("git", {})
    if manifest.get("run_id") != RUN_ID or manifest.get("purpose") != "Candidate":
        ERRORS.append("candidate run identity or purpose mismatch")
    if git_info.get("source_commit") != COMMIT or git_info.get("source_tree") != TREE:
        ERRORS.append("candidate source commit/tree mismatch")
    if git_info.get("target_commit") != TARGET_COMMIT:
        ERRORS.append("candidate original target commit mismatch")
    if git_info.get("clean_preflight") is not True or git_info.get("clean_postflight") is not True:
        ERRORS.append("candidate capture did not start and end clean")
    if manifest.get("decisions", {}).get("collection") != "Complete" or manifest.get("decisions", {}).get("tests") != "Passed":
        ERRORS.append("candidate collection/tests are incomplete or failed")

    decision = read_json(PACKET / "canonical-comparison" / "decision.json")
    if decision.get("run_id") != RUN_ID or decision.get("manifest_digest") != sha256(run_root / "manifest.json"):
        ERRORS.append("canonical decision is not bound to the candidate capture")
    if decision.get("decision_type") != "TransformedTargetComparisonOnly" or decision.get("comparison_only") is not True:
        ERRORS.append("canonical decision is not explicitly transformed-target comparison-only")
    expected_decisions = {
        "collection": "Complete",
        "tests": "Passed",
        "floors": "Passed",
        "comparison_compatibility": "Compatible",
        "regression": "Passed",
        "publication": "Pending",
        "integration": "Unverified",
    }
    for name, expected in expected_decisions.items():
        if decision.get("decisions", {}).get(name) != expected:
            ERRORS.append(f"comparison decision {name} is not {expected}")
    if decision.get("comparison_result") != "Passed" or decision.get("promotion_eligible") is not False:
        ERRORS.append("comparison result or promotion eligibility is inconsistent")

    target_root = PACKET / "published-target-readback"
    target_manifest = read_json(target_root / "runs" / TARGET_RUN / "manifest.json")
    target_index = read_json(target_root / "baselines" / "current.json")
    if target_index.get("run_id") != TARGET_RUN:
        ERRORS.append("accepted target index points to a different run")
    if target_manifest.get("git", {}).get("target_commit") != TARGET_COMMIT:
        ERRORS.append("published target original commit mismatch")
    if target_manifest.get("git", {}).get("source_commit") != TARGET_TESTED_COMMIT:
        ERRORS.append("published target tested commit mismatch")
    if target_manifest.get("git", {}).get("tested_tree") != TARGET_TESTED_TREE:
        ERRORS.append("published target tested tree mismatch")
    if target_manifest.get("toolchain", {}).get("android_gradle_plugin") != "9.5.1":
        ERRORS.append("published target AGP version mismatch")

    proof = read_json(run_root / "removed-module-proof.json")
    target_inventory_path = target_root / "runs" / TARGET_RUN / "inventory.json"
    target_counters_path = target_root / "runs" / TARGET_RUN / "counters.json"
    if proof.get("candidate_commit") != COMMIT or proof.get("candidate_tree") != TREE:
        ERRORS.append("removed-module proof does not bind the candidate")
    if proof.get("target_original_commit") != TARGET_COMMIT or proof.get("target_tested_commit") != TARGET_TESTED_COMMIT or proof.get("target_tested_tree") != TARGET_TESTED_TREE:
        ERRORS.append("removed-module proof target provenance mismatch")
    if proof.get("target_inventory_digest") != sha256(target_inventory_path) or proof.get("target_counters_digest") != sha256(target_counters_path):
        ERRORS.append("removed-module proof inventory/counter digest mismatch")
    removal = [m for m in proof.get("removed_modules", []) if m.get("module_path") == ":core:bluetooth"]
    if len(removal) != 1 or removal[0].get("disposition") != "RemovedFromCandidate":
        ERRORS.append(":core:bluetooth removal proof is missing")

    inv = read_json(PACKET / "t168-candidate-source-inventory-9321715.json")
    refresh = read_json(PACKET / "inventory-refresh-summary.json")
    if inv.get("commit") != COMMIT or inv.get("tree") != TREE or refresh.get("candidate_commit") != COMMIT or refresh.get("candidate_tree") != TREE:
        ERRORS.append("candidate source inventory/refresh identity mismatch")
    template = PACKET / "t168-independent-review-response-template.csv"
    with template.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 348:
        ERRORS.append(f"expected 348 reviewer rows, found {len(rows)}")
    reviewer_fields = (
        "reviewer_assertion_adequacy",
        "reviewer_runtime_applicability_and_evidence",
        "reviewer_heap_applicability_and_evidence",
        "reviewer_disposition",
        "reviewer_rationale",
    )
    if any((row.get(field) or "").strip() for row in rows for field in reviewer_fields):
        ERRORS.append("reviewer-owned template fields must remain blank")
    for row in rows:
        path = row.get("candidate_source_path", "").replace("\\", "/")
        expected_hash = row.get("candidate_source_sha256", "")
        blob = git_blob(COMMIT, path)
        if blob is None:
            if expected_hash:
                ERRORS.append(f"removed candidate row has a nonblank source hash: {path}")
        elif hashlib.sha256(blob).hexdigest() != expected_hash:
            ERRORS.append(f"review template source hash mismatch: {path}")

    audit = read_json(PACKET / "test-report-attribution-audit.json")
    if audit.get("candidate_commit") != COMMIT or audit.get("candidate_tree") != TREE or audit.get("run_id") != RUN_ID:
        ERRORS.append("test report audit is not candidate-bound")
    if audit.get("reports_scanned") != 269 or audit.get("suites") != 304 or audit.get("tests") != 1938 or audit.get("failures") != 0 or audit.get("errors") != 0 or audit.get("skipped") != 4:
        ERRORS.append("test report audit totals differ from the capture")
    expected_report = run_root / "reports/tests/feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml"
    try:
        xml = ET.parse(expected_report).getroot()
        cases = [c for c in xml.iter("testcase") if c.get("name") == "successful delete erases and removes listed item when reload fails"]
        if len(cases) != 1 or cases[0].find("failure") is not None or cases[0].find("error") is not None or cases[0].find("skipped") is not None:
            ERRORS.append("new VaultViewModel deletion regression is absent or not passing")
    except (OSError, ET.ParseError):
        ERRORS.append("new VaultViewModel deletion JUnit report is missing or malformed")

    verifier = subprocess.run(
        [sys.executable, str(PACKET / "verify-candidate-source-inventory.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    if verifier.returncode:
        ERRORS.append("candidate source inventory verifier failed: " + verifier.stdout + verifier.stderr)

    print(f"candidate={COMMIT} tree={TREE} run={RUN_ID} rows={len(rows)} files={len(actual)} errors={len(ERRORS)}")
    for error in ERRORS:
        print(error, file=sys.stderr)
    return 1 if ERRORS else 0


if __name__ == "__main__":
    raise SystemExit(main())
