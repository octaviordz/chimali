import csv
import hashlib
import json
import pathlib
import subprocess

root = pathlib.Path(__file__).resolve().parents[4]
folder = pathlib.Path(__file__).resolve().parent
revision = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
tree = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD^{tree}"], text=True).strip()
csv_path = folder / "t168-independent-review-response-template.csv"
with csv_path.open(encoding="utf-8-sig", newline="") as stream:
    rows = list(csv.DictReader(stream))
changed = unchanged = 0
removed_paths = []
for row in rows:
    path = row["candidate_source_path"].replace("\\", "/")
    try:
        data = subprocess.check_output(["git", "-C", str(root), "show", f"{revision}:{path}"], stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        row["candidate_source_sha256"] = ""
        row["source_hash_matches_gap_inventory"] = "False"
        removed_paths.append(path)
        continue
    digest = hashlib.sha256(data).hexdigest()
    if digest == row["candidate_source_sha256"]:
        unchanged += 1
    else:
        changed += 1
    row["candidate_source_sha256"] = digest
    row["source_hash_matches_gap_inventory"] = str(digest == row.get("canonical_inventory_file_sha256", "")).lower()
    for field in ("reviewer_assertion_adequacy", "reviewer_runtime_applicability_and_evidence", "reviewer_heap_applicability_and_evidence", "reviewer_disposition", "reviewer_rationale"):
        row[field] = ""
with csv_path.open("w", encoding="utf-8-sig", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
summary = {"candidate_commit": revision, "candidate_tree": tree, "rows": len(rows), "source_changed": changed, "source_unchanged": unchanged, "source_removed": len(removed_paths), "source_removed_paths": sorted(removed_paths), "reviewer_dispositions": "All blank; independent reassessment required", "hash_method": "SHA-256 over raw git show bytes", "local_ci": "Passed; not candidate-bound integration coverage"}
(folder / "crosswalk-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
print(json.dumps(summary, indent=2))



