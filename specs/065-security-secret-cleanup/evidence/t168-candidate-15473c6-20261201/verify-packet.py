import csv
import hashlib
import json
import pathlib
import subprocess
import sys

folder = pathlib.Path(__file__).resolve().parent
root = folder.parents[3]
manifest = folder / "SHA256SUMS.txt"
errors = []
for line in manifest.read_text(encoding="ascii").splitlines():
    try:
        expected, name = line.split("  ", 1)
        actual = hashlib.sha256((folder / name).read_bytes()).hexdigest()
        if actual != expected:
            errors.append(f"digest mismatch: {name}")
    except Exception as exc:
        errors.append(f"invalid manifest entry: {line}: {exc}")
summary = json.loads((folder / "crosswalk-summary.json").read_text(encoding="utf-8"))
revision = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
tree = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD^{tree}"], text=True).strip()
if summary["candidate_commit"] != revision or summary["candidate_tree"] != tree:
    errors.append("candidate identity differs from current checkout")
with (folder / "t168-independent-review-response-template.csv").open(encoding="utf-8-sig", newline="") as stream:
    rows = list(csv.DictReader(stream))
if len(rows) != 347:
    errors.append(f"expected 347 rows, found {len(rows)}")
removed = 0
for row in rows:
    path = row["candidate_source_path"].replace("\\", "/")
    try:
        blob = subprocess.check_output(["git", "-C", str(root), "show", f"{revision}:{path}"])
    except subprocess.CalledProcessError:
        removed += 1
        if row["candidate_source_sha256"]:
            errors.append(f"removed path has a hash: {path}")
        continue
    if hashlib.sha256(blob).hexdigest() != row["candidate_source_sha256"]:
        errors.append(f"candidate blob digest mismatch: {path}")
    if row["reviewer_disposition"].strip():
        errors.append(f"reviewer disposition unexpectedly populated: {row['usage_id']}")
if removed != summary["source_removed"]:
    errors.append("removed-path count differs from summary")
print(f"rows={len(rows)} removed={removed} candidate={revision} tree={tree} errors={len(errors)}")
for error in errors:
    print(error, file=sys.stderr)
sys.exit(bool(errors))
