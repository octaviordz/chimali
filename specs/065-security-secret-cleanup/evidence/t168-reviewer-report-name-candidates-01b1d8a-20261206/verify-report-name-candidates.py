#!/usr/bin/env python3
"""Generate and verify conservative report-presence candidates for T168 review."""
from __future__ import annotations

import csv
import hashlib
import json
import pathlib
import subprocess
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
EVIDENCE = HERE.parents[0]
ROOT = HERE.parents[3]
PACKET = EVIDENCE / "t168-candidate-01b1d8a-20261206"
RESPONSE_DIR = EVIDENCE / "t168-independent-review-response-01b1d8a-20261206"
OLD_CROSSWALK = EVIDENCE / "t168-reviewer-report-attribution-followup-01b1d8a-20261206" / "unmapped-report-crosswalk.csv"
COMMIT = "01b1d8ac76f4be3e93498b2fcd1b8f995861d1ca"
TREE = "5e9342d1a4030efc643a985853cf1d85e5bce902"
RUN_ID = "ed64c21a-7130-4c12-af91-1b949e1b8076"
CSV_NAME = "candidate-junit-report-name-candidates.csv"
MANIFEST_NAME = "evidence-manifest.json"
SUMS_NAME = "SHA256SUMS.txt"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def read_csv(path: pathlib.Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def build_rows() -> tuple[list[str], list[dict[str, str]], dict[str, str]]:
    actual_tree = git("rev-parse", f"{COMMIT}^{{tree}}").decode().strip()
    if actual_tree != TREE:
        raise ValueError(f"candidate tree mismatch: {actual_tree}")

    packet_manifest = json.loads((PACKET / "candidate-run/manifest.json").read_text(encoding="utf-8"))
    packet_inventory = json.loads((PACKET / "t168-candidate-source-inventory-01b1d8a.json").read_text(encoding="utf-8"))
    if packet_manifest.get("run_id") != RUN_ID:
        raise ValueError("candidate run ID mismatch")
    if packet_inventory.get("commit") != COMMIT or packet_inventory.get("tree") != TREE:
        raise ValueError("candidate source inventory identity mismatch")

    response = {row["usage_id"]: row for row in read_csv(RESPONSE_DIR / "t168-independent-review-response-completed.csv")}
    inventory_rows = {row["usage_id"]: row for row in packet_inventory["usages"]}
    files = {row["path"]: row for row in packet_inventory["files"]}
    artifacts = {row["path"]: row["sha256"] for row in packet_manifest["artifacts"]}
    suites: dict[str, list[dict[str, object]]] = {}
    for suite in packet_manifest["suites"]:
        suites.setdefault(str(suite["suite_name"]).rsplit(".", 1)[-1], []).append(suite)

    already_crosswalked = {row["usage_id"] for row in read_csv(OLD_CROSSWALK)}
    excluded = already_crosswalked | {"U-CLIP-ERROR-001"}
    fields = [
        "usage_id", "candidate_source_path", "candidate_source_sha256",
        "reviewer_disposition_unchanged", "candidate_suite_name", "suite_identity",
        "report_path", "report_sha256", "tests", "executed", "successful",
        "failed", "failures", "errors", "skipped", "attribution_basis", "coverage_claim",
    ]
    out: list[dict[str, str]] = []
    unresolved = [row for row in response.values() if row.get("reviewer_disposition") == "Unresolved" and row.get("matching_suite_count") == "0"]
    for review_row in unresolved:
        usage_id = review_row["usage_id"]
        if usage_id in excluded:
            continue
        usage = inventory_rows.get(usage_id)
        if not usage:
            continue
        source_path = str(usage.get("inventory_file", ""))
        source_record = files.get(source_path)
        source_sha = str(source_record.get("sha256", "")) if source_record else ""
        if not source_path or not source_sha:
            continue
        candidate_blob = git("show", f"{COMMIT}:{source_path}")
        if sha256(candidate_blob) != source_sha or source_sha != review_row.get("candidate_source_sha256"):
            continue

        stem = pathlib.PurePosixPath(source_path).stem
        class_names = {stem, f"{stem}Test", stem.removesuffix("Test")}
        candidates = [suite for name in class_names for suite in suites.get(name, [])]
        # Do not emit an ambiguous suite-name mapping.
        if len(candidates) != 1:
            continue
        suite = candidates[0]
        suite_report = str(suite["suite_identity"]).split("|", 1)[0]
        report_path = "reports/tests/" + suite_report
        expected_report_sha = artifacts.get(report_path)
        report_file = PACKET / "candidate-run" / report_path
        if not expected_report_sha or not report_file.is_file():
            continue
        report_bytes = report_file.read_bytes()
        report_sha = sha256(report_bytes)
        if report_sha != expected_report_sha:
            continue
        xml = ET.fromstring(report_bytes)
        counter_keys = ("tests", "failures", "errors", "skipped")
        if any(xml.attrib.get(key) != str(suite.get(key)) for key in counter_keys):
            continue
        if xml.attrib.get("failures") != "0" or xml.attrib.get("errors") != "0":
            continue
        out.append({
            "usage_id": usage_id,
            "candidate_source_path": source_path,
            "candidate_source_sha256": source_sha,
            "reviewer_disposition_unchanged": "Unresolved",
            "candidate_suite_name": str(suite["suite_name"]),
            "suite_identity": str(suite["suite_identity"]),
            "report_path": report_path,
            "report_sha256": report_sha,
            "tests": str(suite["tests"]),
            "executed": str(suite["executed"]),
            "successful": str(suite["successful"]),
            "failed": str(suite["failed"]),
            "failures": str(suite["failures"]),
            "errors": str(suite["errors"]),
            "skipped": str(suite["skipped"]),
            "attribution_basis": "candidate-source-basename matches unique captured suite class; report digest and XML counters verified",
            "coverage_claim": "None; independent reviewer must assess test relevance and scope",
        })
    out.sort(key=lambda row: (row["usage_id"], row["candidate_suite_name"]))
    return fields, out, {"candidate_commit": COMMIT, "candidate_tree": TREE, "capture_run_id": RUN_ID}


def write_outputs(fields: list[str], rows: list[dict[str, str]], identity: dict[str, str]) -> None:
    csv_path = HERE / CSV_NAME
    with csv_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    manifest = {
        **identity,
        "artifact_type": "reviewer report-presence crosswalk; no coverage conclusion",
        "rows": len(rows),
        "limitations": [
            "Basename correspondence is only a candidate source-to-suite association.",
            "JUnit report presence and passing counters do not prove the reviewer row's full security assertion.",
            "Reviewer dispositions remain unchanged and reviewer-owned.",
        ],
        "artifacts": {
            CSV_NAME: sha256(csv_path.read_bytes()),
            "reviewer-reassessment-request.md": sha256((HERE / "reviewer-reassessment-request.md").read_bytes()),
        },
    }
    (HERE / MANIFEST_NAME).write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    entries = ["  ".join((sha256((HERE / name).read_bytes()), name)) for name in ("README.md", "reviewer-reassessment-request.md", pathlib.Path(__file__).name, CSV_NAME, MANIFEST_NAME)]
    (HERE / SUMS_NAME).write_text("\n".join(entries) + "\n", encoding="utf-8")


def verify() -> None:
    fields, expected_rows, identity = build_rows()
    write_outputs(fields, expected_rows, identity)
    actual_rows = read_csv(HERE / CSV_NAME)
    if actual_rows != expected_rows:
        raise ValueError("generated crosswalk failed round-trip verification")
    manifest = json.loads((HERE / MANIFEST_NAME).read_text(encoding="utf-8"))
    if manifest.get("rows") != len(actual_rows) or manifest.get("artifacts", {}).get(CSV_NAME) != sha256((HERE / CSV_NAME).read_bytes()):
        raise ValueError("crosswalk manifest mismatch")
    for line in (HERE / SUMS_NAME).read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        if sha256((HERE / name).read_bytes()) != digest:
            raise ValueError(f"checksum mismatch: {name}")
    print(f"candidate={COMMIT} run={RUN_ID} crosswalk_rows={len(actual_rows)} report_hashes_verified={len(actual_rows)} reviewer_dispositions_changed=0")


if __name__ == "__main__":
    verify()
