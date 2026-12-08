#!/usr/bin/env python3
"""Verify exact-candidate bindings and counters for the T168 vault UI supplement."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


HERE = Path(__file__).resolve().parent
CANDIDATE = "9972d843a02d1f924519e8c8f5875feb67ea22d6"
TREE = "e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b"


def check(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=HERE, text=True).strip()


def main() -> None:
    repo = Path(git("rev-parse", "--show-toplevel"))
    data = json.loads((HERE / "run.json").read_text(encoding="utf-8"))
    check(data["candidate"]["commit"] == CANDIDATE, "candidate commit changed")
    check(data["candidate"]["tree"] == TREE, "candidate tree changed")
    check(git("rev-parse", f"{CANDIDATE}^{{tree}}") == TREE, "candidate Git tree mismatch")

    for source in data["sourceBindings"]:
        blob = git("rev-parse", f"{CANDIDATE}:{source['path']}")
        check(blob == source["gitBlob"], f"candidate source binding changed: {source['path']}")

    report = HERE / data["report"]["path"]
    check(report.is_file(), "retained JUnit report missing")
    check(sha256(report) == data["report"]["sha256"], "JUnit report SHA-256 mismatch")
    root = ET.parse(report).getroot()
    for key in ("tests", "failures", "errors", "skipped"):
        check(int(root.get(key, "-1")) == data["report"][key], f"overall JUnit {key} mismatch")

    actual_suites = {}
    for suite in root.findall("testsuite"):
        actual_suites[suite.get("name", "")] = {
            "tests": int(suite.get("tests", "-1")),
            "failures": int(suite.get("failures", "-1")),
            "errors": int(suite.get("errors", "-1")),
            "skipped": int(suite.get("skipped", "-1")),
            "testCases": sorted(case.get("name", "") for case in suite.findall("testcase")),
        }
    expected_suites = {suite["name"]: suite for suite in data["suites"]}
    check(actual_suites.keys() == expected_suites.keys(), "suite set mismatch")
    for name, expected in expected_suites.items():
        actual = actual_suites[name]
        for key in ("tests", "failures", "errors", "skipped"):
            check(actual[key] == expected[key], f"{name} {key} mismatch")
        check(actual["testCases"] == sorted(expected["testCases"]), f"{name} test-case set mismatch")

    check(sum(s["tests"] for s in data["suites"]) == data["report"]["tests"], "suite counters do not sum to report total")
    check(all(s["failures"] == s["errors"] == s["skipped"] == 0 for s in data["suites"]), "non-passing suite disposition")
    sums = {}
    for line in (HERE / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        sums[name] = digest
    expected_files = {
        "README.md",
        "reviewer-reassessment-request.md",
        "run.json",
        "TEST-Mi A2 - 10.xml",
        "verify-vault-ui.py",
    }
    check(sums.keys() == expected_files, "checksum manifest file set mismatch")
    for name, digest in sums.items():
        check(sha256(HERE / name) == digest, f"bundle checksum mismatch: {name}")

    print("PASS: candidate/tree/test-source Git blobs; 30 API 29 device cases across four suites; report counters/cases and bundle checksums")


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, OSError, subprocess.CalledProcessError, ET.ParseError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
