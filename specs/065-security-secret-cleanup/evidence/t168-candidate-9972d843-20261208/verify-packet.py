#!/usr/bin/env python3
"""Verify the T168 9972d843 review wrapper and its sealed sibling evidence."""
from __future__ import annotations

import csv
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
EVIDENCE = HERE.parent
COMMIT = "9972d843a02d1f924519e8c8f5875feb67ea22d6"
TREE = "e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b"
RUN = "e61b16ac-2fe0-45f9-8a40-47d6dd4c3166"
REMOVED = {
    "U-CORE-PASSKEY-DIAGNOSTIC-OWNER-001",
    "U-CORE-PASSKEY-REPOSITORY-API-001",
    "U-CORE-PASSKEY-SERVICE-API-001",
    "U-CORE-PASSKEY-USECASE-API-001",
    "U-CORE-PASSKEY-ID-DIAGNOSTIC-OWNER-001",
    "U-CORE-PASSKEY-DIAGNOSTIC-TEST-001",
}
REVIEWER = (
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_disposition",
    "reviewer_rationale",
)
SUPPLEMENTS = {
    "t168-vault-read-heap-9972d843-20261208": "verify-vault-heap.py",
    "t168-test-source-report-crosswalk-9972d843-20261208": "verify-crosswalk.py",
    "t168-vault-ui-api29-9972d843-20261208": "verify-vault-ui.py",
    "t168-process-restart-api29-9972d843-20261208": "verify-evidence.py",
    "t168-vault-entry-draft-ownership-9972d843-20261208": "verify-entry-draft-ownership.py",
    "t168-source-report-crosswalk-followup-9972d843-20261208": "verify-crosswalk.py",
    "t168-owner-report-crosswalk-followup-9972d843-20261208": "verify-crosswalk.py",
    "t168-performance-metadata-crosswalk-9972d843-20261208": "verify-crosswalk.py",
}


def fail(message: str) -> None:
    raise SystemExit(f"T168 9972 review-packet verification failed: {message}")


