#!/usr/bin/env python3
"""Refresh candidate-owned source hashes; reviewer-owned columns stay blank."""
import csv, hashlib, json, pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parents[4]
FOLDER = pathlib.Path(__file__).resolve().parent
COMMIT = "a06cf6400fae57c991cbf2a4be97ded66fce269f"
TREE = "aeed8e59a53375f9da513773564584bb4ac2cd26"
csv_path = FOLDER / "t168-independent-review-response-template.csv"
with csv_path.open(encoding="utf-8-sig", newline="") as stream:
    rows = list(csv.DictReader(stream))
changed = unchanged = removed = 0
for row in rows:
    path = row["candidate_source_path"].replace("\\", "/")
    try:
        blob = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{COMMIT}:{path}"], stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        row["candidate_source_sha256"] = ""
        row["source_hash_matches_gap_inventory"] = "False"
        removed += 1
        continue
    digest = hashlib.sha256(blob).hexdigest()
    changed += digest != row["candidate_source_sha256"]
    unchanged += digest == row["candidate_source_sha256"]
    row["candidate_source_sha256"] = digest
    row["source_hash_matches_gap_inventory"] = str(digest == row.get("canonical_inventory_file_sha256", "")).lower()
    for field in ("reviewer_assertion_adequacy", "reviewer_runtime_applicability_and_evidence", "reviewer_heap_applicability_and_evidence", "reviewer_disposition", "reviewer_rationale"):
        row[field] = ""
with csv_path.open("w", encoding="utf-8-sig", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
summary = {"candidate_commit": COMMIT, "candidate_tree": TREE, "rows": len(rows), "source_changed": changed, "source_unchanged": unchanged, "source_removed": removed, "reviewer_dispositions": "All blank; independent reassessment required", "hash_method": "SHA-256 over raw git show bytes", "review_status": "Not completed"}
(FOLDER / "crosswalk-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
print(json.dumps(summary, indent=2))
