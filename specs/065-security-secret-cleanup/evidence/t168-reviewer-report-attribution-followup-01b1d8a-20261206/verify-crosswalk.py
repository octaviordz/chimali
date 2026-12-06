#!/usr/bin/env python3
"""Verify the T168 report-attribution follow-up crosswalk against sealed evidence."""
from __future__ import annotations

import csv
import hashlib
import json
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent
EVIDENCE = ROOT.parent
PACKET = EVIDENCE / "t168-candidate-01b1d8a-20261206"
MANIFEST = ROOT / "evidence-manifest.json"
SUMS = ROOT / "SHA256SUMS.txt"
EXPECTED_IDS = {
    "U-CTAP-ASSERTION-CREDENTIAL-ID-RESPONSE-001",
    "U-FIDO-BLE-FRAMING-OWNER-001",
    "U-VAULT-CARD-DRAFT-OWNER-001",
    "U-VAULT-DRAFT-TEXT-HELPERS-001",
    "U-VAULT-LEGIBLE-SECRET-RENDERER-001",
    "U-VAULT-MUTABLE-DRAFT-FIELD-001",
    "U-VAULT-NOTE-DRAFT-OWNER-001",
    "U-VAULT-PASSWORD-DETAIL-RENDER-001",
    "U-VAULT-PASSWORD-DRAFT-OWNER-001",
    "U-VAULT-SUBMISSION-HANDOFF-001",
}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def git(*args: str) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout.strip()


def main() -> None:
    if not SUMS.is_file():
        fail("checksum index is missing")
    listed: set[str] = set()
    for line in SUMS.read_text(encoding="utf-8").splitlines():
        parts = line.split(None, 1)
        if len(parts) != 2 or len(parts[0]) != 64:
            fail("malformed checksum entry")
        expected, name = parts[0].lower(), parts[1].strip().lstrip("*")
        if pathlib.PurePath(name).name != name or name == SUMS.name or name in listed:
            fail(f"unsafe or duplicate checksum entry: {name}")
        listed.add(name)
        path = ROOT / name
        if not path.is_file() or digest(path.read_bytes()) != expected:
            fail(f"checksum mismatch: {name}")
    if listed != {p.name for p in ROOT.iterdir() if p.is_file() and p.name != SUMS.name}:
        fail("checksum index does not cover exactly the crosswalk files")

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("schema") != "chimali.t168.unmapped-report-attribution-crosswalk.v1":
        fail("schema mismatch")
    candidate = manifest["candidate"]
    if git("rev-parse", f"{candidate['commit']}^{{tree}}") != candidate["tree"]:
        fail("candidate tree mismatch")

    response_path = EVIDENCE / manifest["reviewerResponse"]["path"]
    response_bytes = response_path.read_bytes()
    if digest(response_bytes) != manifest["reviewerResponse"]["sha256"]:
        fail("reviewer response hash mismatch")
    with response_path.open(encoding="utf-8-sig", newline="") as stream:
        response_rows = {row["usage_id"]: row for row in csv.DictReader(stream)}

    crosswalk_path = ROOT / manifest["crosswalk"]
    crosswalk_bytes = crosswalk_path.read_bytes()
    if digest(crosswalk_bytes) != manifest["crosswalkSha256"]:
        fail("crosswalk hash mismatch")
    with crosswalk_path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != manifest["crosswalkRowCount"] or {row["usage_id"] for row in rows} != EXPECTED_IDS:
        fail("crosswalk row set mismatch")

    for row in rows:
        source_row = response_rows.get(row["usage_id"])
        if source_row is None or source_row["reviewer_disposition"] != "Unresolved":
            fail(f"reviewer response row missing or not unresolved: {row['usage_id']}")
        for key in (
            "candidate_source_path",
            "candidate_source_sha256",
            "matching_suite_count",
            "matching_suite_names",
            "matching_report_paths",
            "reviewer_runtime_applicability_and_evidence",
            "reviewer_rationale",
            "canonical_usage_status",
        ):
            dest = "inventory_status" if key == "canonical_usage_status" else key
            if row[dest] != source_row[key]:
                fail(f"response row field changed in crosswalk: {row['usage_id']} {key}")
        if row["matching_suite_count"] != "0" or row["matching_report_paths"].strip():
            fail(f"crosswalk row is not an unmapped-suite case: {row['usage_id']}")
        source = subprocess.run(
            ["git", "show", f"{candidate['commit']}:{row['candidate_source_path']}"],
            check=True,
            capture_output=True,
        ).stdout
        if digest(source) != row["candidate_source_sha256"]:
            fail(f"candidate source hash mismatch: {row['usage_id']}")

        rel = pathlib.PurePosixPath(row["candidate_report_path"])
        if not rel.as_posix().startswith("candidate-run/reports/") or ".." in rel.parts:
            fail(f"report path is outside sealed candidate reports: {row['usage_id']}")
        report_path = PACKET.joinpath(*rel.parts)
        report_bytes = report_path.read_bytes()
        if digest(report_bytes) != row["candidate_report_sha256"]:
            fail(f"candidate report digest mismatch: {row['usage_id']}")
        root = ET.fromstring(report_bytes)
        suites = root.findall("testsuite") if root.tag == "testsuites" else [root]
        suite_matches = [suite for suite in suites if suite.get("name") == row["suite_name"]]
        if len(suite_matches) != 1:
            fail(f"JUnit suite identity mismatch: {row['usage_id']}")
        suite = suite_matches[0]
        for key in ("tests", "failures", "errors", "skipped"):
            if suite.get(key, "") != row[key]:
                fail(f"JUnit total mismatch: {row['usage_id']} {key}")
        cases = "; ".join(case.get("name", "") for case in suite.findall("testcase"))
        if cases != row["test_case_names"]:
            fail(f"JUnit testcase list mismatch: {row['usage_id']}")

    print(f"candidate={candidate['commit']} rows={len(rows)} exact_candidate_reports={len({r['candidate_report_path'] for r in rows})} errors=0")


if __name__ == "__main__":
    main()
