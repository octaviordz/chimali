#!/usr/bin/env python3
"""Verify the integrity and candidate binding of the T168 password-copy supplement."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args: str) -> str:
    try:
        return subprocess.check_output(
            ["git", *args], cwd=ROOT, text=True, stderr=subprocess.STDOUT
        ).strip()
    except subprocess.CalledProcessError as exc:
        fail(f"git {' '.join(args)} failed: {exc.output.strip()}")


def check_manifest() -> int:
    manifest = ROOT / "SHA256SUMS.txt"
    if not manifest.is_file():
        fail("SHA256SUMS.txt is missing")
    checked = 0
    for line_number, line in enumerate(manifest.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            expected, relpath = line.split(" *", 1)
        except ValueError:
            fail(f"malformed checksum line {line_number}")
        path = (ROOT / relpath).resolve()
        if ROOT.resolve() not in path.parents or not path.is_file():
            fail(f"manifest path is missing or escapes supplement: {relpath}")
        if sha256(path) != expected:
            fail(f"SHA-256 mismatch: {relpath}")
        checked += 1
    if checked == 0:
        fail("checksum manifest is empty")
    return checked


def main() -> None:
    manifest_count = check_manifest()
    binding = json.loads((ROOT / "binding.json").read_text(encoding="utf-8"))
    execution = json.loads((ROOT / "execution.json").read_text(encoding="utf-8"))

    if binding["schema"] != "ChimaliT168PasswordCopyEvidenceV1":
        fail("unexpected binding schema")
    if execution["run_id"] != binding["supplemental_run_id"]:
        fail("supplemental run ID differs between binding and execution")
    for key in ("candidate_commit", "candidate_tree", "canonical_capture_run_id"):
        if binding[key] != execution[key]:
            fail(f"{key} differs between binding and execution")
    if (ROOT / "run-id.txt").read_text(encoding="utf-8").strip() != execution["run_id"]:
        fail("run-id.txt does not match execution.json")
    if git("rev-parse", f"{binding['candidate_commit']}^{{tree}}") != binding["candidate_tree"]:
        fail("candidate commit does not resolve to the recorded tree")

    source_count = 0
    for source in binding["source_snapshots"]:
        snapshot = ROOT / "sources" / source["path"]
        if sha256(snapshot) != source["sha256"]:
            fail(f"source snapshot SHA-256 mismatch: {source['path']}")
        if git("hash-object", str(snapshot)) != source["git_blob"]:
            fail(f"source snapshot Git blob mismatch: {source['path']}")
        candidate_blob = git(
            "rev-parse", f"{binding['candidate_commit']}:{source['candidate_path']}"
        )
        if candidate_blob != source["git_blob"]:
            fail(f"candidate source blob mismatch: {source['candidate_path']}")
        source_count += 1

    transcript = ROOT / execution["gradle_transcript"]["path"]
    if sha256(transcript) != execution["gradle_transcript"]["sha256"]:
        fail("Gradle transcript SHA-256 mismatch")
    transcript_text = transcript.read_text(encoding="utf-8", errors="replace")
    if execution["exit_code"] != 0 or "BUILD SUCCESSFUL" not in transcript_text:
        fail("Gradle execution is not recorded as successful")

    expected_class = binding["test_class"]
    expected_method = binding["test_method"]
    report_count = 0
    for result in execution["results"]:
        report = ROOT / result["path"]
        if sha256(report) != result["sha256"]:
            fail(f"JUnit report SHA-256 mismatch: {result['path']}")
        root = ET.parse(report).getroot()
        if root.tag == "testsuites":
            suites = list(root.findall("testsuite"))
        else:
            suites = [root]
        tests = sum(int(suite.attrib.get("tests", "0")) for suite in suites)
        failures = sum(int(suite.attrib.get("failures", "0")) for suite in suites)
        errors = sum(int(suite.attrib.get("errors", "0")) for suite in suites)
        skipped = sum(int(suite.attrib.get("skipped", "0")) for suite in suites)
        cases = [case for suite in suites for case in suite.findall("testcase")]
        if (tests, failures, errors, skipped) != (
            result["tests"], result["failures"], result["errors"], result["skipped"]
        ):
            fail(f"JUnit counts differ from execution record: {result['path']}")
        if tests != 5 or failures or errors or skipped:
            fail(f"unexpected JUnit outcome: {result['path']}")
        if not any(
            case.attrib.get("classname") == expected_class
            and case.attrib.get("name") == expected_method
            for case in cases
        ):
            fail(f"focused test is absent: {result['path']}")
        report_count += 1

    if report_count != 2:
        fail(f"expected two device reports, found {report_count}")
    print(
        "PASS: "
        f"{manifest_count} checksummed files, candidate/tree binding, "
        f"{source_count} source snapshots, Gradle transcript, and "
        f"{report_count} passing device reports verified."
    )


if __name__ == "__main__":
    main()
