#!/usr/bin/env python3
"""Verify the sealed T168 candidate 0de1089 review packet (stdlib only)."""
from __future__ import annotations

import csv
import hashlib
import json
import pathlib
import re
import subprocess
import sys


HERE = pathlib.Path(__file__).resolve().parent
REPO = pathlib.Path.cwd().resolve()
EXPECTED_COMMIT = "0de10891578078bb1f527f825dcfa5c97d3b78af"
EXPECTED_TREE = "1a6f7faf618622be1eddb57a4f1a0a307ff0ef37"
EXPECTED_RUN = "b76b4403-79e7-4523-8cb9-e3eb2fed0d7c"
EXPECTED_TARGET = "f1fd56baf8641cea99edc7fafa8725fdda21044c"
EXPECTED_HARNESS = "72d7c2a363a380a006cbf4a086602cdb9892bfe6"
REVIEWER_COLUMNS = (
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_disposition",
    "reviewer_rationale",
)
EXPECTED_DELTA = {
    "core/common/src/main/proto/user_preferences.proto",
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/GetUserConsentUseCase.kt",
    "core/common/src/commonMain/kotlin/com/chimali/core/common/result/DomainError.kt",
    "core/common/src/commonMain/kotlin/com/chimali/core/common/result/Outcome.kt",
    "core/common/src/commonTest/kotlin/com/chimali/core/common/result/DomainErrorPrivacyTest.kt",
    "core/common/src/commonTest/kotlin/com/chimali/core/common/result/FunctionalCatchingPrivacyTest.kt",
    "app/src/androidTest/kotlin/com/chimali/MainActivityForegroundOwnerLifecycleTest.kt",
}
EXPECTED_AFFECTED = {
    "U-APP-FOREGROUND-SESSION-001",
    "U-CONSENT-USECASE-001",
    "U-CORE-DOMAIN-ERROR-MODEL-001",
    "U-CORE-FUNCTIONAL-CATCHING-001",
    "U-CORE-OUTCOME-ERROR-CAUSE-001",
    "U-PREF-PROTO-SEED-001",
}


def fail(message: str) -> None:
    raise ValueError(message)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_json(path: pathlib.Path):
    return json.loads(path.read_text(encoding="utf-8"))


