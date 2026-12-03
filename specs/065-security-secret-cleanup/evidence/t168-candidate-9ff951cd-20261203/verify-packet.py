import csv
import hashlib
import json
import pathlib
import subprocess
import sys

folder = pathlib.Path(__file__).resolve().parent
root = folder.parents[3]
checksum_path = folder / "SHA256SUMS.txt"
errors = []
for line in checksum_path.read_text(encoding="ascii").splitlines():
    try:
        expected, name = line.split("  ", 1)
        relative = pathlib.PurePosixPath(name)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("path escapes packet")
        actual = hashlib.sha256((folder / pathlib.Path(*relative.parts)).read_bytes()).hexdigest()
        if actual != expected:
            errors.append(f"digest mismatch: {name}")
    except Exception as exc:
        errors.append(f"invalid manifest entry: {line}: {exc}")

summary = json.loads((folder / "crosswalk-summary.json").read_text(encoding="utf-8"))
head = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
revision = summary["candidate_commit"]
tree = subprocess.check_output(
    ["git", "-C", str(root), "rev-parse", f"{revision}^{{tree}}"], text=True
).strip()
if summary["candidate_tree"] != tree:
    errors.append("candidate commit tree differs from crosswalk summary")
try:
    subprocess.run(
        ["git", "-C", str(root), "merge-base", "--is-ancestor", revision, head],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=True,
    )
except subprocess.CalledProcessError:
    errors.append("candidate commit is not an ancestor of the review checkout")

with (folder / "t168-independent-review-response-template.csv").open(encoding="utf-8-sig", newline="") as stream:
    rows = list(csv.DictReader(stream))
if len(rows) != 347:
    errors.append(f"expected 347 rows, found {len(rows)}")

reviewer_columns = (
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_disposition",
    "reviewer_rationale",
)
missing_paths = []
for row in rows:
    path = row["candidate_source_path"].replace("\\", "/")
    try:
        blob = subprocess.check_output(
            ["git", "-C", str(root), "show", f"{revision}:{path}"],
            stderr=subprocess.DEVNULL,
        )
    except subprocess.CalledProcessError:
        missing_paths.append(path)
        if row["candidate_source_sha256"]:
            errors.append(f"removed path has a hash: {path}")
        continue
    if hashlib.sha256(blob).hexdigest() != row["candidate_source_sha256"]:
        errors.append(f"candidate blob digest mismatch: {path}")
    for column in reviewer_columns:
        if row[column].strip():
            errors.append(f"reviewer field unexpectedly populated: {row['usage_id']}:{column}")

if len(missing_paths) != summary["source_removed"]:
    errors.append("removed-path count differs from summary")
if sorted(missing_paths) != sorted(summary.get("source_removed_paths", [])):
    errors.append("removed source paths differ from the refreshed crosswalk summary")

print(f"rows={len(rows)} removed={len(missing_paths)} candidate={revision} tree={tree} checkout={head} errors={len(errors)}")
for error in errors:
    print(error, file=sys.stderr)
sys.exit(bool(errors))
