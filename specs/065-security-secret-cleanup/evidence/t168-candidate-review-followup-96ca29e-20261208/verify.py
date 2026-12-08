#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
from pathlib import Path

P = Path(__file__).resolve().parent
ROOT = P.parents[3]


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def require(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.strip()


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return reader.fieldnames or [], list(reader)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


binding = json.loads((P / "candidate-binding.json").read_text(encoding="utf-8"))
require(binding["schema"] == "ChimaliT168CandidateReviewFollowupV1", "schema mismatch")
candidate = binding["candidate_commit"]
tree = binding["candidate_tree"]
prior = binding["prior_candidate_commit"]
run = binding["capture_run_id"]
require(git("cat-file", "-t", candidate) == "commit", "candidate missing")
require(git("rev-parse", f"{candidate}^{{tree}}") == tree, "candidate tree mismatch")
delta = git("diff", "--name-only", prior, candidate, "--", ".", ":!specs").splitlines()
require(sorted(delta) == binding["non_document_delta"], "source delta does not match binding")
require(len(delta) == 4, "expected only four test source changes")
require(all("src/test/" in p or "src/androidHostTest/" in p for p in delta), "production source changed")

manifest = json.loads((ROOT / "specs/065-security-secret-cleanup/evidence/t168-memory-trim-crosswalk-candidate-96ca29e-20261208/manifest.json").read_text(encoding="utf-8"))
manifest_path = ROOT / "specs/065-security-secret-cleanup/evidence/t168-memory-trim-crosswalk-candidate-96ca29e-20261208/manifest.json"
require(manifest["run_id"] == run, "capture run mismatch")
require(manifest["git"]["source_commit"] == candidate and manifest["git"]["source_tree"] == tree, "capture source identity mismatch")
require(digest(manifest_path) == binding["capture_manifest_sha256"], "capture manifest digest mismatch")

prior_main_path = ROOT / "specs/065-security-secret-cleanup/evidence/t168-independent-review-response-9972d843-20261208/t168-independent-review-response-completed.csv"
prior_removal_path = ROOT / "specs/065-security-secret-cleanup/evidence/t168-independent-review-response-9972d843-20261208/removed-passkey-usage-review-completed.csv"
_, prior_main = read_csv(prior_main_path)
_, prior_removal = read_csv(prior_removal_path)
require(len(prior_main) == 348, "prior main response row count mismatch")
require(len(prior_removal) == 6, "prior removal response row count mismatch")
prior_by_id = {x["usage_id"]: x for x in prior_main}

review_fields, focused = read_csv(P / "review-response-template.csv")
require(len(focused) == 7, "focused response must have seven rows")
require(len({x["usage_id"] for x in focused}) == 7, "duplicate focused usage IDs")
api_ids = {
    "U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001",
    "U-CORE-DOMAIN-SNAPSHOT-REPOSITORY-CONTRACT-001",
    "U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001",
    "U-CRYPTO-AES-GCM-API-001",
    "U-CRYPTO-HMAC-API-001",
    "U-SEC-MASTER-SEED-GENERATOR-API-001",
}
require({x["usage_id"] for x in focused if "six-interface-api" in x["evidence_packet"]} == api_ids, "six API rows mismatch")
require({x["usage_id"] for x in focused if "memory-trim" in x["evidence_packet"]} == {"U-APP-SESSION-TRIM-001"}, "memory trim row mismatch")
reviewer_columns = [x for x in review_fields if x.startswith("reviewer_")]
require(all(not row[k].strip() for row in focused for k in reviewer_columns), "focused reviewer response is not blank")
for row in focused:
    require(row["prior_9972_disposition"] == prior_by_id[row["usage_id"]]["reviewer_disposition"], f"prior disposition mismatch: {row['usage_id']}")

carry_fields, carry = read_csv(P / "carry-forward-main-template.csv")
require(len(carry) == 341, "main carry-forward row count mismatch")
require(not ({x["usage_id"] for x in carry} & {x["usage_id"] for x in focused}), "focused row duplicated in main carry-forward")
require({x["usage_id"] for x in carry} | {x["usage_id"] for x in focused} == set(prior_by_id), "focused plus carry-forward IDs do not cover 9972 response")
require(all(not x["reviewer_carry_forward_decision"].strip() and not x["reviewer_rationale"].strip() for x in carry), "carry-forward reviewer fields must remain blank")
missing_sources = []
same_hash_sources = 0
for row in carry:
    prior_row = prior_by_id[row["usage_id"]]
    require(row["prior_9972_disposition"] == prior_row["reviewer_disposition"], f"carry-forward disposition mismatch: {row['usage_id']}")
    require(row["prior_source_path"] == prior_row["candidate_source_path"], f"carry-forward path mismatch: {row['usage_id']}")
    require(row["prior_source_sha256"] == prior_row["candidate_source_sha256"], f"carry-forward hash field mismatch: {row['usage_id']}")
    if row["candidate96_source_status"] == "PresentSameHash":
        raw = subprocess.run(["git", "-C", str(ROOT), "show", f"{candidate}:{row['prior_source_path']}"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout
        require(hashlib.sha256(raw).hexdigest() == row["prior_source_sha256"], f"source hash changed: {row['usage_id']}")
        same_hash_sources += 1
    else:
        require(row["candidate96_source_status"] == "RemovedAsAlreadyReviewed", "unknown source carry-forward status")
        require(not row["prior_source_sha256"], f"removed source unexpectedly has a hash: {row['usage_id']}")
        missing_sources.append(row["prior_source_path"])
        probe = subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", f"{candidate}:{row['prior_source_path']}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        require(probe.returncode != 0, f"expected removed path remains: {row['prior_source_path']}")
require(same_hash_sources == 338, f"expected 338 source-identical carry-forward rows, got {same_hash_sources}")
require(len(set(missing_sources)) == 3, "expected exactly three removed legacy sources")

removal_fields, removal = read_csv(P / "carry-forward-removals-template.csv")
require(len(removal) == 6, "removal carry-forward row count mismatch")
require({x["usage_id"] for x in removal} == {x["usage_id"] for x in prior_removal}, "removal usage IDs mismatch")
require(all(x["reviewer_disposition"] == "Accepted with limitations" for x in prior_removal), "prior removal disposition changed")
require(all(not x["reviewer_carry_forward_decision"].strip() and not x["reviewer_rationale"].strip() for x in removal), "removal reviewer fields must remain blank")

for verifier in (
    ROOT / "specs/065-security-secret-cleanup/evidence/t168-six-interface-api-review-candidate-96ca29e-20261208/verify.py",
    ROOT / "specs/065-security-secret-cleanup/evidence/t168-memory-trim-crosswalk-candidate-96ca29e-20261208/verify.py",
    ROOT / "specs/065-security-secret-cleanup/evidence/verify-t168-independent-review-response-9972d843.py",
):
    subprocess.run(["python", "-B", str(verifier)], check=True)

sum_lines = (P / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
expected_files = {x.relative_to(P).as_posix() for x in P.rglob("*") if x.is_file() and x.name != "SHA256SUMS.txt"}
recorded = {}
for line in sum_lines:
    value, rel = line.split(" *", 1)
    recorded[rel] = value
require(set(recorded) == expected_files, "checksum file set mismatch")
for rel, value in recorded.items():
    require(digest(P / rel) == value, f"supplement checksum mismatch: {rel}")

print("PASS: candidate 96 identity, 7 focused rows, 341 main carry-forwards, 6 removals, 9972 source dispositions, sibling evidence packets, and checksums verified")
