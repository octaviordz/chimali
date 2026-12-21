#!/usr/bin/env python3
"""Verify T.A.'s consolidated T222-T235 response against its sealed inputs."""

from __future__ import annotations

import csv
import hashlib
import io
import subprocess
import zipfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
EVIDENCE = Path(__file__).resolve().parent
ARCHIVE = EVIDENCE / "TA-R1.zip"
EXTRACTED = EVIDENCE / "reviewer-response"
INPUT_BUNDLE = ROOT / "specs/065-security-secret-cleanup/evidence/t181-t188-t207-open-review-bundle-r1-20261216.zip"
EXPECTED_ARCHIVE_SHA256 = "fd9e3d78070d9dac8b4fe42d0ca4cd01c18fa3cb28d618fff1068bbf12c410a6"
EXPECTED_MANIFEST_SHA256 = "86fa2a3d94571b3c732195cdcc9d4327ab6826c3a75b9e1dfff18dcae4ec42df"
EXPECTED_DECISIONS_SHA256 = "8398979bc8c253fac5428fffb0398e585859dc5880f106083f2b611f32536824"
EXPECTED_R4_SHA256 = "60edd99f6e95898a1f694229d8c5b9f276bee96038934700999150250f03501a"
EXPECTED_INPUT_BUNDLE_SHA256 = "baed1fd4ec7554f28aca51ea83a5627242dfd654f6c7f725486b9ed59259cd2f"

CANDIDATES = {
    "eaef3145d3669d46f1f9dfdfabd866c7f7e96f25": "3a9c1b2789fab5910175abe74391f801182b7ace",
    "3bd71ccc3762bb93deb7cd1f6723ad8152c3a30e": "8e1f905542279e8c45a269b9148d6c120b8dc8e1",
    "a1e48ff3e248ef841e744df1e2ea57a92aac147a": "c69607259ee8c5bad5a5cd8d989f09daf3ea61a9",
    "b557e3fb77d94e067648b0b6f5aa756ca71a7229": "78e59f6867df76c68f38dca2b4c0459b5277ba8e",
    "4d986988520e32b9449e62c502d2fe5ec13336da": "33199987dce0c0ec628e3951a9b1bf161c1fcc7e",
    "140a41101169a93719433916ba81d5d4fce0cf97": "c6316e68ee35074034a82f61ac3d6a3667c474d9",
    "a1b632f7969a9102917a71d1482bdab8c9136f30": "bfd6faf48648e0b465748b624e8cb56bac136238",
    "3e25fec8c972ab1b5b0bd40e63ab9cac09663fd6": "e98662e64d7fb21015b9cefb0588541b1cd89bf1",
    "0be6f33caa257dce4947f9464c13d3e8f3302b5b": "17bce5c8deded8e50fbaebe7bd5aa743b3a1053d",
}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_csv(data: bytes) -> tuple[list[str], list[dict[str, str]]]:
    stream = io.StringIO(data.decode("utf-8-sig", errors="strict"), newline="")
    reader = csv.DictReader(stream)
    return list(reader.fieldnames or []), list(reader)


