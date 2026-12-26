#!/usr/bin/env python3
"""Verify the additive T236 reviewer response and R8 reconciliation."""
from __future__ import annotations

import csv
import hashlib
import subprocess
import sys
import zipfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PACKET = ROOT / "specs/065-security-secret-cleanup/evidence/t181-t188-make-credential-result-copy-failure-review-266def6-20261216"
R7 = ROOT / "specs/065-security-secret-cleanup/evidence/t181-t188-followup-a39d8801-f73e09f6-20261216"
CANDIDATE = "266def6be7a1f282a2e6343c93b9c1fbfc8b1982"
TREE = "a2369b7443c6e3cc43c2e6e26d56372637eec62b"
PARENT = "0be6f33caa257dce4947f9464c13d3e8f3302b5b"
ZIP_SHA = "353b48335995e8025d869487d69ca0a3d3f54cf0bfe477890b06faaa1deea713"
RESPONSE_SHA = "81eeef78a5a7e2acdefe3cbcb11bdaa03486dcf1841126988448b165597f6a33"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(script: Path, *args: str) -> None:
    subprocess.run([sys.executable, str(script), *args], cwd=ROOT, check=True)


def main() -> None:
    response = HERE / "T236-TA.txt"
    assert sha(response) == RESPONSE_SHA, "reviewer canonical response SHA mismatch"
    assert (HERE / "SHA256SUMS.txt").read_text(encoding="ascii") == f"{RESPONSE_SHA}  T236-TA.txt\n"
    packet_zip = PACKET.with_suffix(".zip")
    assert sha(packet_zip) == ZIP_SHA, "review packet ZIP SHA mismatch"
    with zipfile.ZipFile(packet_zip) as zf:
        assert zf.testzip() is None, "review packet ZIP CRC failure"

    # Run the packet's own candidate/source/report verifier and the prior R7 verifier.
    run(PACKET / "verify.py", "--repository", str(ROOT))
    run(R7 / "verify_r7.py", "--repository", str(ROOT))

    commit = subprocess.check_output(["git", "rev-parse", CANDIDATE], cwd=ROOT, text=True).strip()
    tree = subprocess.check_output(["git", "show", "-s", "--format=%T", CANDIDATE], cwd=ROOT, text=True).strip()
    parent = subprocess.check_output(["git", "show", "-s", "--format=%P", CANDIDATE], cwd=ROOT, text=True).strip()
    assert (commit, tree, parent) == (CANDIDATE, TREE, PARENT), "candidate binding mismatch"

    rows = list(csv.DictReader((HERE / "t181-t188-t207-r8-overlay.csv").open(encoding="utf-8", newline="")))
    assert [(r["register"], r["row_id"]) for r in rows] == [
        ("T181", "USAGE-U-FIDO-MAKE-CREDENTIAL-RESULT-OWNER-001"),
        ("T188", "USAGE-U-FIDO-MAKE-CREDENTIAL-RESULT-OWNER-001"),
        ("T207", "USAGE-U-FIDO-MAKE-CREDENTIAL-RESULT-OWNER-001"),
    ], "R8 overlay IDs/order mismatch"
    assert all(r["reviewer_disposition_R8"] == "Accepted with limitations" for r in rows)
    assert all(r["candidate_commit"] == CANDIDATE and r["candidate_tree"] == TREE for r in rows)
    assert "separately recorded" in (HERE / "R8-Reconciliation.md").read_text(encoding="utf-8")

    expected = {
        "T181": ("t181-83-row-current-view-r7.csv", "t181-83-row-current-view-r8.csv", 83, {"Accepted with limitations": 54, "Unresolved": 29}),
        "T188": ("t188-96-row-current-view-r7.csv", "t188-96-row-current-view-r8.csv", 96, {"Accepted with limitations": 51, "Unresolved": 45}),
        "T207": ("t207-136id-ledger-r7.csv", "t207-136id-ledger-r8.csv", 136, {"Accepted with limitations": 89, "Unresolved": 47}),
    }
    for register, (source_name, output_name, total, expected_counts) in expected.items():
        ledger = R7 / source_name
        base_rows = list(csv.DictReader(ledger.open(encoding="utf-8-sig", newline="")))
        view_rows = list(csv.DictReader((HERE / output_name).open(encoding="utf-8-sig", newline="")))
        assert len(base_rows) == total, f"{register} R7 row count changed"
        assert len(view_rows) == total, f"{register} R8 row count changed"
        field = "effective_disposition_after_r7"
        assert all(field in row for row in base_rows), f"{register} has no R7 effective disposition"
        assert [r["review_item_id"] for r in base_rows] == [r["review_item_id"] for r in view_rows], f"{register} row identity/order changed"
        for before, after in zip(base_rows, view_rows, strict=True):
            for key in base_rows[0]:
                assert before[key] == after[key], f"{register}: historical field changed for {before['review_item_id']}: {key}"
            expected_effective = "Accepted with limitations" if before["review_item_id"] == "USAGE-U-FIDO-MAKE-CREDENTIAL-RESULT-OWNER-001" else before[field]
            assert after["effective_disposition_after_r8"] == expected_effective, f"{register}: incorrect effective decision"
            expected_overlay = expected_effective if before["review_item_id"] == "USAGE-U-FIDO-MAKE-CREDENTIAL-RESULT-OWNER-001" else ""
            assert after["r8_followup_disposition"] == expected_overlay, f"{register}: unexpected overlay on row"
        count = Counter(row["effective_disposition_after_r8"] for row in view_rows)
        assert {k: count[k] for k in expected_counts} == expected_counts, f"{register} R8 count mismatch"

    print("PASS: reviewer digest, packet CRC/hash/verifier, R7 preservation, exact candidate binding and three additive R8 decisions")
    print("COUNTS: T181 54/29; T188 51/45; T207 unique union 89/47")


if __name__ == "__main__":
    main()
