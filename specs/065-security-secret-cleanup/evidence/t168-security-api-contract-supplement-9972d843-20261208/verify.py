#!/usr/bin/env python3
"""Verify exact-candidate bindings and the focused security API contract report."""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
COMMIT = "9972d843a02d1f924519e8c8f5875feb67ea22d6"
TREE = "e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b"
EXPECTED_CASES = {
    "metadata token API borrows mutable text and returns independent caller owned tokens()",
    "master seed generator API borrows mnemonic and returns distinct caller owned arrays()",
    "encrypted metadata API borrows inputs and returns independent owned buffers()",
}


def fail(message: str) -> None:
    raise SystemExit(f"T168 security API contract supplement failed: {message}")


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    bindings = json.loads((HERE / "source-bindings.json").read_text(encoding="utf-8"))
    actual_tree = subprocess.check_output(
        ["git", "-C", str(REPO), "rev-parse", f"{COMMIT}^{{tree}}"], text=True
    ).strip()
    if bindings.get("candidate_commit") != COMMIT or bindings.get("candidate_tree") != TREE or actual_tree != TREE:
        fail("candidate commit/tree binding mismatch")
    for item in bindings["production_source_files"]:
        candidate = subprocess.check_output(
            ["git", "-C", str(REPO), "show", f"{COMMIT}:{item['path']}"]
        )
        working = (REPO / item["path"]).read_bytes()
        if digest(candidate) != item["candidate_sha256"] or digest(working) != item["working_tree_sha256"]:
            fail(f"candidate or working source digest mismatch: {item['path']}")
        if digest(candidate) != digest(working):
            fail(f"production source differs from candidate: {item['path']}")

    harness = (HERE / "SecurityApiOwnershipContractTest.kt").read_bytes()
    if digest(harness) != bindings["supplement_test"]["sha256"]:
        fail("supplemental contract-test harness digest mismatch")
    report_path = HERE / "TEST-SecurityApiOwnershipContractTest.xml"
    report = ET.parse(report_path).getroot()
    if report.attrib.get("name") != "com.chimali.core.security.impl.SecurityApiOwnershipContractTest":
        fail("JUnit report names an unexpected suite")
    counts = {key: int(report.attrib.get(key, "-1")) for key in ("tests", "failures", "errors", "skipped")}
    if counts != {"tests": 3, "failures": 0, "errors": 0, "skipped": 0}:
        fail(f"JUnit result counters mismatch: {counts}")
    actual_cases = {case.attrib["name"] for case in report.findall("testcase")}
    if actual_cases != EXPECTED_CASES:
        fail(f"JUnit cases mismatch: {actual_cases}")
    if digest(report_path.read_bytes()) != bindings["junit_report"]["sha256"]:
        fail("JUnit report digest mismatch")

    failed_retry = (HERE / "forced-rerun-lock-failure.txt").read_text(encoding="utf-8")
    if "FileSystemException" not in failed_retry or "bundleAndroidMainClassesToCompileJar" not in failed_retry:
        fail("the forced-rerun lock failure is not accurately retained")
    if "Task :core:security:testAndroidHostTest" in failed_retry:
        fail("forced rerun unexpectedly reached the test task; reassess the recorded outcome")

    for line in (HERE / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        expected, name = line.split(" *", 1)
        if digest((HERE / name).read_bytes()) != expected:
            fail(f"bundle checksum mismatch: {name}")
    print("PASS: exact candidate API and implementation sources match 9972d843")
    print("PASS: all 3 interface ownership contract cases passed; no failures/errors/skips")
    print("PASS: forced rerun is separately identified as pre-test classes.jar lock failure")
    print("PASS: evidence checksums match; no reviewer disposition is asserted")


if __name__ == "__main__":
    main()
