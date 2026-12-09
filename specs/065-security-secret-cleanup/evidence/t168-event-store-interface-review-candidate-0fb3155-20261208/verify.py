#!/usr/bin/env python3
"""Verify the narrow T168 EventStoreRepository reviewer packet."""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


PACKET = Path(__file__).resolve().parent
REPO = PACKET.parents[3]


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(REPO), *args], text=True).strip()


def main() -> None:
    sums = PACKET / "SHA256SUMS.txt"
    if not sums.is_file():
        fail("SHA256SUMS.txt is missing")
    for line in sums.read_text(encoding="utf-8").splitlines():
        expected, rel = line.split("  ", 1)
        path = PACKET / rel
        if not path.is_file() or sha256(path) != expected:
            fail(f"checksum mismatch: {rel}")

    binding = json.loads((PACKET / "candidate-binding.json").read_text(encoding="utf-8-sig"))
    commit = binding["candidate_commit"]
    if git("rev-parse", f"{commit}^{{tree}}") != binding["candidate_tree"]:
        fail("candidate tree does not match its commit binding")
    if binding["schema"] != "T168EventStoreInterfaceReviewV1":
        fail("unexpected packet schema")

    for source in binding["sources"]:
        packet_path = PACKET / source["packet_path"]
        candidate_bytes = subprocess.check_output(
            ["git", "-C", str(REPO), "show", f"{commit}:{source['candidate_path']}"]
        )
        digest = hashlib.sha256(candidate_bytes).hexdigest()
        if digest != source["sha256"] or sha256(packet_path) != digest:
            fail(f"source is not bound to the candidate: {source['candidate_path']}")

    for report in binding["reports"]:
        path = PACKET / report["packet_path"]
        if sha256(path) != report["sha256"]:
            fail(f"report hash mismatch: {report['packet_path']}")
        root = ET.parse(path).getroot()
        if root.attrib.get("name") != report["suite"]:
            fail(f"wrong JUnit suite: {report['packet_path']}")
        for field in ("failures", "errors", "skipped"):
            if int(root.attrib.get(field, "0")) != 0:
                fail(f"JUnit {field} is nonzero: {report['packet_path']}")
        if int(root.attrib.get("tests", "0")) != report["tests"]:
            fail(f"JUnit test count mismatch: {report['packet_path']}")
        names = {case.attrib.get("name", "") for case in root.findall("testcase")}
        if not set(report["cases"]).issubset(names):
            fail(f"required test case missing: {report['packet_path']}")

    with (PACKET / "review-response-template.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 1 or rows[0].get("usage_id") != "U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001":
        fail("review template must contain exactly the requested row")
    reviewer_fields = (
        "reviewer_assertion_adequacy",
        "reviewer_runtime_applicability_and_evidence",
        "reviewer_heap_applicability_and_evidence",
        "reviewer_disposition",
        "reviewer_rationale",
    )
    if any(rows[0].get(field, "").strip() for field in reviewer_fields):
        fail("reviewer-owned fields must be blank before review")

    print("PASS: candidate source blobs, two exact-candidate JUnit suites, reviewer template, and packet checksums verified")


if __name__ == "__main__":
    main()
