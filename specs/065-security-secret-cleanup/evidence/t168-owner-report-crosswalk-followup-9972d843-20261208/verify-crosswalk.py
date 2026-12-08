#!/usr/bin/env python3
"""Verify exact candidate source/test/report attribution for T168 owner rows."""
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


def digest(path: Path) -> str:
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
        expected, relative = line.split("  ", 1)
        sealed[relative] = expected

    assert len(data["mappings"]) == 11
    for mapping in data["mappings"]:
        usage = mapping["usageId"]
        prior_row = prior[usage]
        assert prior_row["reviewer_disposition"] == "Unresolved"
        assert prior_row["matching_suite_count"] == "0"
        assert mapping["previousReviewRow"] == {"disposition": "Unresolved", "matchingSuiteCount": 0}
        for binding in [mapping["candidateOwnerSource"], *mapping["testSources"]]:
            assert git("rev-parse", f"{CANDIDATE}:{binding['path']}") == binding["gitBlob"], (usage, binding["path"])
        for report in mapping["reports"]:
            packet_path = "candidate-run/reports/tests/" + report["path"]
            path = PACKET / packet_path
            actual_digest = digest(path)
            assert actual_digest == report["sha256"] == sealed[packet_path], (usage, packet_path)
            suite = ET.parse(path).getroot()
            assert suite.attrib.get("name") == report["suite"]
            assert int(suite.attrib.get("tests", "-1")) == report["tests"]
            assert int(suite.attrib.get("failures", "-1")) == report["failures"] == 0
            assert int(suite.attrib.get("errors", "-1")) == report["errors"] == 0
            assert int(suite.attrib.get("skipped", "-1")) == report["skipped"]
            actual_cases = {case.attrib.get("name", "") for case in suite.findall(".//testcase")}
            assert set(report["mappedCases"]) <= actual_cases, usage

    for line in (HERE / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        assert digest(HERE / name) == expected, name
    print("PASS: 11 exact-candidate source/test/report mappings; prior rows remain Unresolved; source blobs, report counters/digests, sealed manifest membership, and supplement checksums match.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, KeyError, OSError, subprocess.CalledProcessError, ET.ParseError) as error:
        print(f"verification failed: {error}", file=sys.stderr)
        raise SystemExit(1)
