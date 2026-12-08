#!/usr/bin/env python3
"""Verify exact-candidate source and JUnit report attribution for the T168 supplement."""

from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PACKET = ROOT / "specs/065-security-secret-cleanup/evidence/t168-passkey-removal-review-candidate-9972d843-20261208"
REVIEW = ROOT / "specs/065-security-secret-cleanup/evidence/t168-independent-review-response-d441834-20261208/t168-independent-review-response-completed.csv"
COMMIT = "9972d843a02d1f924519e8c8f5875feb67ea22d6"
TREE = "e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b"
RUN = "e61b16ac-2fe0-45f9-8a40-47d6dd4c3166"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def main() -> int:
    data = json.loads((HERE / "crosswalk.json").read_text(encoding="utf-8"))
    candidate = data["candidate"]
    require(candidate == {"commit": COMMIT, "tree": TREE}, "candidate identity mismatch")
    require(subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", f"{COMMIT}^{{tree}}"], text=True).strip() == TREE, "candidate Git tree mismatch")
    require(data["capture"]["runId"] == RUN, "capture run identity mismatch")
    packet_manifest = json.loads((PACKET / "candidate-run/manifest.json").read_text(encoding="utf-8-sig"))
    require(packet_manifest["run_id"] == RUN and packet_manifest["git"]["source_commit"] == COMMIT and packet_manifest["git"]["source_tree"] == TREE, "sealed capture identity mismatch")
    artifacts = {item["path"]: item["sha256"] for item in packet_manifest["artifacts"]}
    prior_rows = {row["usage_id"]: row for row in csv.DictReader(REVIEW.open(encoding="utf-8-sig", newline=""))}

    mapped_case_count = 0
    unique_cases: set[tuple[str, str]] = set()
    for entry in data["mappedRows"]:
        row = prior_rows[entry["usageId"]]
        source_path = entry["sourcePath"]
        require(row["candidate_source_path"].replace("\\", "/") == source_path, f"prior row source mismatch: {entry['usageId']}")
        require(row["reviewer_disposition"] == "Unresolved" and row["matching_suite_count"] == "0", f"unexpected prior reviewer state: {entry['usageId']}")
        source = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{COMMIT}:{source_path}"])
        digest = sha(source)
        require(digest == entry["candidateSourceSha256"] == row["candidate_source_sha256"], f"test source digest mismatch: {entry['usageId']}")
        require(entry["sourceUnchangedFromD441"] is True and entry["d441ReviewerSourceSha256"] == digest, f"cross-candidate source equality mismatch: {entry['usageId']}")
        suite = next((item for item in packet_manifest["suites"] if item["suite_name"] == entry["suiteName"]), None)
        require(suite is not None, f"suite missing from manifest: {entry['suiteName']}")
        require(all(suite.get(key) == value for key, value in entry["suiteCounters"].items()), f"suite counters mismatch: {entry['suiteName']}")
        report_path = entry["reportPath"]
        require(artifacts.get(report_path) == entry["reportSha256"], f"report digest is not bound by capture manifest: {report_path}")
        report = PACKET / "candidate-run" / report_path
        require(report.is_file() and sha(report.read_bytes()) == entry["reportSha256"], f"report file digest mismatch: {report_path}")
        cases = sorted(
            test.attrib.get("name", "")
            for test in ET.parse(report).getroot().iter("testcase")
            if test.attrib.get("classname") == entry["suiteName"]
        )
        require(cases == entry["testCases"], f"test-case mapping mismatch: {entry['usageId']}")
        require(suite["successful"] == len(cases) and suite["failed"] == suite["failures"] == suite["errors"] == suite["skipped"] == 0, f"mapped suite did not pass cleanly: {entry['suiteName']}")
        mapped_case_count += len(cases)
        unique_cases.update((entry["suiteName"], case) for case in cases)

    excluded = data["excludedAttribution"]
    require(len(excluded) == 1, "expected one excluded no-op suite")
    entry = excluded[0]
    source = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{COMMIT}:{entry['sourcePath']}"])
    require(sha(source) == entry["candidateSourceSha256"], "excluded source binding mismatch")
    require(b"appProcessRestartTestId" in source and b"testId() ?: return@runBlocking" in source, "excluded process-restart no-op condition changed")
    require(artifacts.get(entry["reportPath"]) == entry["reportSha256"], "excluded report digest is not candidate-bound")
    excluded_report = PACKET / "candidate-run" / entry["reportPath"]
    excluded_cases = sorted(test.attrib.get("name", "") for test in ET.parse(excluded_report).getroot().iter("testcase") if test.attrib.get("classname") == entry["suiteName"])
    require(excluded_cases == entry["testCases"] and len(excluded_cases) == 2, "excluded no-op suite mapping mismatch")

    sums = HERE / "SHA256SUMS.txt"
    expected = {}
    for line in sums.read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        expected[name] = digest.lower()
    actual = {path.relative_to(HERE).as_posix() for path in HERE.rglob("*") if path.is_file() and path != sums}
    require(set(expected) == actual, "supplement checksum membership mismatch")
    for name, digest in expected.items():
        require(sha((HERE / name).read_bytes()) == digest, f"supplement checksum mismatch: {name}")

    require(mapped_case_count == 20 and len(unique_cases) == 19 and len(data["mappedRows"]) == 7, "mapped crosswalk totals mismatch")
    require(data["uniqueTestCaseCount"] == len(unique_cases) and data["rowToTestCaseMappingCount"] == mapped_case_count, "crosswalk summary counts mismatch")
    print("PASS: candidate/tree/source/report bindings; seven prior unresolved rows; 19 unique passing cases and 20 row mappings; process-restart no-op excluded; checksums")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
