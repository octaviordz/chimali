#!/usr/bin/env python3
"""Verify T168 performance metadata source/report attribution."""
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
CANDIDATE = "9972d843a02d1f924519e8c8f5875feb67ea22d6"
TREE = "e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b"


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    data = json.loads((HERE / "crosswalk.json").read_text(encoding="utf-8"))
    assert data["candidate"] == {"commit": CANDIDATE, "tree": TREE}
    assert git("rev-parse", f"{CANDIDATE}^{{tree}}") == TREE
    prior = {
        row["usage_id"]: row
        for row in csv.DictReader(
            (PACKET / "prior-review/t168-independent-review-response-completed.csv").open(
                encoding="utf-8-sig", newline=""
            )
        )
    }
    sealed = {}
    for line in (PACKET / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        sealed[name] = expected
    assert len(data["mappings"]) == 2
    for mapping in data["mappings"]:
        row = prior[mapping["usageId"]]
        assert row["reviewer_disposition"] == "Unresolved" and row["matching_suite_count"] == "0"
        assert mapping["previousReviewRow"] == {"disposition": "Unresolved", "matchingSuiteCount": 0}
        for bind in [mapping["candidateOwnerSource"], *mapping["testSources"]]:
            assert git("rev-parse", f"{CANDIDATE}:{bind['path']}") == bind["gitBlob"]
        for report in mapping["reports"]:
            rel = "candidate-run/reports/tests/" + report["path"]
            path = PACKET / rel
            assert sha(path) == report["sha256"] == sealed[rel]
            suite = ET.parse(path).getroot()
            assert suite.attrib.get("name") == report["suite"]
            for key in ("tests", "failures", "errors", "skipped"):
                assert int(suite.attrib.get(key, "-1")) == report[key]
            assert report["failures"] == report["errors"] == 0
            names = {case.attrib.get("name", "") for case in suite.findall(".//testcase")}
            assert set(report["mappedCases"]) <= names
    for line in (HERE / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        assert sha(HERE / name) == expected
    print("PASS: two exact-candidate performance metadata mappings; prior rows remain Unresolved; sources, reports, sealed hashes, cases, and supplement checksums match.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, KeyError, OSError, subprocess.CalledProcessError, ET.ParseError) as error:
        print(f"verification failed: {error}", file=sys.stderr)
        raise SystemExit(1)
