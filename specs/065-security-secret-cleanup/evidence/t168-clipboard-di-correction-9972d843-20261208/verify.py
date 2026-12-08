#!/usr/bin/env python3
"""Verify the exact-candidate evidence for the T168 clipboard DI reassessment."""

from __future__ import annotations

import csv
import hashlib
import json
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET


HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
EVIDENCE = REPO / "specs/065-security-secret-cleanup/evidence"
ROW_ID = "U-APP-CLIPBOARD-DI-001"
SUITE_NAME = "com.chimali.di.VaultPasskeyWiringTest"
CASE_NAME = "productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder"
SOURCE_PATH = "app/src/main/kotlin/com/chimali/ChimaliApplication.kt"
TEST_PATH = "app/src/androidTest/kotlin/com/chimali/di/VaultPasskeyWiringTest.kt"

CANDIDATES = [
    {
        "label": "d441834",
        "commit": "d44183459dc63d8c4cd18a3cccf344f592f0bcea",
        "tree": "0b677241f27a84057192422cd27ea73495840807",
        "run_id": "d2175280-e3fd-4a37-af7d-72d67084169b",
        "packet": "t168-candidate-d441834-20261208",
        "csv": "t168-independent-review-response-d441834-20261208/t168-independent-review-response-completed.csv",
        "report": "candidate-run/reports/tests/app/build/outputs/androidTest-results/connected/shrunkDebug/TEST-t168_api35_4e902fa(AVD) - 15.xml",
        "report_sha256": "1b0d05c38c5f43bb5201c23777564befd04d758818c09fa1f73242408cae142f",
        "source_blob": "a0984ecb6369a8b122ff1b686813927459269aef",
        "test_blob": "62dfa8d6546c798a74a8885ad2197d58b0122ad4",
    },
    {
        "label": "9972d843",
        "commit": "9972d843a02d1f924519e8c8f5875feb67ea22d6",
        "tree": "e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b",
        "run_id": "e61b16ac-2fe0-45f9-8a40-47d6dd4c3166",
        "packet": "t168-passkey-removal-review-candidate-9972d843-20261208",
        "csv": "t168-independent-review-response-9972d843-20261208/t168-independent-review-response-completed.csv",
        "report": "candidate-run/reports/tests/app/build/outputs/androidTest-results/connected/shrunkDebug/TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml",
        "report_sha256": "fcd221a4434cfb3085fc62ef0d64dfc0b766c2a2a5f735d97b12212455e188a5",
        "source_blob": "a0984ecb6369a8b122ff1b686813927459269aef",
        "test_blob": "62dfa8d6546c798a74a8885ad2197d58b0122ad4",
    },
]


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=REPO, text=True, stderr=subprocess.STDOUT).strip()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def sha256(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_candidate(candidate: dict[str, str]) -> None:
    label = candidate["label"]
    require(git("cat-file", "-t", candidate["commit"]) == "commit", f"{label}: commit missing/mismatch")
    require(git("rev-parse", f"{candidate['commit']}^{{tree}}") == candidate["tree"], f"{label}: tree mismatch")
    require(git("rev-parse", f"{candidate['commit']}:{SOURCE_PATH}") == candidate["source_blob"], f"{label}: application source blob mismatch")
    require(git("rev-parse", f"{candidate['commit']}:{TEST_PATH}") == candidate["test_blob"], f"{label}: test source blob mismatch")
    source = subprocess.check_output(["git", "show", f"{candidate['commit']}:{SOURCE_PATH}"], cwd=REPO)
    require(hashlib.sha256(source).hexdigest() == "a84919b46fcd152dd2f7ed12e2391f51c25ec505ad93d6d39dd563d309612b4c", f"{label}: source SHA-256 mismatch")

    packet = EVIDENCE / candidate["packet"]
    manifest_path = packet / "candidate-run/manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    require(manifest.get("run_id") == candidate["run_id"], f"{label}: capture run mismatch")
    suite_rows = [s for s in manifest.get("suites", []) if s.get("suite_name") == SUITE_NAME]
    require(len(suite_rows) == 1, f"{label}: expected exactly one manifest suite record")
    suite = suite_rows[0]
    require((suite.get("tests"), suite.get("executed"), suite.get("successful"), suite.get("failed"), suite.get("failures"), suite.get("errors"), suite.get("skipped")) == (5, 5, 5, 0, 0, 0, 0), f"{label}: suite manifest result mismatch")

    report_path = packet / candidate["report"]
    require(report_path.is_file(), f"{label}: retained report missing")
    require(sha256(report_path) == candidate["report_sha256"], f"{label}: retained report hash mismatch")
    report = ET.parse(report_path).getroot()
    suites = [node for node in report.iter("testsuite") if node.get("name") == SUITE_NAME]
    require(len(suites) == 1, f"{label}: report suite missing or duplicated")
    report_suite = suites[0]
    require((report_suite.get("tests"), report_suite.get("failures"), report_suite.get("errors"), report_suite.get("skipped")) == ("5", "0", "0", "0"), f"{label}: XML suite result mismatch")
    cases = [case for case in report_suite.findall("testcase") if case.get("name") == CASE_NAME]
    require(len(cases) == 1, f"{label}: direct DI resolution case missing or duplicated")
    require(all(cases[0].find(tag) is None for tag in ("failure", "error", "skipped")), f"{label}: DI case did not pass")

    with (EVIDENCE / candidate["csv"]).open(encoding="utf-8-sig", newline="") as stream:
        rows = [row for row in csv.DictReader(stream) if row.get("usage_id") == ROW_ID]
    require(len(rows) == 1, f"{label}: reviewer response row missing/duplicated")
    require(rows[0].get("reviewer_disposition") == "Unresolved", f"{label}: current reviewer disposition changed unexpectedly")
    rationale = rows[0].get("reviewer_rationale", "")
    require("matching_suite_count=0" in rationale, f"{label}: expected stale rationale was not present for correction context")
    print(f"PASS {label}: exact identities, manifest, 5/5 report including {CASE_NAME}, response still Unresolved")


def main() -> int:
    try:
        for candidate in CANDIDATES:
            check_candidate(candidate)
        print("PASS: focused evidence is verified; no reviewer-owned files were modified")
        return 0
    except (AssertionError, OSError, subprocess.CalledProcessError, ET.ParseError, json.JSONDecodeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
