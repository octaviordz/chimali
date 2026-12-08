#!/usr/bin/env python3
"""Verify the independent reviewer return for T168 candidate 9972d843."""
from __future__ import annotations

import csv
import hashlib
import pathlib
import subprocess
import sys

EVIDENCE = pathlib.Path(__file__).resolve().parent
REPO = EVIDENCE.parents[2]
PACKET = EVIDENCE / "t168-candidate-9972d843-20261208"
RETURN = EVIDENCE / "t168-independent-review-response-9972d843-20261208"
PRIOR = EVIDENCE / "t168-independent-review-response-d441834-20261208"
COMMIT = "9972d843a02d1f924519e8c8f5875feb67ea22d6"
TREE = "e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b"
RUN = "e61b16ac-2fe0-45f9-8a40-47d6dd4c3166"
REVIEWER_FIELDS = (
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_disposition",
    "reviewer_rationale",
)
RESPONSE_FIELDS = REVIEWER_FIELDS + (
    "supplemental_evidence_paths",
    "supplemental_evidence_sha256",
)
REMOVAL_IDS = {
    "U-CORE-PASSKEY-DIAGNOSTIC-OWNER-001",
    "U-CORE-PASSKEY-REPOSITORY-API-001",
    "U-CORE-PASSKEY-SERVICE-API-001",
    "U-CORE-PASSKEY-USECASE-API-001",
    "U-CORE-PASSKEY-ID-DIAGNOSTIC-OWNER-001",
    "U-CORE-PASSKEY-DIAGNOSTIC-TEST-001",
}
NEWLY_ATTRIBUTED_UNRESOLVED = {
    "U-FIDO-DB-SCHEMA-001",
    "U-PREF-MODEL-001",
    "U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001",
    "U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001",
    "U-FIDO-PAIRED-HOST-MODEL-001",
    "U-CRYPTO-AES-GCM-API-001",
    "U-CRYPTO-HMAC-API-001",
    "U-SEC-MASTER-SEED-GENERATOR-API-001",
    "U-SEC-MASTER-SEED-PROVIDER-API-001",
}


def fail(message: str) -> None:
    raise SystemExit(f"T168 reviewer response verification failed: {message}")


def csv_rows(path: pathlib.Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def sha256(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    for line in (RETURN / "t168-independent-review-final-SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        expected, name = line.split(" *", 1)
        path = RETURN / name
        if not path.is_file() or sha256(path) != expected:
            fail(f"reviewer artifact checksum mismatch: {name}")

    template = csv_rows(PACKET / "t168-independent-review-response-template.csv")
    response = csv_rows(RETURN / "t168-independent-review-response-completed.csv")
    if len(template) != 348 or len(response) != 348:
        fail("main response must contain 348 rows")
    if [row["usage_id"] for row in template] != [row["usage_id"] for row in response]:
        fail("main response usage IDs/order differ from sealed template")
    if any(not row[field].strip() for row in response for field in REVIEWER_FIELDS):
        fail("main response contains blank reviewer fields")
    if any(
        old[field] != new[field]
        for old, new in zip(template, response)
        for field in old
        if field not in RESPONSE_FIELDS
    ):
        fail("main response changed packet-owned fields")

    counts: dict[str, int] = {}
    for row in response:
        counts[row["reviewer_disposition"]] = counts.get(row["reviewer_disposition"], 0) + 1
        paths = row["supplemental_evidence_paths"].split("|") if row["supplemental_evidence_paths"] else []
        digests = row["supplemental_evidence_sha256"].split("|") if row["supplemental_evidence_sha256"] else []
        if len(paths) != len(digests):
            fail(f"supplemental path/digest count differs for {row['usage_id']}")
        for relative, expected in zip(paths, digests):
            artifact = EVIDENCE / relative
            if not artifact.is_file() or sha256(artifact) != expected:
                fail(f"supplemental artifact missing/hash mismatch for {row['usage_id']}: {relative}")
    if counts != {"Accepted with limitations": 228, "Unresolved": 120}:
        fail(f"main disposition tally differs from review record: {counts}")

    removal_template = csv_rows(PACKET / "removed-passkey-usage-review-template.csv")
    removal = csv_rows(RETURN / "removed-passkey-usage-review-completed.csv")
    if len(removal_template) != 6 or len(removal) != 6:
        fail("removal response must contain six rows")
    if {row["usage_id"] for row in removal} != REMOVAL_IDS:
        fail("removal response IDs differ from expected six removals")
    if [row["usage_id"] for row in removal_template] != [row["usage_id"] for row in removal]:
        fail("removal response order differs from sealed template")
    removal_review_fields = {"reviewer_disposition", "reviewer_rationale"}
    for old, new in zip(removal_template, removal):
        if any(old[field] != new[field] for field in old if field not in removal_review_fields):
            fail(f"removal response changed packet-owned fields: {new['usage_id']}")
        if new["reviewer_disposition"] != "Accepted with limitations" or not new["reviewer_rationale"].strip():
            fail(f"removal response lacks a disposition/rationale: {new['usage_id']}")

    by_id = {row["usage_id"]: row for row in response}
    for row in removal:
        if row["usage_id"] in by_id and by_id[row["usage_id"]]["reviewer_disposition"] != row["reviewer_disposition"]:
            fail(f"overlapping removal/main dispositions disagree: {row['usage_id']}")

    prior = {row["usage_id"]: row for row in csv_rows(PRIOR / "t168-independent-review-response-completed.csv")}
    transitions: dict[tuple[str, str], int] = {}
    for row in response:
        before = prior[row["usage_id"]]["reviewer_disposition"]
        after = row["reviewer_disposition"]
        transitions[(before, after)] = transitions.get((before, after), 0) + 1
    if transitions != {
        ("Accepted with limitations", "Accepted with limitations"): 195,
        ("Unresolved", "Unresolved"): 120,
        ("Unresolved", "Accepted with limitations"): 33,
    }:
        fail(f"disposition transitions differ from declared delta: {transitions}")
    if not NEWLY_ATTRIBUTED_UNRESOLVED.issubset(by_id) or any(
        by_id[usage_id]["reviewer_disposition"] != "Unresolved"
        for usage_id in NEWLY_ATTRIBUTED_UNRESOLVED
    ):
        fail("one or more newly attributed unresolved rows changed/missing")

    disposition = (RETURN / "t168-independent-review-disposition.md").read_text(encoding="utf-8")
    for identity in (COMMIT, TREE, RUN):
        if identity not in disposition:
            fail(f"review disposition omits candidate identity {identity}")
    if "Pending" not in disposition or "promotion_eligible: false" not in disposition or "integration: Unverified" not in disposition:
        fail("review outcome overstates integration/release status")

    packet_check = subprocess.run(
        [sys.executable, str(PACKET / "verify-packet.py")],
        cwd=REPO,
        text=True,
        capture_output=True,
    )
    if packet_check.returncode:
        fail(f"candidate packet/supplement verification failed:\n{packet_check.stdout}\n{packet_check.stderr}")
    print("Verified 9972 reviewer return: artifact checksums; 348 main rows; six removals; packet-owned columns; supplemental path/hash bindings; disposition transitions; exact candidate identity; sealed candidate, prior review, and eight supplements.")


if __name__ == "__main__":
    main()