def read_json(path: pathlib.Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def run_verifier(path: pathlib.Path) -> None:
    result = subprocess.run(
        [sys.executable, str(path)], cwd=HERE.parents[3], text=True, capture_output=True
    )
    if result.returncode:
        fail(f"{path}: {result.stdout}\n{result.stderr}")


def main() -> None:
    repo = HERE.parents[3]
    git = lambda *args: subprocess.check_output(
        ["git", "-C", str(repo), *args], text=True
    ).strip()
    if git("rev-parse", f"{COMMIT}^{{tree}}") != TREE:
        fail("candidate commit/tree identity mismatch")

    focus = EVIDENCE / "t168-passkey-removal-review-candidate-9972d843-20261208"
    copied_from_focus = (
        "candidate-source-delta.patch",
        "removed-passkey-usage-review-template.csv",
        "target-baseline-binding.json",
        "target-baseline-current.json",
        "target-baseline-manifest.json",
        "target-counters.json",
        "target-inventory.json",
    )
    for name in copied_from_focus:
        if (HERE / name).read_bytes() != (focus / name).read_bytes():
            fail(f"wrapper copy differs from sealed focused packet: {name}")
    manifest = read_json(focus / "candidate-run" / "manifest.json")
    decision = read_json(focus / "comparison" / "decision.json")
    if manifest.get("run_id") != RUN or manifest.get("git", {}).get("source_commit") != COMMIT or manifest.get("git", {}).get("source_tree") != TREE:
        fail("capture manifest is not bound to exact candidate/run")
    if decision.get("run_id") != RUN or decision.get("promotion_eligible") is not False:
        fail("comparison identity or promotion guard is incorrect")
    if decision.get("decisions", {}).get("publication") != "Pending" or decision.get("decisions", {}).get("integration") != "Unverified":
        fail("publication/integration status overstated")

    rows = list(csv.DictReader((HERE / "t168-independent-review-response-template.csv").open(newline="", encoding="utf-8-sig")))
    if len(rows) != 348:
        fail(f"expected 348 review rows, found {len(rows)}")
    if any(any(row.get(column, "").strip() for column in REVIEWER) for row in rows):
        fail("reviewer-owned response fields are not blank")
    for row in rows:
        path = row["candidate_source_path"].replace("\\", "/")
        check = subprocess.run(["git", "-C", str(repo), "cat-file", "-e", f"{COMMIT}:{path}"], capture_output=True)
        if check.returncode:
            if row["candidate_source_sha256"]:
                fail(f"removed source row has a candidate source hash: {path}")
        else:
            content = subprocess.check_output(["git", "-C", str(repo), "show", f"{COMMIT}:{path}"])
            if hashlib.sha256(content).hexdigest() != row["candidate_source_sha256"]:
                fail(f"response source hash differs from candidate: {path}")

    inventory = read_json(HERE / "t168-candidate-source-inventory.json")
    if (inventory.get("commit"), inventory.get("tree")) != (COMMIT, TREE):
        fail("source inventory candidate identity mismatch")
    if (len(inventory.get("files", [])), len(inventory.get("usages", []))) != (725, 631):
        fail("source inventory row counts differ from verified candidate inventory")
    if REMOVED.intersection(u.get("usage_id") for u in inventory["usages"]):
        fail("removed Passkey usages remain in the active candidate inventory")
    for record in inventory["files"]:
        content = subprocess.check_output(["git", "-C", str(repo), "show", f"{COMMIT}:{record['path']}"])
        if hashlib.sha256(content).hexdigest() != record.get("sha256"):
            fail(f"source inventory hash differs from candidate: {record['path']}")
    removed_rows_in_template = {
        row["usage_id"] for row in rows if not row["candidate_source_sha256"]
    }
    if removed_rows_in_template != {
        "U-CORE-PASSKEY-REPOSITORY-API-001",
        "U-CORE-PASSKEY-SERVICE-API-001",
        "U-CORE-PASSKEY-USECASE-API-001",
    }:
        fail("348-row template does not identify the three removed-source rows exactly")
    removal_rows = list(csv.DictReader((focus / "removed-passkey-usage-review-template.csv").open(newline="", encoding="utf-8-sig")))
    if {x["usage_id"] for x in removal_rows} != REMOVED or len(removal_rows) != 6:
        fail("focused removal review does not contain the six expected usages")

    # The focused packet and prior d441 packet retain their own independent manifests and verifiers.
    run_verifier(focus / "verify-packet.py")
    prior = EVIDENCE / "t168-candidate-d441834-20261208" / "verify-packet.py"
    run_verifier(prior)
    prior_response = EVIDENCE / "t168-independent-review-response-d441834-20261208"
    prior_sums = prior_response / "t168-independent-review-final-SHA256SUMS.txt"
    for line in prior_sums.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, name = line.split(" *", 1)
        path = prior_response / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            fail(f"prior d441 reviewer-response checksum mismatch: {name}")
    prior_rows = list(csv.DictReader((prior_response / "t168-independent-review-response-completed.csv").open(newline="", encoding="utf-8-sig")))
    if len(prior_rows) != 348:
        fail("prior d441 response does not contain 348 rows")
    if any(any(not row.get(column, "").strip() for column in REVIEWER) for row in prior_rows):
        fail("prior d441 reviewer response contains blank reviewer fields")
    prior_tally = {}
    for row in prior_rows:
        prior_tally[row["reviewer_disposition"]] = prior_tally.get(row["reviewer_disposition"], 0) + 1
    if prior_tally != {"Accepted with limitations": 195, "Unresolved": 153}:
        fail(f"unexpected prior d441 reviewer tally: {prior_tally}")
    repository_row = next((row for row in prior_rows if row["usage_id"] == "U-VAULT-REPOSITORY-READ-OWNER-001"), None)
    if repository_row is None or repository_row["reviewer_disposition"] != "Unresolved" or "11/11 passed" not in repository_row["reviewer_assertion_adequacy"]:
        fail("prior d441 VaultRepository correction is absent or inaccurate")
    for folder, verifier in SUPPLEMENTS.items():
        run_verifier(EVIDENCE / folder / verifier)

    sums = HERE / "SHA256SUMS.txt"
    if not sums.is_file():
        fail("packet checksum file is missing")
    for line in sums.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, name = line.split(" *", 1)
        path = HERE / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            fail(f"packet checksum mismatch: {name}")
    print("T168 9972 review packet verified: exact candidate/run/decision; 348 blank response rows; 725 source files/631 active usages; six removals separately mapped; prior and eight supplement verifiers passed; packet hashes match.")


if __name__ == "__main__":
    main()
