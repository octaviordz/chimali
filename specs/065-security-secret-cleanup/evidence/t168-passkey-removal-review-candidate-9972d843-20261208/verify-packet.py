#!/usr/bin/env python3
"""Verify the focused T168 candidate refresh packet and its exact identities."""

import csv
import hashlib
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[3]
CANDIDATE = "9972d843a02d1f924519e8c8f5875feb67ea22d6"
TREE = "e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b"
RUN = "e61b16ac-2fe0-45f9-8a40-47d6dd4c3166"
HARNESS = "72d7c2a363a380a006cbf4a086602cdb9892bfe6"
TARGET = "f1fd56baf8641cea99edc7fafa8725fdda21044c"
EXPECTED_REMOVALS = {
    "U-CORE-PASSKEY-DIAGNOSTIC-OWNER-001",
    "U-CORE-PASSKEY-REPOSITORY-API-001",
    "U-CORE-PASSKEY-SERVICE-API-001",
    "U-CORE-PASSKEY-USECASE-API-001",
    "U-CORE-PASSKEY-ID-DIAGNOSTIC-OWNER-001",
    "U-CORE-PASSKEY-DIAGNOSTIC-TEST-001",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(REPO), *args], check=True, capture_output=True, text=True
    )
    return result.stdout.strip()


def main() -> None:
    manifest_path = ROOT / "candidate-run" / "manifest.json"
    decision_path = ROOT / "comparison" / "decision.json"
    proof_path = ROOT / "candidate-run" / "removed-module-proof.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    decision = json.loads(decision_path.read_text(encoding="utf-8-sig"))
    proof = json.loads(proof_path.read_text(encoding="utf-8-sig"))
    binding = json.loads((ROOT / "target-baseline-binding.json").read_text(encoding="utf-8-sig"))
    inventory_path = ROOT / "target-inventory.json"
    counters_path = ROOT / "target-counters.json"

    assert manifest["run_id"] == RUN
    assert manifest["git"]["source_commit"] == CANDIDATE
    assert manifest["git"]["source_tree"] == TREE
    assert manifest["harness"]["revision"] == HARNESS
    assert manifest["git"]["target_commit"] == TARGET
    assert manifest["decisions"]["collection"] == "Complete"
    assert manifest["decisions"]["tests"] == "Passed"
    assert decision["manifest_digest"] == sha256(manifest_path)
    assert decision["decision_type"] == "TransformedTargetComparisonOnly"
    assert decision["comparison_result"] == "Passed"
    assert decision["promotion_eligible"] is False
    assert decision["decisions"]["floors"] == "Passed"
    assert decision["decisions"]["comparison_compatibility"] == "Compatible"
    assert decision["decisions"]["regression"] == "Passed"
    assert decision["decisions"]["publication"] == "Pending"
    assert decision["decisions"]["integration"] == "Unverified"
    assert proof["candidate_commit"] == CANDIDATE
    assert proof["candidate_tree"] == TREE
    assert proof["target_original_commit"] == TARGET
    assert proof["target_inventory_digest"] == sha256(inventory_path)
    assert proof["target_counters_digest"] == sha256(counters_path)
    assert [entry["module_path"] for entry in proof["removed_modules"]] == [":core:bluetooth"]
    assert binding["archive_readback_verified"] is True
    assert binding["baseline_run_id"] == "5826020c-430c-4dc2-82cd-3bee8014a5ae"
    assert binding["original_target_commit"] == TARGET

    with (ROOT / "removed-passkey-usage-review-template.csv").open(
        newline="", encoding="utf-8-sig"
    ) as stream:
        rows = list(csv.DictReader(stream))
    assert {row["usage_id"] for row in rows} == EXPECTED_REMOVALS
    assert all(row["current_source_present"].lower() == "false" for row in rows)
    assert all(not row["reviewer_disposition"] for row in rows)

    assert git("rev-parse", f"{CANDIDATE}^{{tree}}") == TREE
    for row in rows:
        result = subprocess.run(
            ["git", "-C", str(REPO), "cat-file", "-e", f"{CANDIDATE}:{row['source_path']}"],
            capture_output=True,
            text=True,
        )
        assert result.returncode != 0, f"Removed source unexpectedly exists: {row['source_path']}"

    sums_path = ROOT / "SHA256SUMS.txt"
    listed: set[str] = set()
    for line in sums_path.read_text(encoding="utf-8").splitlines():
        expected, relative = line.split("  ", 1)
        path = ROOT / relative
        assert path.is_file(), f"Missing packet artifact: {relative}"
        assert sha256(path) == expected, f"Digest mismatch: {relative}"
        listed.add(relative.replace("\\", "/"))
    actual = {
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob("*")
        if path.is_file() and path != sums_path
    }
    assert listed == actual, "Checksum manifest does not cover the exact packet file set"

    print(
        "PASS: candidate, capture, transformed comparison, target proof, six removed usages, and packet checksums verified."
    )


if __name__ == "__main__":
    main()
