from __future__ import annotations

import argparse
import csv
import hashlib
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--repository", type=Path)
parser.add_argument("--write-manifest", action="store_true")
args = parser.parse_args()
manifest = root / "SHA256SUMS.txt"

if args.write_manifest:
    files = sorted(p for p in root.rglob("*") if p.is_file() and p != manifest)
    manifest.write_text(
        "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root).as_posix()}\n" for p in files),
        encoding="utf-8",
    )

entries: dict[str, str] = {}
for raw in manifest.read_text(encoding="utf-8-sig").splitlines():
    if raw.strip():
        digest, rel = raw.split("  ", 1)
        entries[rel] = digest.lower()
expected_files = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and p != manifest}
if expected_files != set(entries):
    raise SystemExit(f"manifest file set mismatch: missing={sorted(expected_files-set(entries))}, extra={sorted(set(entries)-expected_files)}")
for rel, expected in entries.items():
    if hashlib.sha256((root / rel).read_bytes()).hexdigest() != expected:
        raise SystemExit(f"SHA-256 mismatch: {rel}")

rows = list(csv.DictReader((root / "review-rows.csv").open(encoding="utf-8-sig", newline="")))
template = list(csv.DictReader((root / "review-response-template.csv").open(encoding="utf-8-sig", newline="")))
ids = [r["review_item_id"] for r in rows]
if len(ids) != 4 or len(set(ids)) != 4 or ids != [r["review_item_id"] for r in template]:
    raise SystemExit("review rows and response template must contain the same 4 unique IDs")

reports = sorted((root / "reports").glob("TEST-*.xml"))
if len(reports) != 5:
    raise SystemExit(f"expected 5 reports, found {len(reports)}")
report_totals = {k: 0 for k in ("tests", "failures", "errors", "skipped")}
for report in reports:
    suite = ET.parse(report).getroot()
    for key in report_totals:
        report_totals[key] += int(suite.attrib.get(key, "0"))
if report_totals != {"tests": 26, "failures": 0, "errors": 0, "skipped": 0}:
    raise SystemExit(f"unexpected focused JUnit totals: {report_totals}")

bindings = list(csv.DictReader((root / "source-bindings.csv").open(encoding="utf-8-sig", newline="")))
if len(bindings) != 10:
    raise SystemExit(f"expected 10 source bindings, found {len(bindings)}")
for item in bindings:
    if hashlib.sha256((root / item["packet_path"]).read_bytes()).hexdigest() != item["sha256"]:
        raise SystemExit(f"copied source hash mismatch: {item['repository_path']}")

if args.repository:
    candidate = (root / "candidate-and-run.txt").read_text(encoding="utf-8-sig")
    commit = re.search(r"^Candidate commit: ([0-9a-f]{40})$", candidate, re.MULTILINE).group(1)
    tree = re.search(r"^Candidate tree: ([0-9a-f]{40})$", candidate, re.MULTILINE).group(1)
    actual_tree = subprocess.check_output(["git", "-C", str(args.repository), "rev-parse", f"{commit}^{{tree}}"], text=True).strip()
    if actual_tree != tree:
        raise SystemExit(f"candidate tree mismatch: expected {tree}, got {actual_tree}")
    for item in bindings:
        blob = subprocess.check_output(
            ["git", "-C", str(args.repository), "rev-parse", f"{commit}:{item['repository_path']}"], text=True
        ).strip()
        if blob != item["git_blob"]:
            raise SystemExit(f"Git blob mismatch: {item['repository_path']}")
        content = subprocess.check_output(["git", "-C", str(args.repository), "cat-file", "blob", blob])
        if hashlib.sha256(content).hexdigest() != item["sha256"]:
            raise SystemExit(f"committed source hash mismatch: {item['repository_path']}")

print(f"PASS: {len(entries)} manifest files; {len(ids)} review IDs; {len(bindings)} committed source bindings; 5 reports; 26 tests, 0 failures/errors/skips")
