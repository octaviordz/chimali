#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
from pathlib import Path

P = Path(__file__).resolve().parent
ROOT = P.parents[3]
PRIOR_COMMIT = "9972d843a02d1f924519e8c8f5875feb67ea22d6"
CANDIDATE = "96ca29ef41305266b89f5d30eca7ce49aba21216"
TREE = "a28534d2786e05182d130a8e4c65bd189265c52a"
RUN = "273476c8-9b41-4fe1-bbd2-4c7230c772af"
MAIN_PRIOR = ROOT / "specs/065-security-secret-cleanup/evidence/t168-independent-review-response-9972d843-20261208/t168-independent-review-response-completed.csv"
REMOVAL_PRIOR = ROOT / "specs/065-security-secret-cleanup/evidence/t168-independent-review-response-9972d843-20261208/removed-passkey-usage-review-completed.csv"
API_TEMPLATE = ROOT / "specs/065-security-secret-cleanup/evidence/t168-six-interface-api-review-candidate-96ca29e-20261208/review-response-template.csv"
TRIM_TEMPLATE = ROOT / "specs/065-security-secret-cleanup/evidence/t168-memory-trim-crosswalk-candidate-96ca29e-20261208/reviewer-response-template.csv"
CHANGED = [
    "core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/EventStoreRepositoryImplTest.kt",
    "core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/SnapshotRepositoryImplTest.kt",
    "core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultAggregateServiceImplTest.kt",
    "core/security/src/androidHostTest/kotlin/com/chimali/core/security/impl/SecurityApiOwnershipContractTest.kt",
]


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return reader.fieldnames or [], list(reader)


def write_csv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.strip()


main_fields, main_rows = read_csv(MAIN_PRIOR)
removal_fields, removal_rows = read_csv(REMOVAL_PRIOR)
api_fields, api_rows = read_csv(API_TEMPLATE)
trim_fields, trim_rows = read_csv(TRIM_TEMPLATE)
require_ids = {x["usage_id"] for x in api_rows} | {x["usage_id"] for x in trim_rows}
expected_api_ids = {
    "U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001",
    "U-CORE-DOMAIN-SNAPSHOT-REPOSITORY-CONTRACT-001",
    "U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001",
    "U-CRYPTO-AES-GCM-API-001",
    "U-CRYPTO-HMAC-API-001",
    "U-SEC-MASTER-SEED-GENERATOR-API-001",
}
if {x["usage_id"] for x in api_rows} != expected_api_ids or {x["usage_id"] for x in trim_rows} != {"U-APP-SESSION-TRIM-001"}:
    raise SystemExit("FAIL: unexpected focused reviewer row IDs")

review_fields = [
    "candidate_commit", "candidate_tree", "capture_run_id", "usage_id",
    "prior_9972_disposition", "evidence_packet",
    "reviewer_assertion_adequacy", "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence", "reviewer_disposition", "reviewer_rationale",
]
main_by_id = {x["usage_id"]: x for x in main_rows}
focused = []
for usage_id in sorted(require_ids):
    prior = main_by_id.get(usage_id)
    if prior is None:
        raise SystemExit(f"FAIL: focused row absent from prior main response: {usage_id}")
    packet = "t168-six-interface-api-review-candidate-96ca29e-20261208" if usage_id in expected_api_ids else "t168-memory-trim-crosswalk-candidate-96ca29e-20261208"
    focused.append({
        "candidate_commit": CANDIDATE,
        "candidate_tree": TREE,
        "capture_run_id": RUN,
        "usage_id": usage_id,
        "prior_9972_disposition": prior["reviewer_disposition"],
        "evidence_packet": packet,
        "reviewer_assertion_adequacy": "",
        "reviewer_runtime_applicability_and_evidence": "",
        "reviewer_heap_applicability_and_evidence": "",
        "reviewer_disposition": "",
        "reviewer_rationale": "",
    })
write_csv(P / "review-response-template.csv", review_fields, focused)

carry_fields = [
    "usage_id", "prior_9972_disposition", "prior_source_path", "prior_source_sha256",
    "candidate96_source_status", "reviewer_carry_forward_decision", "reviewer_rationale",
]
carry = []
for row in main_rows:
    if row["usage_id"] in require_ids:
        continue
    path = row["candidate_source_path"]
    expected = row["candidate_source_sha256"]
    if expected:
        raw = subprocess.run(["git", "-C", str(ROOT), "show", f"{CANDIDATE}:{path}"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout
        if hashlib.sha256(raw).hexdigest() != expected:
            raise SystemExit(f"FAIL: unchanged source hash mismatch: {row['usage_id']} {path}")
        status = "PresentSameHash"
    else:
        if subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", f"{CANDIDATE}:{path}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0:
            raise SystemExit(f"FAIL: expected removed source still exists: {path}")
        status = "RemovedAsAlreadyReviewed"
    carry.append({
        "usage_id": row["usage_id"],
        "prior_9972_disposition": row["reviewer_disposition"],
        "prior_source_path": path,
        "prior_source_sha256": expected,
        "candidate96_source_status": status,
        "reviewer_carry_forward_decision": "",
        "reviewer_rationale": "",
    })
write_csv(P / "carry-forward-main-template.csv", carry_fields, carry)

removal_carry_fields = [
    "usage_id", "prior_9972_disposition", "removed_source_path", "reviewer_carry_forward_decision", "reviewer_rationale",
]
removal_carry = []
for row in removal_rows:
    removal_carry.append({
        "usage_id": row["usage_id"],
        "prior_9972_disposition": row["reviewer_disposition"],
        "removed_source_path": row.get("candidate_source_path", row.get("source_path", "")),
        "reviewer_carry_forward_decision": "",
        "reviewer_rationale": "",
    })
write_csv(P / "carry-forward-removals-template.csv", removal_carry_fields, removal_carry)

delta = git("diff", "--name-only", PRIOR_COMMIT, CANDIDATE, "--", ".", ":!specs").splitlines()
if sorted(delta) != sorted(CHANGED):
    raise SystemExit(f"FAIL: unexpected candidate non-document delta: {delta}")
manifest = Path(r"D:\temp\t168-candidate-96ca29e-capture-20261208\273476c8-9b41-4fe1-bbd2-4c7230c772af\manifest.json")
manifest_data = json.loads(manifest.read_text(encoding="utf-8"))
binding = {
    "schema": "ChimaliT168CandidateReviewFollowupV1",
    "prior_candidate_commit": PRIOR_COMMIT,
    "candidate_commit": CANDIDATE,
    "candidate_tree": TREE,
    "capture_run_id": RUN,
    "capture_manifest_sha256": hashlib.sha256(manifest.read_bytes()).hexdigest(),
    "capture_device": manifest_data["device"],
    "non_document_delta": sorted(delta),
    "main_rows_total": len(main_rows),
    "main_rows_reassessed": len(focused),
    "main_rows_carry_forward_proposed": len(carry),
    "removed_rows_carry_forward_proposed": len(removal_carry),
    "all_present_main_sources_match_prior_hash": True,
}
(P / "candidate-binding.json").write_text(json.dumps(binding, indent=2) + "\n", encoding="utf-8")
print(f"Prepared focused={len(focused)}, carry-forward main={len(carry)}, removals={len(removal_carry)}; source delta={len(delta)} files")
