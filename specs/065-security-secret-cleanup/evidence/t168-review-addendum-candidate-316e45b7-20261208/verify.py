#!/usr/bin/env python3
"""Verify the focused T168 review addendum and its exact-candidate bindings."""

from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


PACKET = Path(__file__).resolve().parent
ROOT = PACKET.parents[3]
EVIDENCE = ROOT / "specs/065-security-secret-cleanup/evidence"
PRIOR = EVIDENCE / "t168-independent-review-response-9972d843-20261208"
SUPPLEMENT_VERIFIERS = {
    "t168-clipboard-di-correction-9972d843-20261208": "verify.py",
    "t168-diagnostic-vault-r8-9972d843-api29-20261208": "verify.py",
    "t168-direct-logcat-diagnosticrelease-9972d843-api29-20261208": "verify.py",
    "t168-direct-logcat-diagnosticdebug-9972d843-api29-20261208": "verify.py",
}
FOCUSED_IDS = {
    "U-APP-CLIPBOARD-DI-001",
    "U-APP-DIAGNOSTIC-VAULT-R8-001",
    "U-APP-DIAG-DIRECT-SINK-TEST-001",
    "U-APP-DIAG-DIRECT-SINK-DEBUG-001",
    "U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001",
    "U-CRYPTO-AES-GCM-API-001",
    "U-CRYPTO-HMAC-API-001",
    "U-SEC-MASTER-SEED-GENERATOR-API-001",
}
EXPECTED_SOURCE_DELTA = {
    "core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/EventStoreRepositoryImplTest.kt",
    "core/security/src/androidHostTest/kotlin/com/chimali/core/security/impl/SecurityApiOwnershipContractTest.kt",
}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def file_hash(path: Path) -> str:
    return sha256(path.read_bytes())


def git_bytes(revision: str, path: str) -> bytes:
    return subprocess.run(
        ["git", "-C", str(ROOT), "show", f"{revision}:{path}"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    ).stdout


def git_output(*args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(ROOT), *args],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    ).stdout.strip()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


binding = json.loads((PACKET / "candidate-binding.json").read_text(encoding="utf-8"))
candidate = binding["candidate_commit"]
prior_candidate = binding["prior_reviewed_candidate"]
require(binding["schema"] == "ChimaliT168FocusedReviewAddendumV1", "unknown binding schema")
require(git_output("cat-file", "-t", candidate) == "commit", "candidate commit is unavailable")
require(git_output("rev-parse", f"{candidate}^{{tree}}") == binding["candidate_tree"], "candidate tree differs")
require(git_output("merge-base", "--is-ancestor", prior_candidate, candidate) == "", "prior candidate is not an ancestor")

manifest_path = PACKET / "capture/manifest.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
require(file_hash(manifest_path) == binding["capture_manifest_sha256"], "capture manifest digest differs")
require(manifest["run_id"] == binding["capture_run_id"], "capture run ID differs")
require(manifest["git"]["source_commit"] == candidate, "capture source commit differs")
require(manifest["git"]["source_tree"] == binding["candidate_tree"], "capture source tree differs")
require(manifest["git"]["target_commit"] == "f1fd56baf8641cea99edc7fafa8725fdda21044c", "captured target commit differs")

changed = set(git_output("diff", "--name-only", f"{prior_candidate}..{candidate}", "--", "app", "core", "feature").splitlines())
require(changed == EXPECTED_SOURCE_DELTA, f"unexpected product/test source delta: {sorted(changed)}")
expected_delta = git_output("diff", "--name-status", f"{prior_candidate}..{candidate}", "--", "app", "core", "feature").splitlines()
stored_delta = (PACKET / "candidate-source-delta.txt").read_text(encoding="utf-8").splitlines()
require(stored_delta == expected_delta, "recorded candidate source delta differs from Git")
for item in binding["source_test_files"]:
    packet_source = PACKET / item["packet_path"]
    source_bytes = git_bytes(candidate, item["path"])
    require(file_hash(packet_source) == item["sha256"], f"packet source digest differs: {item['path']}")
    require(sha256(source_bytes) == item["sha256"], f"candidate source blob differs: {item['path']}")

artifact_map = {item["path"]: item["sha256"] for item in manifest["artifacts"]}
for report in binding["reports"]:
    report_path = PACKET / report["path"]
    require(file_hash(report_path) == report["sha256"], f"JUnit digest differs: {report['path']}")
    xml = ET.parse(report_path).getroot()
    require(xml.attrib.get("name") == report["suite"], f"JUnit suite differs: {report['suite']}")
    for field in ("tests", "failures", "errors", "skipped"):
        require(int(xml.attrib.get(field, "0")) == report[field], f"JUnit {field} differs: {report['suite']}")
    manifest_path = next((p for p in artifact_map if report["suite"] in p), None)
    require(manifest_path is not None, f"JUnit report absent from capture manifest: {report['suite']}")
    require(artifact_map[manifest_path] == report["sha256"], f"capture manifest JUnit digest differs: {report['suite']}")

event_xml = ET.parse(PACKET / "capture/event-store-api-contract.xml").getroot()
event_cases = {case.attrib.get("name") for case in event_xml.findall("testcase")}
require(
    "event store API borrows append buffers and transfers independent read owners" in event_cases,
    "event-store API contract test is missing from the exact-candidate report",
)
security_xml = ET.parse(PACKET / "capture/security-api-ownership-contract.xml").getroot()
security_cases = {case.attrib.get("name") for case in security_xml.findall("testcase")}
require(
    len(security_cases) == 3 and all(case is not None for case in security_cases),
    "security API contract report does not contain all three cases",
)

