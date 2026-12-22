#!/usr/bin/env python3
"""Create an additive T188 current-source overlay over the immutable R14 view."""
from __future__ import annotations

import csv
import hashlib
import subprocess
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
EVIDENCE = REPO / "specs/065-security-secret-cleanup/evidence"
OUT = Path(__file__).resolve().parent
R14 = EVIDENCE / "t188-current-source-reconciliation-r14-20261218/t188-candidate-aware-effective-r14.csv"
R14_SCRIPT = EVIDENCE / "t188-current-source-reconciliation-r14-20261218/reconcile_r14.py"
TA = EVIDENCE / "t206-combined-review-response-ta-20261217"
ELIG = EVIDENCE / "t206-eligibility-addendum-ta-20261217"
ROW = "USAGE-U-FIDO-PAIRED-HOST-SCHEMA-001"
PATH_IN_REPO = "feature/fido2/src/commonMain/sqldelight/com/chimali/fido2/data/database/PairedDevice.sq"
REVIEW_COMMIT = "440009e7017e68c83875e20f07355ad34b4d4b1b"
REVIEW_TREE = "a24825adf4232d35f269575484993177be9f0d91"
HEAD = "8c8dddd564f032ef61031989234a6e0c58d6c09c"
HEAD_TREE = "391f12006850df34403c5d6e980af4f2251a96dc"
EXPECTED_BLOB = "fcc6b7cdd30591f84ec5e55e9af8bd035b389bfa"


def run(*args: str) -> str:
    return subprocess.check_output(args, cwd=REPO, text=True).strip()


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_t206() -> str:
    combined = run("python", str(TA / "verify_response.py"), "--repository", str(REPO))
    eligibility = run("python", str(ELIG / "verify_addendum.py"), "--repository", str(REPO))
    assert "PASS" in combined and "PASS" in eligibility, (combined, eligibility)
    return combined + "\n" + eligibility