def git_blob(commit: str, path: str) -> bytes:
    result = subprocess.run(
        ["git", "show", f"{commit}:{path}"],
        cwd=REPO,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode:
        fail(f"cannot read Git blob {commit}:{path}: {result.stderr.decode(errors='replace')}")
    return result.stdout


def split_values(value: str) -> list[str]:
    return [part.strip() for part in re.split(r"\s*\|\s*|\s*;\s*", value or "") if part.strip()]


def verify_packet_manifest() -> int:
    checksum_file = HERE / "SHA256SUMS.txt"
    if not checksum_file.is_file():
        fail("SHA256SUMS.txt is missing")
    expected = {}
    for line in checksum_file.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if not match:
            fail(f"malformed checksum line: {line}")
        rel = pathlib.PurePosixPath(match.group(2))
        if rel.is_absolute() or ".." in rel.parts or rel.as_posix() == "SHA256SUMS.txt":
            fail(f"unsafe or self-referential checksum path: {rel}")
        expected[rel.as_posix()] = match.group(1)
    actual_paths = {
        p.relative_to(HERE).as_posix()
        for p in HERE.rglob("*")
        if p.is_file() and p != checksum_file
    }
    if actual_paths != set(expected):
        fail(
            f"checksum manifest coverage differs: missing={sorted(actual_paths-set(expected))[:5]} "
            f"extra={sorted(set(expected)-actual_paths)[:5]}"
        )
    for rel, expected_hash in expected.items():
        if digest((HERE / pathlib.PurePosixPath(rel)).read_bytes()) != expected_hash:
            fail(f"SHA-256 mismatch: {rel}")
    return len(expected)


def main() -> int:
    checksum_count = verify_packet_manifest()
    run_dir = HERE / "candidate-run"
    manifest_path = run_dir / "manifest.json"
    manifest_bytes = manifest_path.read_bytes()
    manifest = json.loads(manifest_bytes)
    if manifest.get("run_id") != EXPECTED_RUN:
        fail("run ID mismatch")
    git = manifest.get("git", {})
    if (git.get("source_commit"), git.get("source_tree"), git.get("target_commit")) != (
        EXPECTED_COMMIT,
        EXPECTED_TREE,
        EXPECTED_TARGET,
    ):
        fail("manifest candidate or target identity mismatch")
    harness = manifest.get("harness", {})
    if harness.get("revision") != EXPECTED_HARNESS or not harness.get("clean"):
        fail("trusted harness identity or clean-state mismatch")
    if not manifest.get("artifacts"):
        fail("manifest artifact list is empty")
    for artifact in manifest["artifacts"]:
        rel = pathlib.PurePosixPath(artifact["path"])
        if rel.is_absolute() or ".." in rel.parts:
            fail(f"unsafe run artifact path: {rel}")
        path = run_dir / pathlib.Path(*rel.parts)
        if not path.is_file() or digest(path.read_bytes()) != artifact["sha256"]:
            fail(f"run artifact absent or digest mismatch: {rel}")

    decision = load_json(HERE / "comparison" / "decision.json")
    if decision.get("run_id") != EXPECTED_RUN or decision.get("manifest_digest") != digest(manifest_bytes):
        fail("comparison decision is not bound to the captured run manifest")
    if decision.get("decision_type") != "TransformedTargetComparisonOnly":
        fail("decision is not comparison-only transformed-target evidence")
    decisions = decision.get("decisions", {})
    wanted = {
        "collection": "Complete",
        "tests": "Passed",
        "floors": "Passed",
        "comparison_compatibility": "Compatible",
        "regression": "Passed",
        "publication": "Pending",
        "integration": "Unverified",
    }
    if any(decisions.get(k) != v for k, v in wanted.items()):
        fail(f"unexpected comparison decision statuses: {decisions}")
    if decision.get("promotion_eligible") is not False or decision.get("comparison_result") != "Passed":
        fail("comparison result or promotion eligibility is inconsistent")

    proof = load_json(run_dir / "removed-module-proof.json")
    if (
        proof.get("candidate_commit") != EXPECTED_COMMIT
        or proof.get("candidate_tree") != EXPECTED_TREE
        or proof.get("target_original_commit") != EXPECTED_TARGET
        or proof.get("removed_modules", [{}])[0].get("module_path") != ":core:bluetooth"
        or proof.get("removed_modules", [{}])[0].get("disposition") != "RemovedFromCandidate"
    ):
        fail("removed-module proof is not bound to this candidate and target")

    inventory = load_json(HERE / "t168-candidate-source-inventory.json")
    if (inventory.get("commit"), inventory.get("tree")) != (EXPECTED_COMMIT, EXPECTED_TREE):
        fail("source inventory candidate identity mismatch")
    if len(inventory.get("files", [])) != 731 or len(inventory.get("usages", [])) != 637:
        fail("source inventory file or usage count changed")
    hashes = {}
    for item in inventory["files"]:
        path = item["path"]
        actual = digest(git_blob(EXPECTED_COMMIT, path))
        if actual != item.get("sha256"):
            fail(f"source inventory digest mismatch: {path}")
        hashes[path] = actual

    delta = load_json(HERE / "candidate-source-delta.json")
    if delta.get("candidate_commit") != EXPECTED_COMMIT or delta.get("candidate_tree") != EXPECTED_TREE:
        fail("source delta candidate identity mismatch")
    delta_paths = {item["path"] for item in delta.get("changed_paths", [])}
    if delta_paths != EXPECTED_DELTA:
        fail(f"unexpected source delta paths: {sorted(delta_paths)}")
    if set(delta.get("affected_usage_ids", [])) != EXPECTED_AFFECTED:
        fail("candidate source delta affected usage IDs changed")
    for item in delta["changed_paths"]:
        path = item["path"]
        if digest(git_blob(EXPECTED_COMMIT, path)) != item["candidate_sha256"]:
            fail(f"candidate source delta digest mismatch: {path}")

    template = HERE / "t168-independent-review-response-template.csv"
    with template.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None or not set(REVIEWER_COLUMNS).issubset(reader.fieldnames):
            fail("review template lacks reviewer-owned columns")
        rows = list(reader)
    if len(rows) != 348:
        fail(f"review template has {len(rows)} rows, expected 348")
    for row in rows:
        if any((row.get(column) or "").strip() for column in REVIEWER_COLUMNS):
            fail(f"reviewer field is already populated for {row.get('usage_id')}")
        source_path = row.get("candidate_source_path", "")
        if source_path and row.get("candidate_source_sha256") != hashes.get(source_path, digest(git_blob(EXPECTED_COMMIT, source_path))):
            fail(f"candidate source binding mismatch for {row.get('usage_id')}")
        for source_path in split_values(row.get("matching_test_source_paths", "")):
            if digest(git_blob(EXPECTED_COMMIT, source_path)) not in split_values(
                row.get("matching_test_source_path_sha256", "")
            ):
                fail(f"test source digest mismatch for {row.get('usage_id')}: {source_path}")
        report_paths = split_values(row.get("matching_report_paths", ""))
        report_hashes = split_values(row.get("matching_report_sha256", ""))
        if len(report_paths) != len(report_hashes):
            fail(f"report path/hash count mismatch for {row.get('usage_id')}")
        for report_path, expected_hash in zip(report_paths, report_hashes):
            path = run_dir / pathlib.Path(*pathlib.PurePosixPath(report_path).parts)
            if not path.is_file() or digest(path.read_bytes()) != expected_hash:
                fail(f"report digest mismatch for {row.get('usage_id')}: {report_path}")

    binding = load_json(HERE / "target-baseline-binding.json")
    if (
        binding.get("original_target_commit") != EXPECTED_TARGET
        or binding.get("tested_target_tree") != "8830363360905650fdf8206b1e5f30a6b8a4d62c"
        or binding.get("refresh_method") != "OwnerReviewedAgp951TransformedTargetRefresh"
    ):
        fail("published target baseline binding mismatch")
    index = HERE / "target-baseline-current.json"
    if digest(index.read_bytes()) != binding.get("current_index_sha256"):
        fail("published target baseline index digest mismatch")
    index_record = load_json(index)
    expected_index_identity = ("5826020c-430c-4dc2-82cd-3bee8014a5ae", EXPECTED_TARGET, "3a41f6da4b81d7d16e3d90afad6f1b0c9d881487", "7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6", "8830363360905650fdf8206b1e5f30a6b8a4d62c", "TransformedTargetComparison", "OwnerReviewedAgp951TransformedTargetRefresh")
    actual_index_identity = (index_record.get("run_id"), index_record.get("target_commit"), index_record.get("target_tree"), index_record.get("tested_commit"), index_record.get("tested_tree"), index_record.get("provenance"), index_record.get("refresh_method"))
    if actual_index_identity != expected_index_identity:
        fail("published target baseline index identity mismatch")
    if proof.get("target_tested_commit") != index_record.get("tested_commit") or proof.get("target_tested_tree") != index_record.get("tested_tree"):
        fail("removed-module proof does not bind the published transformed target")
    target_inventory = HERE / "target-inventory.json"
    target_counters = HERE / "target-counters.json"
    if digest(target_inventory.read_bytes()) != binding.get("target_inventory_sha256"):
        fail("published target inventory digest mismatch")
    if digest(target_counters.read_bytes()) != binding.get("target_counters_sha256"):
        fail("published target counters digest mismatch")
    if proof.get("target_inventory_digest") != binding.get("target_inventory_sha256") or proof.get("target_counters_digest") != binding.get("target_counters_sha256"):
        fail("removed-module proof does not bind the published target inventory and counters")

    print(
        f"PASS: packet files={checksum_count}; run artifacts={len(manifest['artifacts'])}; "
        f"inventory files=731; usages=637; review rows=348; reviewer cells blank; "
        "comparison=TransformedTargetComparisonOnly; promotion_eligible=false"
    )
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:  # Report a single actionable failure.
        print(f"FAIL: {error}", file=sys.stderr)
        sys.exit(1)
