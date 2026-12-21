#!/usr/bin/env python3
"""Verify the sealed T.A. T249/T258/T259 response against its packets."""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import zipfile
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
RESP = HERE / "reviewer-response"
EXPECTED_ZIP = "f4563b0fcd810c65e180c6481c503cfa167b532e559e0d32ff8dcee3268467d5"
EXPECTED_MANIFEST = "112f62117a36f5627fb208b7d1dcb680253212848dc53c0635f9b2d6be15c57e"
REVIEWER_FIELDS = {
    "reviewer", "reviewer_role", "review_date", "independence_statement",
    "disposition", "assertion_adequacy", "runtime_applicability_and_evidence",
    "heap_applicability_and_evidence", "rationale_and_limitations", "rationale",
    "limitations", "evidence_references", "evidence_mapping_adequacy",
    "scope_and_provenance_assessment",
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return reader.fieldnames or [], list(reader)


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(REPO), *args], text=True).strip()


def compare_response(response: Path, template: Path, key_fields: tuple[str, ...]) -> list[dict[str, str]]:
    response_header, response_rows = read_csv(response)
    template_header, template_rows = read_csv(template)
    assert response_header == template_header, f"column order/header mismatch: {response.name}"
    assert len(response_rows) == len(template_rows), f"row-count mismatch: {response.name}"
    for i, (actual, expected) in enumerate(zip(response_rows, template_rows), 1):
        for key in key_fields:
            assert actual[key] == expected[key], f"{response.name} row {i}: {key} changed"
        for column in template_header:
            if column not in REVIEWER_FIELDS:
                assert actual[column] == expected[column], (
                    f"{response.name} row {i}: immutable packet field {column} changed"
                )
        for column in REVIEWER_FIELDS.intersection(template_header):
            assert actual[column].strip(), f"{response.name} row {i}: blank reviewer field {column}"
        assert actual.get("reviewer", actual.get("reviewer_name", "")).startswith("T. A."), (
            f"{response.name} row {i}: unexpected reviewer identity"
        )
        assert actual.get("independence_statement", "").strip(), (
            f"{response.name} row {i}: missing independence statement"
        )
        assert actual.get("disposition", "") == "Accepted with limitations", (
            f"{response.name} row {i}: unexpected disposition"
        )
        commit = actual.get("candidate_commit", "")
        tree = actual.get("candidate_tree", "")
        assert git("rev-parse", f"{commit}^{{tree}}") == tree, (
            f"{response.name} row {i}: candidate commit/tree mismatch"
        )
    return response_rows


def main() -> None:
    archive = HERE / "TA-review-response.zip"
    assert sha(archive) == EXPECTED_ZIP
    with zipfile.ZipFile(archive) as zf:
        assert zf.testzip() is None
        names = set(zf.namelist())
        assert names == {
            "T249-T181.csv", "T258-T181-T207.csv", "T259-T181.csv",
            "T259-T207.csv", "review-note.md", "SHA256SUMS.txt",
        }
    manifest = RESP / "SHA256SUMS.txt"
    assert sha(manifest) == EXPECTED_MANIFEST
    manifest_entries = 0
    for line in manifest.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        name = name.lstrip("* ")
        assert sha(RESP / name) == digest, f"manifest mismatch: {name}"
        manifest_entries += 1
    assert manifest_entries == 5, f"expected 5 manifest entries, got {manifest_entries}"

    ev = REPO / "specs/065-security-secret-cleanup/evidence"
    t249 = compare_response(RESP / "T249-T181.csv", ev / "t249-independent-review-e3fd48b-api35-20261219/review-response-template.csv", ("review_item_id", "candidate_commit", "candidate_tree"))
    t258 = compare_response(RESP / "T258-T181-T207.csv", ev / "t181-mnemonic-ime-policy-6bc5858-api35-20261218/review-response-template.csv", ("register", "row_id", "candidate_commit", "candidate_tree"))
    t259_181 = compare_response(RESP / "T259-T181.csv", ev / "t181-t207-legacy-api-host-review-20261219/t181-review-response-template.csv", ("register", "review_item_id", "candidate_commit", "candidate_tree"))
    t259_207 = compare_response(RESP / "T259-T207.csv", ev / "t181-t207-legacy-api-host-review-20261219/t207-review-response-template.csv", ("decision_type", "register", "review_item_id", "candidate_commit", "candidate_tree"))

    expected = {
        "T249-T181": {"USAGE-U-SEC065-FIDO-015-HOME-REQUEST-OBSERVER"},
        "T258-T181": {"USAGE-U-FIDO-MNEMONIC-IME-POLICY-001"},
        "T258-T207": {"USAGE-U-FIDO-MNEMONIC-IME-POLICY-001"},
        "T259-T181": {
            "USAGE-U-FIDO-LEGACY-SERVICE-API-OWNER-001",
            "USAGE-U-FIDO-LEGACY-REPOSITORY-API-OWNER-001",
            "USAGE-U-FIDO-CONNECTED-HOST-SCREEN-001",
        },
        "T259-T207": {
            "USAGE-U-FIDO-LEGACY-SERVICE-API-OWNER-001",
            "USAGE-U-FIDO-LEGACY-REPOSITORY-API-OWNER-001",
            "USAGE-U-FIDO-CONNECTED-HOST-SCREEN-001",
        },
    }
    actual = {
        "T249-T181": {r["review_item_id"] for r in t249},
        "T258-T181": {r["row_id"] for r in t258 if r["register"] == "T181"},
        "T258-T207": {r["row_id"] for r in t258 if r["register"] == "T207"},
        "T259-T181": {r["review_item_id"] for r in t259_181},
        "T259-T207": {r["review_item_id"] for r in t259_207},
    }
    assert actual == expected, f"row ID set mismatch: {actual}"
    assert len(t249) + len(t258) + len(t259_181) + len(t259_207) == 9

    # Source-equivalence reports bind prior host results to the 5e1a51 candidate;
    # confirm every recorded source blob is present at that commit. Do not transfer
    # those decisions to the active 6bc58586 candidate.
    for rel in (
        "t181-t207-legacy-api-host-review-20261219/evidence/t181-legacy-service-api-source-equivalence-5e1a51-20261217/candidate-equivalence.json",
        "t181-t207-legacy-api-host-review-20261219/evidence/t181-legacy-repository-source-equivalence-5e1a51-20261217/candidate-equivalence.json",
    ):
        data = json.loads((ev / rel).read_text(encoding="utf-8"))
        c = data["current_candidate"]["commit"]
        for binding in data["source_bindings"]:
            blob = git("rev-parse", f"{c}:{binding['repository_path']}")
            assert blob == binding["candidate_git_blob"], f"source blob mismatch: {binding['repository_path']}"
    print("PASS: ZIP digest/CRC, response manifest, 9 row decisions, immutable packet fields, reviewer fields, eligibility statement, candidate trees and T259 source bindings")
    print("Scope: candidate-specific only; prior execution provenance and all documented limitations remain as reviewed.")


if __name__ == "__main__":
    main()