def main() -> None:
    t206_result = verify_t206()
    assert run("git", "rev-parse", "HEAD") == HEAD
    assert run("git", "rev-parse", "HEAD^{tree}") == HEAD_TREE
    run("git", "merge-base", "--is-ancestor", REVIEW_COMMIT, HEAD)
    assert run("git", "rev-parse", f"{REVIEW_COMMIT}^{{tree}}") == REVIEW_TREE
    reviewed_blob = run("git", "rev-parse", f"{REVIEW_COMMIT}:{PATH_IN_REPO}")
    head_blob = run("git", "rev-parse", f"HEAD:{PATH_IN_REPO}")
    assert reviewed_blob == head_blob == EXPECTED_BLOB
    assert (REPO / PATH_IN_REPO).read_bytes() == subprocess.check_output(
        ["git", "show", f"HEAD:{PATH_IN_REPO}"], cwd=REPO
    )

    overlay_path = ELIG / "candidate-specific-eligibility-overlay.csv"
    with overlay_path.open(encoding="utf-8-sig", newline="") as f:
        eligibility = list(csv.DictReader(f))
    eligible = [r for r in eligibility if r["task"] == "T188" and r["review_item_id"] == ROW]
    assert len(eligible) == 1
    e = eligible[0]
    assert (e["candidate_commit"], e["candidate_tree"], e["reviewer"], e["review_date"]) == (
        REVIEW_COMMIT, REVIEW_TREE, "T. A.", "2026-12-17"
    )
    assert e["reviewer_disposition"] == "Accepted with limitations"
    assert e["formal_review_status"] == "Eligible after intake verification"

    decisions_path = TA / "decisions.csv"
    with decisions_path.open(encoding="utf-8-sig", newline="") as f:
        decisions = list(csv.DictReader(f))
    decision = [r for r in decisions if r.get("task") == "T188" and r.get("review_item_id") == ROW]
    assert len(decision) == 1
    d = decision[0]
    assert d["disposition"] == "Accepted with limitations"
    assert d["candidate_commit"] == REVIEW_COMMIT and d["candidate_tree"] == REVIEW_TREE

    r14_bytes = R14.read_bytes()
    r14_hash = hashlib.sha256(r14_bytes).hexdigest()
    assert r14_hash == "0878fa4223bd3bf2cb66bb04213601dd2b97262b7b291a1c8acdb89f8facb431"
    r14_manifest = EVIDENCE / "t188-current-source-reconciliation-r14-20261218/SHA256SUMS.txt"
    for line in r14_manifest.read_text(encoding="utf-8-sig").splitlines():
        digest, name = line.split("  ", 1)
        assert sha(r14_manifest.parent / name) == digest, name
    r14_copy = OUT / "r14-source.csv"
    r14_copy.write_bytes(r14_bytes)
    assert r14_copy.read_bytes() == r14_bytes
    with R14.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
        fieldnames = list(rows[0].keys())
    target = [r for r in rows if r["review_item_id"] == ROW]
    assert len(rows) == 96 and len(target) == 1
    assert target[0]["r14_effective_disposition"] == "Unresolved"
    for r in rows:
        r["r15_effective_disposition"] = r["r14_effective_disposition"]
        r["r15_basis"] = "Carry-forward from immutable R14 current-source view."
    t = target[0]
    t["r15_effective_disposition"] = "Accepted with limitations"
    t["r15_basis"] = (
        f"T206-verified eligible T. A. decision for {ROW} at {REVIEW_COMMIT} / {REVIEW_TREE}; "
        f"reviewed PairedDevice.sq blob {EXPECTED_BLOB} is an ancestor-identical source at current HEAD. "
        "Disposition applies to this T188 row only; no binary or device-run equivalence is inferred."
    )
    output = OUT / "t188-candidate-aware-effective-r15.csv"
    with output.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames + ["r15_effective_disposition", "r15_basis"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    overlay = OUT / "reviewer-overlay.csv"
    with overlay.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "task", "register", "row_id", "review_candidate", "review_tree", "reviewed_source_path",
            "reviewed_source_blob", "current_head", "current_tree", "current_source_blob",
            "eligibility", "reviewer", "review_date", "review_disposition", "prior_r14_disposition",
            "r15_disposition", "evidence_ref", "limitations"
        ], lineterminator="\n")
        writer.writeheader()
        writer.writerow({
            "task": "T188", "register": "T188", "row_id": ROW, "review_candidate": REVIEW_COMMIT,
            "review_tree": REVIEW_TREE, "reviewed_source_path": PATH_IN_REPO, "reviewed_source_blob": EXPECTED_BLOB,
            "current_head": HEAD, "current_tree": HEAD_TREE, "current_source_blob": EXPECTED_BLOB,
            "eligibility": "Eligible after intake verification; T206 verifiers passed",
            "reviewer": "T. A.", "review_date": "2026-12-17", "review_disposition": "Accepted with limitations",
            "prior_r14_disposition": "Unresolved", "r15_disposition": "Accepted with limitations",
            "evidence_ref": "t206-combined-review-response-ta-20261217/decisions.csv; t206-eligibility-addendum-ta-20261217/candidate-specific-eligibility-overlay.csv",
            "limitations": "Logical deletion only; no Android storage/WAL/page/physical-erasure or binary equivalence claim."
        })

    assert sha(R14) == r14_hash
    assert len(rows) == 96
    tally = Counter(r["r15_effective_disposition"] for r in rows)
    assert tally == {"Accepted with limitations": 85, "Unresolved": 11}
    record = OUT / "input-verification.txt"
    record.write_text(
        "T188 R15 additive current-source reconciliation\n"
        f"R14 input SHA-256: {r14_hash}\n"
        f"R14 source bytes preserved: {sha(r14_copy)}\n"
        f"Current candidate: {HEAD}\nCurrent tree: {HEAD_TREE}\n"
        f"Reviewed candidate/tree: {REVIEW_COMMIT} / {REVIEW_TREE}\n"
        f"Reviewed/current source blob: {EXPECTED_BLOB}\n"
        f"T206 combined verification: {t206_result}\n"
        "Review row: USAGE-U-FIDO-PAIRED-HOST-SCHEMA-001; T188; T. A.; 2026-12-17; Accepted with limitations; eligible after intake verification.\n"
        "Current binary/test execution equivalence is not claimed.\n",
        encoding="utf-8",
    )
    print(f"PASS: R14 immutable input sha256={r14_hash}; 96 rows; 85 Accepted with limitations / 11 Unresolved; 0 Rejected")


if __name__ == "__main__":
    main()