def tree_for(commit: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(ROOT), "rev-parse", f"{commit}^{{tree}}"],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def main() -> None:
    assert ARCHIVE.is_file(), f"missing reviewer archive: {ARCHIVE}"
    archive_bytes = ARCHIVE.read_bytes()
    assert digest(archive_bytes) == EXPECTED_ARCHIVE_SHA256, "reviewer ZIP digest mismatch"
    assert INPUT_BUNDLE.is_file(), "missing sealed R1 input bundle"
    assert digest(INPUT_BUNDLE.read_bytes()) == EXPECTED_INPUT_BUNDLE_SHA256, "input bundle digest mismatch"

    with zipfile.ZipFile(ARCHIVE) as archive:
        assert archive.testzip() is None, "reviewer ZIP CRC failure"
        members = {Path(name).name: archive.read(name) for name in archive.namelist()}
    assert EXTRACTED.is_dir(), "missing preserved extracted response directory"
    manifest_bytes = members["SHA256SUMS.txt"]
    assert digest(manifest_bytes) == EXPECTED_MANIFEST_SHA256, "reviewer manifest digest mismatch"
    manifest_lines = manifest_bytes.decode("ascii").splitlines()
    assert len(manifest_lines) == 15, f"expected 15 manifest entries, got {len(manifest_lines)}"
    expected = {}
    for line in manifest_lines:
        sha, name = line.split("  ", 1)
        assert name not in expected, f"duplicate manifest filename: {name}"
        expected[name] = sha.lower()
    assert set(expected) == set(members) - {"SHA256SUMS.txt"}, "ZIP members differ from manifest"
    for name, sha in expected.items():
        assert digest(members[name]) == sha, f"reviewer artifact hash mismatch: {name}"
        assert (EXTRACTED / name).read_bytes() == members[name], f"preserved extracted response differs: {name}"
        if name.lower().endswith(".csv"):
            fields, rows = read_csv(members[name])
            assert fields, f"CSV has no header: {name}"
            assert all(all((value or "").strip() for value in row.values()) for row in rows), f"blank response cell in {name}"
    assert digest(members["decisions.csv"]) == EXPECTED_DECISIONS_SHA256
    assert digest(members["R4.csv"]) == EXPECTED_R4_SHA256

    decision_fields, decisions = read_csv(members["decisions.csv"])
    assert len(decisions) == 29, f"expected 29 decisions, got {len(decisions)}"
    assert len({(r["batch_task"], r["review_scope"], r["review_row_id"], r["candidate_commit"]) for r in decisions}) == 29
    assert Counter(r["review_scope"] for r in decisions) == {"T181": 14, "T188": 11, "T207": 4}
    for row in decisions:
        assert all(row[field].strip() for field in decision_fields), f"blank reviewer field: {row}"
        assert row["disposition"] == "Accepted with limitations"
        assert row["reviewer_name"] == "T. A."
        assert row["reviewer_role"] == "Independent security reviewer"
        assert row["review_date"] == "2026-12-16"
        assert row["candidate_commit"] in CANDIDATES, f"unexpected candidate: {row['candidate_commit']}"
        assert row["candidate_tree"] == CANDIDATES[row["candidate_commit"]]
    for commit, expected_tree in CANDIDATES.items():
        assert tree_for(commit) == expected_tree, f"local Git tree mismatch for {commit}"

    # R4.csv is a literal mirror of the 12 T231-T235 rows, not an extra decision set.
    r4_fields, r4_rows = read_csv(members["R4.csv"])
    assert r4_fields == decision_fields
    r4_keys = {(r["batch_task"], r["review_scope"], r["review_row_id"], r["candidate_commit"]) for r in r4_rows}
    decisions_by_key = {
        (r["batch_task"], r["review_scope"], r["review_row_id"], r["candidate_commit"]): r for r in decisions
    }
    assert len(r4_rows) == 12
    assert r4_keys <= decisions_by_key.keys()
    assert all(r == decisions_by_key[(r["batch_task"], r["review_scope"], r["review_row_id"], r["candidate_commit"])] for r in r4_rows)
    assert {key[0] for key in r4_keys} == {"T231", "T232", "T233", "T234", "T235"}

    # T224 is referenced by the two search rows already in T225; it contributes no rows.
    _, t224_reference = read_csv(members["T224-reference-only.csv"])
    for row in t224_reference:
        key = ("T225", row["task"], row["review_item_id"], row["candidate_commit"])
        assert key in decisions_by_key, f"T224 reference has no authoritative T225 decision: {key}"
    assert not any(row["batch_task"] == "T224" for row in decisions)

    # The biometric rerun is a separate 3-row overlay on candidate I, not part of the 29.
    _, rerun = read_csv(members["T234-addendum-only.csv"])
    assert len(rerun) == 3
    assert {r["candidate_commit"] for r in rerun} == {"0be6f33caa257dce4947f9464c13d3e8f3302b5b"}
    assert {r["candidate_tree"] for r in rerun} == {CANDIDATES["0be6f33caa257dce4947f9464c13d3e8f3302b5b"]}
    assert {r["review_scope"] for r in rerun} == {"T181", "T188", "T207"}
    assert all(r["disposition"] == "Accepted with limitations" for r in rerun)
    assert all(r["review_row_id"] == "USAGE-U-FIDO-BIOMETRIC-PROMPT-IDENTITY-BOUNDARY-001" for r in rerun)
    assert not any(r["candidate_commit"] == "0be6f33caa257dce4947f9464c13d3e8f3302b5b" and r["batch_task"] == "T234" for r in decisions)

    print("PASS: reviewer ZIP SHA-256, CRC, 15-entry manifest and all artifact hashes")
    print("PASS: 29 unique decisions (T181 14, T188 11, T207 4), reviewer fields and candidate/tree bindings")
    print("PASS: R4 12-row mirror excluded; T224 reference-only rows mapped to T225")
    print("PASS: separate T234 rerun addendum is 3 decisions on candidate 0be6f33c")
    print("PASS: sealed input bundle digest and local Git trees")


if __name__ == "__main__":
    main()
