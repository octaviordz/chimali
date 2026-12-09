#!/usr/bin/env python3
"""Verify the focused T168 platform lock reviewer packet."""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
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

    binding = json.loads((PACKET / "candidate-binding.json").read_text(encoding="utf-8"))
    commit = binding["candidate_commit"]
    if binding["schema"] != "T168PlatformLockContractReviewV1":
        fail("unexpected packet schema")
    if git("rev-parse", f"{commit}^{{tree}}") != binding["candidate_tree"]:
        fail("candidate tree does not match its commit binding")
    for source in binding["sources"]:
        packet_path = PACKET / source["packet_path"]
        candidate = subprocess.check_output(
            ["git", "-C", str(REPO), "show", f"{commit}:{source['candidate_path']}"]
        )
        digest = hashlib.sha256(candidate).hexdigest()
        if digest != source["sha256"] or sha256(packet_path) != digest:
            fail(f"source is not bound to candidate: {source['candidate_path']}")

    report = binding["report"]
    report_path = PACKET / report["packet_path"]
    if sha256(report_path) != report["sha256"]:
        fail("JUnit report hash mismatch")
    root = ET.parse(report_path).getroot()
    if root.attrib.get("name") != report["suite"]:
        fail("wrong JUnit suite name")
    if int(root.attrib.get("tests", "0")) != report["tests"]:
        fail("JUnit case count mismatch")
    if any(int(root.attrib.get(key, "0")) != 0 for key in ("failures", "errors", "skipped")):
        fail("JUnit failures, errors, and skips must be zero")
    actual_cases = {case.attrib.get("name", "") for case in root.findall("testcase")}
    if not set(report["cases"]).issubset(actual_cases):
        fail("required JUnit case is missing")

    with (PACKET / "review-response-template.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if {row.get("usage_id") for row in rows} != set(binding["rows"]):
        fail("review template must contain exactly the two bound rows")
    reviewer_fields = (
        "reviewer_assertion_adequacy",
        "reviewer_runtime_applicability_and_evidence",
        "reviewer_heap_applicability_and_evidence",
        "reviewer_disposition",
        "reviewer_rationale",
    )
    if any(row.get(field, "").strip() for row in rows for field in reviewer_fields):
        fail("reviewer-owned fields must be blank")
    print("PASS: candidate sources, 4/4 lock tests, response rows, and packet checksums verified")


if __name__ == "__main__":
    main()
