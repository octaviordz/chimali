#!/usr/bin/env python3
"""Verify candidate inventory identity, path disposition, and exact Git blob hashes."""

from __future__ import annotations

import hashlib
import csv
import json
import pathlib
import re
import subprocess
import sys

COMMIT = "703dc5e15aa780c0badae3d9ca947f819b348b07"
TREE = "d0b8bf74853fafe0738914872dfbd56e637161af"
PRIOR_T121_INVENTORY = "specs/065-security-secret-cleanup/evidence/candidate-e703-t121-inventory-refresh-20261128/source-inventory.json"


ROOT = pathlib.Path(__file__).resolve().parent
INVENTORY = ROOT / "candidate-source-inventory.json"
SUMMARY = ROOT / "source-inventory-refresh-summary.json"
REVIEW_TEMPLATE = ROOT / "source-inventory-review-template.csv"
OWNER_TEMPLATE = ROOT / "review-response-template.csv"


def candidate_source_like_paths(repo: pathlib.Path) -> set[str]:
    names = subprocess.check_output(["git", "-C", str(repo), "ls-tree", "-r", "--name-only", COMMIT], text=True).splitlines()
    roots = ("app/", "core/", "feature/", "macrobenchmark/")
    suffixes = (".kt", ".java", ".sq", ".proto", ".xml", ".gradle.kts", ".pro", ".properties")
    return {
        p for p in names
        if p.startswith(roots) and p.endswith(suffixes)
        and "/build/" not in p and "/generated/" not in p
    }


