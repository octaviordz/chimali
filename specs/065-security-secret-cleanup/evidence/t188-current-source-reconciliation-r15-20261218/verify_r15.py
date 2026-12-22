#!/usr/bin/env python3
"""Read-only verification for the additive T188 R15 reconciliation."""
from __future__ import annotations

import csv
import hashlib
import subprocess
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent
REPO = Path(__file__).resolve().parents[4]
EVIDENCE = REPO / "specs/065-security-secret-cleanup/evidence"
R14_DIR = EVIDENCE / "t188-current-source-reconciliation-r14-20261218"
R14 = R14_DIR / "t188-candidate-aware-effective-r14.csv"
TA = EVIDENCE / "t206-combined-review-response-ta-20261217"
ELIG = EVIDENCE / "t206-eligibility-addendum-ta-20261217"
ROW = "USAGE-U-FIDO-PAIRED-HOST-SCHEMA-001"
PATH_IN_REPO = "feature/fido2/src/commonMain/sqldelight/com/chimali/fido2/data/database/PairedDevice.sq"
REVIEW_COMMIT = "440009e7017e68c83875e20f07355ad34b4d4b1b"
REVIEW_TREE = "a24825adf4232d35f269575484993177be9f0d91"
HEAD = "8c8dddd564f032ef61031989234a6e0c58d6c09c"
HEAD_TREE = "391f12006850df34403c5d6e980af4f2251a96dc"
BLOB = "fcc6b7cdd30591f84ec5e55e9af8bd035b389bfa"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def check_manifest(folder: Path, manifest_name: str = "SHA256SUMS.txt") -> None:
    for line in (folder / manifest_name).read_text(encoding="utf-8-sig").splitlines():
        digest, name = line.split("  ", 1)
        assert sha(folder / name) == digest, f"{folder.name}/{name}"


def run(*args: str) -> str:
    return subprocess.check_output(args, cwd=REPO, text=True).strip()


def main() -> None:
    check_manifest(OUT)
    check_manifest(R14_DIR)
    assert sha(R14) == "0878fa4223bd3bf2cb66bb04213601dd2b97262b7b291a1c8acdb89f8facb431"
    assert (OUT / "r14-source.csv").read_bytes() == R14.read_bytes()
    assert run("python", str(TA / "verify_response.py"), "--repository", str(REPO))
    assert run("python", str(ELIG / "verify_addendum.py"), "--repository", str(REPO))
    assert run("git", "rev-parse", "HEAD") == HEAD
    assert run("git", "rev-parse", "HEAD^{tree}") == HEAD_TREE
    assert run("git", "rev-parse", f"{REVIEW_COMMIT}^{{tree}}") == REVIEW_TREE
    run("git", "merge-base", "--is-ancestor", REVIEW_COMMIT, HEAD)
    assert run("git", "rev-parse", f"HEAD:{PATH_IN_REPO}") == BLOB
    assert run("git", "rev-parse", f"{REVIEW_COMMIT}:{PATH_IN_REPO}") == BLOB
    assert (REPO / PATH_IN_REPO).read_bytes() == subprocess.check_output(["git", "show", f"HEAD:{PATH_IN_REPO}"], cwd=REPO)

    base = read_csv(OUT / "r14-source.csv")
    result = read_csv(OUT / "t188-candidate-aware-effective-r15.csv")
    assert len(base) == len(result) == 96
    assert list(base[0]) == [k for k in result[0] if k not in ("r15_effective_disposition", "r15_basis")]
    changes = []
    for before, after in zip(base, result):
        assert all(before[k] == after[k] for k in before), before["review_item_id"]
        if before["r14_effective_disposition"] != after["r15_effective_disposition"]:
            changes.append((before, after))
    assert len(changes) == 1
    before, after = changes[0]
    assert before["review_item_id"] == ROW and before["r14_effective_disposition"] == "Unresolved"
    assert after["r15_effective_disposition"] == "Accepted with limitations"
    assert ROW in after["r15_basis"] and REVIEW_COMMIT in after["r15_basis"]
    tally = Counter(r["r15_effective_disposition"] for r in result)
    assert tally == {"Accepted with limitations": 85, "Unresolved": 11}
    overlay = read_csv(OUT / "reviewer-overlay.csv")
    assert len(overlay) == 1 and overlay[0]["row_id"] == ROW
    assert overlay[0]["review_candidate"] == REVIEW_COMMIT and overlay[0]["current_head"] == HEAD
    assert overlay[0]["reviewed_source_blob"] == overlay[0]["current_source_blob"] == BLOB
    print("PASS: manifests, T206 eligibility, exact source identity, byte-preserved R14, one-row additive change; 96 rows = 85 Accepted with limitations / 11 Unresolved / 0 Rejected")


if __name__ == "__main__":
    main()
