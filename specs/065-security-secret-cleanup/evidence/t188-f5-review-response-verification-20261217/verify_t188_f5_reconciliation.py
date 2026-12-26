from __future__ import annotations
import csv
import subprocess
from pathlib import Path

base = Path(__file__).resolve().parent
def rows(name):
    with (base / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

response = rows("review-response-completed.csv")
effective = rows("t188-candidate-aware-effective-r11.csv")
subset = rows("t188-f5-unresolved-reconciliation-r11.csv")
prior = rows("prior-t188-ledger-r10.csv")
f5_unresolved = {r["review_item_id"] for r in response if r["reviewer_disposition"] == "Unresolved"}
assert len(f5_unresolved) == 37
assert {r["review_item_id"] for r in subset} == f5_unresolved
assert len(subset) == 37
from_response = {r["review_item_id"]: r["reviewer_disposition"] for r in response}
all_effective = {r["review_item_id"]: r["candidate_aware_current_disposition"] for r in effective}
accepted_later = {rid for rid in f5_unresolved if all_effective[rid] == "Accepted with limitations"}
still_open = {rid for rid in f5_unresolved if all_effective[rid] == "Unresolved"}
assert len(accepted_later) == 10 and len(still_open) == 27
assert accepted_later | still_open == f5_unresolved
assert all(from_response[rid] == "Unresolved" for rid in accepted_later | still_open)

prefixes = ("candidate_overlay", "v7r2", "r5_followup", "r6_followup", "r8", "r9", "r10", "t234_rerun_candidate_i")
pairs = set()
for row in prior:
    for prefix in prefixes:
        commit = row.get(prefix + "_candidate_commit", "").strip()
        tree = row.get(prefix + "_candidate_tree", "").strip()
        if not commit:
            continue
        assert tree, (row["review_item_id"], prefix, "missing candidate tree")
        pairs.add((commit, tree))
for commit, expected_tree in pairs:
    resolved = subprocess.check_output(["git", "rev-parse", commit], cwd=base.parents[3], text=True).strip()
    actual_tree = subprocess.check_output(["git", "show", "-s", "--format=%T", commit], cwd=base.parents[3], text=True).strip()
    assert resolved == commit and actual_tree == expected_tree, (commit, expected_tree, actual_tree)
print(f"PASS: f5 unresolved IDs={len(f5_unresolved)}, later bounded acceptances={len(accepted_later)}, still unresolved={len(still_open)}, unique candidate/tree pairs={len(pairs)}")