decision_path = PACKET / "comparison/decision.json"
decision = json.loads(decision_path.read_text(encoding="utf-8"))
require(file_hash(decision_path) == binding["comparison_decision_sha256"], "comparison decision digest differs")
require(decision["run_id"] == binding["capture_run_id"], "comparison run ID differs")
require(decision["decision_type"] == "TransformedTargetComparisonOnly", "comparison type differs")
require(decision["comparison_result"] == "Passed", "canonical comparison did not pass")
require(decision["promotion_eligible"] is False, "transformed evidence became promotion-eligible")
require(decision["decisions"]["publication"] == "Pending", "publication status changed")
require(decision["decisions"]["integration"] == "Unverified", "integration status changed")

baseline = json.loads((PACKET / "baseline/target-baseline-binding.json").read_text(encoding="utf-8"))
require(baseline["baseline_run_id"] == binding["published_target_baseline_run"], "published target run differs")
require(baseline["original_target_commit"] == manifest["git"]["target_commit"], "original target commit differs")
require(baseline["tested_target_commit"] == "7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6", "tested target commit differs")
require(baseline["archive_readback_verified"] is True, "published baseline read-back is unverified")

prior_sums = PACKET / "prior-review/t168-independent-review-final-SHA256SUMS.txt"
for line in prior_sums.read_text(encoding="utf-8").splitlines():
    digest, name = line.split(" *", 1)
    copied = PACKET / "prior-review" / name
    require(file_hash(copied) == digest.lower(), f"copied prior reviewer artifact digest differs: {name}")

with (PACKET / "prior-review/t168-independent-review-response-completed.csv").open(
    newline="", encoding="utf-8-sig"
) as stream:
    prior_rows = {row["usage_id"]: row for row in csv.DictReader(stream)}
require(FOCUSED_IDS.issubset(prior_rows), "one or more focused rows are absent from the prior response")
require(len(prior_rows) == 348, "prior reviewer response no longer has 348 rows")
require(
    sum(row["reviewer_disposition"] == "Accepted with limitations" for row in prior_rows.values()) == 228,
    "prior accepted-with-limitations tally differs",
)
require(sum(row["reviewer_disposition"] == "Unresolved" for row in prior_rows.values()) == 120, "prior unresolved tally differs")
removal_rows = list(csv.DictReader((PACKET / "prior-review/removed-passkey-usage-review-completed.csv").open(encoding="utf-8-sig", newline="")))
require(len(removal_rows) == 6, "prior removed-path response no longer has six rows")
require(all(row["reviewer_disposition"] == "Accepted with limitations" for row in removal_rows), "prior removed-path disposition changed")

for usage_id in FOCUSED_IDS:
    row = prior_rows[usage_id]
    source_path = row["candidate_source_path"]
    expected_source_hash = row["candidate_source_sha256"]
    if source_path:
        current_bytes = git_bytes(candidate, source_path)
        prior_bytes = git_bytes(prior_candidate, source_path)
        require(sha256(current_bytes) == expected_source_hash, f"candidate source hash differs for {usage_id}")
        require(sha256(prior_bytes) == expected_source_hash, f"prior source hash differs for {usage_id}")

review_template = list(csv.DictReader((PACKET / "review-response-template.csv").open(encoding="utf-8-sig", newline="")))
require({row["usage_id"] for row in review_template} == FOCUSED_IDS, "focused response template row set differs")
require(348 - len(review_template) == 340, "carry-forward count differs")
require(all(not row["reviewer_disposition"] and not row["reviewer_rationale"] for row in review_template), "template contains reviewer findings")

supplement_index = json.loads((PACKET / "supplement-index.json").read_text(encoding="utf-8"))
require({row["usage_id"] for row in supplement_index["rows"]} == (FOCUSED_IDS - {
    "U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001",
    "U-CRYPTO-AES-GCM-API-001",
    "U-CRYPTO-HMAC-API-001",
    "U-SEC-MASTER-SEED-GENERATOR-API-001",
}), "supplement index row set differs")
for directory, verifier in SUPPLEMENT_VERIFIERS.items():
    path = EVIDENCE / directory / verifier
    sums_path = path.parent / "SHA256SUMS.txt"
    index_row = next(row for row in supplement_index["rows"] if row["evidence"] == directory)
    require(file_hash(sums_path) == index_row["sha256_sums_digest"], f"supplement checksum manifest changed: {directory}")
    result = subprocess.run(
        [sys.executable, "-B", str(path)],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    require(result.returncode == 0, f"supplement verification failed ({directory}): {result.stdout.strip()}")

sum_path = PACKET / "SHA256SUMS.txt"
expected_sums: dict[str, str] = {}
for line in sum_path.read_text(encoding="utf-8").splitlines():
    if line.strip():
        digest, rel = line.split("  ", 1)
        expected_sums[rel.replace("\\", "/")] = digest.lower()
actual_files = {
    path.relative_to(PACKET).as_posix()
    for path in PACKET.rglob("*")
    if path.is_file() and path != sum_path
}
require(actual_files == set(expected_sums), "packet checksum file list differs")
for rel, digest in expected_sums.items():
    require(file_hash(PACKET / rel) == digest, f"packet checksum mismatch: {rel}")

print("PASS: candidate/tree, exact capture, source delta and two API JUnit reports are bound")
print("PASS: transformed-target comparison passed; promotion remains disabled")
print("PASS: four 9972 supplement verifiers pass and their source bindings carry forward unchanged")
print("PASS: prior 348-row review, eight-row blank addendum template and packet checksums are valid")