def main() -> int:
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--repository", required=True, type=pathlib.Path)
    args = ap.parse_args()
    repo = args.repository.resolve()
    inv = json.loads(INVENTORY.read_text(encoding="utf-8"))
    summary = json.loads(SUMMARY.read_text(encoding="utf-8"))
    errors: list[str] = []
    tree = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{COMMIT}^{{tree}}"], text=True).strip()
    if tree != TREE or inv.get("commit") != COMMIT or inv.get("tree") != TREE:
        errors.append("candidate commit/tree identity mismatch")
    if inv.get("candidate_inventory_status") != "CandidateBoundSnapshot;unmapped additions and reviewer dispositions remain open":
        errors.append("candidate snapshot status missing")
    settings = subprocess.check_output(["git", "-C", str(repo), "show", f"{COMMIT}:settings.gradle.kts"], text=True)
    expected_modules = sorted({m.replace(":", "/") for m in re.findall(r'include\("([^"]+)"\)', settings)})
    if sorted(inv.get("modules", [])) != expected_modules:
        errors.append("module inventory does not match candidate settings.gradle.kts")
    files = inv.get("files", [])
    paths = [f.get("path") for f in files]
    path_set = set(paths)
    if len(path_set) != len(paths):
        errors.append("duplicate candidate file paths")
    expected_paths = candidate_source_like_paths(repo)
    if expected_paths - path_set:
        errors.append(f"candidate source files absent from inventory: {sorted(expected_paths - path_set)[:10]}")
    active_usage_ids: set[str] = set()
    for usage in inv.get("usages", []):
        if usage["inventory_file"] not in path_set:
            errors.append(f"active usage references absent file: {usage['usage_id']}")
        if usage["usage_id"] in active_usage_ids:
            errors.append(f"duplicate active usage ID: {usage['usage_id']}")
        active_usage_ids.add(usage["usage_id"])
    removed_ids: set[str] = set()
    for removed in inv.get("candidate_removed_paths", []):
        if removed["path"] in path_set:
            errors.append(f"removed path remains in candidate files: {removed['path']}")
        if removed["candidate_status"] != "RemovedFromCandidate" or removed.get("review_disposition") != "Pending":
            errors.append(f"removal is not explicitly reviewer-pending: {removed['path']}")
        try:
            subprocess.check_output(["git", "-C", str(repo), "cat-file", "-e", f"{COMMIT}:{removed['path']}"], stderr=subprocess.DEVNULL)
            errors.append(f"removed path unexpectedly exists in candidate: {removed['path']}")
        except subprocess.CalledProcessError:
            pass
        for uid in removed.get("usage_ids", []):
            if uid in removed_ids or uid in active_usage_ids:
                errors.append(f"removed usage is duplicate or still active: {uid}")
            removed_ids.add(uid)
    if removed_ids != {u["usage_id"] for u in inv.get("candidate_removed_usages", [])}:
        errors.append("removed path IDs and removed usage records differ")
    proto = next((f for f in files if f["path"] == "core/common/src/main/proto/user_preferences.proto"), {})
    if "not a generated runtime serializer" not in proto.get("rationale", ""):
        errors.append("proto ownership correction missing")
    proto_usage = next((u for u in inv.get("usages", []) if u["usage_id"] == "U-PREF-PROTO-SEED-001"), {})
    if "verifyUserPreferencesProtoSchema" not in proto_usage.get("status", "") or "remain separate and unresolved" not in proto_usage.get("status", ""):
        errors.append("proto schema-vs-runtime limitation missing")
    with REVIEW_TEMPLATE.open(newline="", encoding="utf-8-sig") as stream:
        review_rows = list(csv.DictReader(stream))
    with OWNER_TEMPLATE.open(newline="", encoding="utf-8-sig") as stream:
        owner_rows = list(csv.DictReader(stream))
    owner_ids = {r["usage_id"] for r in owner_rows}
    capture_manifest = json.loads((ROOT / "candidate-run" / "manifest.json").read_text(encoding="utf-8-sig"))
    capture_artifacts = {item["path"]: item["sha256"] for item in capture_manifest.get("artifacts", [])}
    expected_unmapped = {f["path"] for f in files if f.get("candidate_reconciliation_status") == "NewSinceHistoricalInventory;OwnerMappingRequired"}
    if {r.get("source_path") for r in review_rows} != expected_unmapped:
        errors.append("source-inventory review template does not cover exact unmapped additions")
    for row in review_rows:
        if row.get("candidate_commit") != COMMIT or row.get("candidate_tree") != TREE:
            errors.append(f"source-inventory review row identity mismatch: {row.get('source_path')}")
        if any(row.get(key) for key in ("reviewer_disposition", "reviewer_usage_mapping", "reviewer_rationale")):
            errors.append(f"source-inventory reviewer cells must remain blank: {row.get('source_path')}")
        proposed = {value for value in row.get("proposed_owner_usage_ids", "").split(";") if value}
        if proposed - owner_ids:
            errors.append(f"proposed owner IDs absent from candidate review: {row.get('source_path')}")
        report_paths = [value for value in row.get("candidate_report_paths", "").split(";") if value]
        report_hashes = [value for value in row.get("candidate_report_sha256", "").split(";") if value]
        if len(report_paths) != len(report_hashes):
            errors.append(f"candidate report path/hash list lengths differ: {row.get('source_path')}")
        for rel, expected in zip(report_paths, report_hashes):
            report = ROOT / pathlib.PurePosixPath(rel)
            if not report.is_file() or hashlib.sha256(report.read_bytes()).hexdigest() != expected:
                errors.append(f"candidate report missing or hash mismatch: {rel}")
            manifest_path = rel.removeprefix("candidate-run/")
            if capture_artifacts.get(manifest_path) != expected:
                errors.append(f"candidate report is not bound by the capture manifest: {rel}")
        if not row.get("mapping_basis") or not row.get("candidate_report_status"):
            errors.append(f"inventory addition lacks mapping/report status: {row.get('source_path')}")
        if row.get("current_disposition") != "Open" or row.get("proposed_file_disposition") not in ("Open", "Assessed-no-relevant-usage"):
            errors.append(f"inventory addition was auto-dispositioned: {row.get('source_path')}")
        if row.get("proposed_file_disposition") == "Assessed-no-relevant-usage":
            if row.get("source_path") != "app/src/androidTest/kotlin/com/chimali/coverage/RoutineCoverageExcluded.kt":
                errors.append(f"unrecognized proposed no-use disposition: {row.get('source_path')}")
            prior = json.loads(subprocess.check_output(["git", "-C", str(repo), "show", f"{COMMIT}:{PRIOR_T121_INVENTORY}"], text=True))
            prior_file = next((f for f in prior.get("files", []) if f.get("path") == row["source_path"]), None)
            if not prior_file or prior_file.get("sha256") != row.get("source_sha256") or prior_file.get("disposition") != "Assessed-no-relevant-usage":
                errors.append(f"proposed no-use basis is not bound to an identical T121 reviewed source: {row.get('source_path')}")
    for record in files:
        if len(record.get("sha256", "")) != 64:
            errors.append(f"invalid SHA-256: {record.get('path')}")
    # Verify every declared file against its candidate Git blob in one batch.
    requests = "".join(f"{COMMIT}:{p}\n" for p in paths).encode("utf-8")
    proc = subprocess.run(["git", "-C", str(repo), "cat-file", "--batch"], input=requests, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if proc.returncode:
        errors.append(proc.stderr.decode("utf-8", errors="replace"))
    else:
        cursor = 0
        for record in files:
            end = proc.stdout.find(b"\n", cursor)
            if end < 0:
                errors.append("truncated cat-file header")
                break
            header = proc.stdout[cursor:end].decode("ascii", errors="replace").split()
            cursor = end + 1
            if len(header) != 3 or header[1] != "blob":
                errors.append(f"candidate blob missing: {record['path']}")
                break
            size = int(header[2])
            blob = proc.stdout[cursor:cursor + size]
            cursor += size
            if proc.stdout[cursor:cursor + 1] != b"\n":
                errors.append(f"truncated blob: {record['path']}")
                break
            cursor += 1
            if hashlib.sha256(blob).hexdigest() != record["sha256"]:
                errors.append(f"source hash mismatch: {record['path']}")
    if summary.get("candidate_files") != len(files) or summary.get("active_usages") != len(inv.get("usages", [])):
        errors.append("refresh summary counts differ from candidate inventory")
    expected_summary_counts = {
        "candidate_addition_rows_with_proposed_owner_mappings": sum(bool(r.get("proposed_owner_usage_ids")) for r in review_rows),
        "candidate_addition_rows_with_proposed_no_use_disposition": sum(r.get("proposed_file_disposition") == "Assessed-no-relevant-usage" for r in review_rows),
        "candidate_addition_rows_with_direct_capture_reports": sum(bool(r.get("candidate_report_paths")) for r in review_rows),
    }
    for key, expected in expected_summary_counts.items():
        if summary.get(key) != expected:
            errors.append(f"refresh summary count differs from review template: {key}")
    print(f"candidate={COMMIT} tree={tree} files={len(files)} active_usages={len(inv.get('usages', []))} removed={len(inv.get('candidate_removed_paths', []))} unmapped={len(review_rows)} errors={len(errors)}")
    for error in errors:
        print(error, file=sys.stderr)
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
