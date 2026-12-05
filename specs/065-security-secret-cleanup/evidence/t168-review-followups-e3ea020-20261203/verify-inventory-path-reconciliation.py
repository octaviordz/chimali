#!/usr/bin/env python3
"""Validate the author-side path crosswalk without changing reviewer artifacts."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import subprocess
from collections import Counter
from pathlib import Path
from typing import Any


EXPECTED_COMMIT = "e3ea020ad9e2610af0a0d21e9754615f0ec18751"
EXPECTED_TREE = "53b4aa7e157181780fe75cd285e9dd16c8838448"
REVIEW_FIELDS = (
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_disposition",
    "reviewer_rationale",
)
EXPECTED_MAPPINGS = {
    "U-FIDO-HMAC-OWNER-TEST-001": {
        "review_usage_id": None,
        "historical_path": "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessorZeroingTest.kt",
        "observed_inventory_previous_path": "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessorZeroingTest.kt",
        "observed_inventory_path_relation": "Replaced by the credential-bound HMAC deriver cleanup tests; this path change does not by itself establish equivalent hmac-secret behavior.",
        "candidate_path": "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/CredentialBoundHmacDeriverZeroingTest.kt",
        "candidate_sha256": "a168c6174daa1f72659c430dce190f47e6411ef36d93775e365ab0aee24f9079",
        "relation": "Replaced; the test covers the local credential-bound derivation helper and does not establish CTAP2 hmac-secret protocol coverage.",
        "candidate_symbol": "CredentialBoundHmacDeriverZeroingTest",
        "candidate_scope": "Synthetic host tests for local credential-bound PRF derivation and owned-buffer cleanup.",
        "observed_inventory_symbol": "HmacSecretProcessorZeroingTest",
        "observed_inventory_revision": "3b349c903db7fa495133d29e71d9ebc802980ef0 tree ea09d615a0386bf9ac4aef64b3356173d00e0774; exact-candidate test-source usage matched to passing host XML in evidence/fido-test-usage-crosswalk-candidate-3b349c-20261122.md",
    },
    "U-FIDO-HMAC-PROCESSOR-OWNER-001": {
        "review_usage_id": "U-FIDO-HMAC-PROCESSOR-OWNER-001",
        "historical_path": "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessor.kt",
        "observed_inventory_previous_path": "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessor.kt",
        "observed_inventory_path_relation": "Replaced by credential-bound HMAC derivation; reviewer must inspect request validation, key binding, signing integration, and cleanup on this candidate.",
        "candidate_path": "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/CredentialBoundHmacDeriver.kt",
        "candidate_sha256": "46259c0aa9710bb5315208198e8e6b6bc08edfddc2c87fc21e0ac9d9223489a0",
        "relation": "Replaced by a local credential-bound PRF derivation helper; it is not a CTAP2 hmac-secret protocol implementation.",
        "candidate_symbol": "CredentialBoundHmacDeriver.derive",
        "candidate_scope": "Derives local credential-bound PRF material; request validation, protocol integration, live CTAP2/HID behavior, and production R8 remain separate unresolved claims.",
        "observed_inventory_symbol": "HmacSecretProcessor.process and buildAuthDataExtensions",
        "observed_inventory_revision": "dirty exploratory worktree; source reviewed 2026-11-15",
    },
    "U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001": {
        "review_usage_id": "U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001",
        "historical_path": "feature/fido2/src/macrobenchmark/kotlin/com/chimali/fido2/performance/CredentialListScrollBenchmark.kt",
        "observed_inventory_previous_path": None,
        "observed_inventory_path_relation": None,
        "candidate_path": "macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt",
        "candidate_sha256": "b7be8cb1fc9f1750a17ea08e5ce1a53eab26428ead0957062e9ec7c83c25f36f",
        "relation": "Moved to the isolated macrobenchmark module; it was not removed from candidate e3ea020.",
        "candidate_symbol": "CredentialListScrollBenchmark",
        "candidate_scope": "Frame timing benchmark; it does not measure credential-text retention or prove cross-device renderer, IME, heap, or production behavior.",
        "observed_inventory_symbol": "CredentialListScrollBenchmark.kt synthetic fixture and rendering-boundary owner",
        "observed_inventory_revision": "dirty exploratory worktree; source changed/reviewed 2026-11-17",
    },
}


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def verify_payload(
    repo: Path,
    manifest: dict[str, Any],
    inventory_bytes: bytes,
    review_bytes: bytes,
    *,
    expected_commit: str = EXPECTED_COMMIT,
    expected_tree: str = EXPECTED_TREE,
) -> list[str]:
    errors: list[str] = []
    candidate = manifest.get("candidate", {})
    review = manifest.get("review", {})

    if manifest.get("schema_version") != 1:
        errors.append("unsupported schema_version")
    if candidate.get("commit") != expected_commit:
        errors.append("candidate commit does not match the reviewed candidate")
    if candidate.get("tree") != expected_tree:
        errors.append("candidate tree does not match the reviewed candidate")

    tree_result = _git(repo, "rev-parse", f"{expected_commit}^{{tree}}")
    if tree_result.returncode != 0 or tree_result.stdout.decode().strip() != expected_tree:
        errors.append("candidate commit is unavailable or resolves to a different tree")

    if _sha256(inventory_bytes) != candidate.get("inventory_sha256"):
        errors.append("candidate inventory digest mismatch")
    if _sha256(review_bytes) != review.get("response_sha256"):
        errors.append("completed reviewer response digest mismatch")

    try:
        inventory = json.loads(inventory_bytes)
    except (UnicodeDecodeError, json.JSONDecodeError):
        errors.append("candidate inventory is not valid UTF-8 JSON")
        inventory = {}
    if inventory.get("commit") != expected_commit:
        errors.append("candidate inventory commit mismatch")
    if inventory.get("tree") != expected_tree:
        errors.append("candidate inventory tree mismatch")

    try:
        review_rows = list(csv.DictReader(io.StringIO(review_bytes.decode("utf-8-sig"))))
    except (UnicodeDecodeError, csv.Error):
        errors.append("completed reviewer response is not valid UTF-8 CSV")
        review_rows = []
    expected_rows = review.get("expected_rows")
    if len(review_rows) != expected_rows:
        errors.append(f"review row count mismatch: expected {expected_rows}, found {len(review_rows)}")
    for index, row in enumerate(review_rows, start=2):
        if any(not row.get(field, "").strip() for field in REVIEW_FIELDS):
            errors.append(f"reviewer field is blank at CSV row {index}")
            break
    actual_dispositions = Counter(row.get("reviewer_disposition", "") for row in review_rows)
    if dict(actual_dispositions) != review.get("expected_dispositions"):
        errors.append("review disposition tally mismatch")

    mappings = manifest.get("mappings", [])
    mapping_ids = [mapping.get("inventory_usage_id") for mapping in mappings]
    if len(mapping_ids) != len(set(mapping_ids)) or set(mapping_ids) != set(EXPECTED_MAPPINGS):
        errors.append("crosswalk must contain each pinned usage exactly once")

    inventory_files = {entry.get("path"): entry for entry in inventory.get("files", [])}
    inventory_usages = {entry.get("usage_id"): entry for entry in inventory.get("usages", [])}
    review_by_id: dict[str, list[dict[str, str]]] = {}
    for row in review_rows:
        review_by_id.setdefault(row.get("usage_id", ""), []).append(row)

    for mapping in mappings:
        usage_id = mapping.get("inventory_usage_id")
        expected = EXPECTED_MAPPINGS.get(usage_id)
        if expected is None:
            continue
        for key, value in expected.items():
            if mapping.get(key) != value:
                errors.append(f"{usage_id}: {key} differs from the pinned reconciliation")
        if "reviewer_disposition" in mapping or "reviewer_rationale" in mapping:
            errors.append(f"{usage_id}: author crosswalk must not add reviewer outcomes")

        file_record = inventory_files.get(expected["candidate_path"])
        if not file_record or file_record.get("sha256") != expected["candidate_sha256"]:
            errors.append(f"{usage_id}: candidate inventory path/hash mismatch")
        inventory_usage = inventory_usages.get(usage_id)
        if not inventory_usage or inventory_usage.get("inventory_file") != expected["candidate_path"]:
            errors.append(f"{usage_id}: candidate inventory usage path mismatch")
        else:
            if inventory_usage.get("previous_candidate_inventory_file") != mapping.get("observed_inventory_previous_path"):
                errors.append(f"{usage_id}: previous candidate inventory path mismatch")
            if inventory_usage.get("candidate_inventory_path_relation") != mapping.get("observed_inventory_path_relation"):
                errors.append(f"{usage_id}: candidate path relation mismatch")
            if (
                inventory_usage.get("symbol")
                != mapping.get("observed_inventory_symbol")
                or inventory_usage.get("revision")
                != mapping.get("observed_inventory_revision")
            ):
                errors.append(f"{usage_id}: observed legacy inventory metadata mismatch")

        current_blob = _git(repo, "show", f"{expected_commit}:{expected['candidate_path']}")
        if current_blob.returncode != 0 or _sha256(current_blob.stdout) != expected["candidate_sha256"]:
            errors.append(f"{usage_id}: candidate source blob missing or digest mismatch")
        old_blob = _git(repo, "cat-file", "-e", f"{expected_commit}:{expected['historical_path']}")
        if old_blob.returncode == 0:
            errors.append(f"{usage_id}: historical path unexpectedly exists in the candidate tree")

        reviewer_usage_id = mapping.get("review_usage_id")
        reviewed_row = mapping.get("reviewed_csv_row")
        if reviewer_usage_id is None:
            if reviewed_row is not None:
                errors.append(f"{usage_id}: unexpected reviewer CSV row assertion")
        else:
            matching = review_by_id.get(reviewer_usage_id, [])
            if len(matching) != 1:
                errors.append(f"{usage_id}: reviewer CSV row must exist exactly once")
            elif (
                not reviewed_row
                or matching[0].get("candidate_source_path") != reviewed_row.get("candidate_source_path")
                or matching[0].get("reviewer_disposition") != reviewed_row.get("reviewer_disposition")
                or reviewed_row.get("reviewer_disposition") != "Unresolved"
                or reviewed_row.get("candidate_source_path") != expected["historical_path"]
            ):
                errors.append(f"{usage_id}: reviewer CSV historical path/disposition assertion mismatch")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True, help="Repository containing the frozen candidate commit")
    parser.add_argument("--manifest", type=Path, required=True, help="Author-side path reconciliation JSON")
    args = parser.parse_args()
    manifest_path = args.manifest.resolve()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    repo = args.repo.resolve()
    inventory_path = repo / manifest["candidate"]["inventory_path"]
    review_path = repo / manifest["review"]["response_path"]
    errors = verify_payload(repo, manifest, inventory_path.read_bytes(), review_path.read_bytes())
    if errors:
        print("FAIL: candidate path reconciliation")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PASS: exact e3 candidate commit/tree, inventory hashes, source blobs, historical-path absence, and preserved reviewer rows verified.")
    print("Reviewer disposition remains unchanged: 16 Accepted with limitations, 332 Unresolved; overall Pending.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
