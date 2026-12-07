#!/usr/bin/env python3
"""Fail-closed verifier for the a06 mnemonic IME device follow-up."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
EVIDENCE = Path(__file__).resolve().parent
MANIFEST_PATH = EVIDENCE / "evidence-manifest.json"
TEST_NAME = "manualRecoveryDisablesImeLearningAutofillAndExtractedText"
TEST_CLASS = "com.chimali.fido2.presentation.ui.DevelopmentToolsScreenTest"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def main() -> int:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    if manifest.get("schema") != "chimali.t168.mnemonic-ime-followup.v1":
        fail("unexpected manifest schema")

    candidate = manifest["candidate"]
    commit = candidate["commit"]
    tree = subprocess.check_output(
        ["git", "rev-parse", f"{commit}^{{tree}}"], cwd=ROOT, text=True
    ).strip()
    if tree != candidate["tree"]:
        fail(f"candidate tree mismatch: {tree}")

    for relative, expected in manifest["sourceBindings"].items():
        working = ROOT / relative
        if not working.is_file() or sha256(working) != expected:
            fail(f"working source hash mismatch: {relative}")
        candidate_bytes = subprocess.check_output(
            ["git", "show", f"{commit}:{relative}"], cwd=ROOT
        )
        if hashlib.sha256(candidate_bytes).hexdigest() != expected:
            fail(f"candidate source hash mismatch: {relative}")

    checked_reports = 0
    for result in manifest["results"]:
        report = EVIDENCE / result["report"]
        if not report.is_file() or sha256(report) != result["sha256"]:
            fail(f"report missing or hash mismatch: {report.name}")
        root = ET.parse(report).getroot()
        if root.tag != "testsuites":
            fail(f"unexpected JUnit root: {report.name}")
        expected_counts = {
            key: str(result[key])
            for key in ("tests", "failures", "errors", "skipped")
        }
        for key, value in expected_counts.items():
            if root.attrib.get(key) != value:
                fail(f"JUnit {key} mismatch in {report.name}")
        suites = root.findall("testsuite")
        cases = [case for suite in suites for case in suite.findall("testcase")]
        if len(cases) != 1 or cases[0].attrib.get("name") != TEST_NAME:
            fail(f"expected only {TEST_NAME} in {report.name}")
        if cases[0].attrib.get("classname") != TEST_CLASS:
            fail(f"unexpected test class in {report.name}")
        props = {
            prop.attrib.get("name"): prop.attrib.get("value")
            for suite in suites
            for prop in suite.findall("./properties/property")
        }
        if props.get("device") != result["serial"]:
            fail(f"device serial mismatch in {report.name}")
        checked_reports += 1

    apk_info = manifest["build"]
    apk = ROOT / apk_info["androidTestApk"]
    if apk.is_file():
        if apk.stat().st_size != apk_info["androidTestApkBytes"]:
            fail("local Android test APK size mismatch")
        if sha256(apk) != apk_info["androidTestApkSha256"]:
            fail("local Android test APK hash mismatch")

    sums_file = EVIDENCE / "SHA256SUMS.txt"
    if not sums_file.is_file():
        fail("SHA256SUMS.txt is missing")
    checked_sums = 0
    for line in sums_file.read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        artifact = EVIDENCE / name
        if not artifact.is_file() or sha256(artifact) != digest:
            fail(f"artifact checksum mismatch: {name}")
        checked_sums += 1
    required = {"README.md", "evidence-manifest.json", "api29-mi-a2.xml", "api35-atd.xml", "verify-mnemonic-ime-evidence.py"}
    actual = {line.split("  ", 1)[1] for line in sums_file.read_text(encoding="utf-8").splitlines()}
    if actual != required:
        fail("checksum manifest does not list exactly the five evidence files")

    print(
        "PASS: exact candidate/source bindings, "
        f"{checked_reports} device JUnit reports, local APK when present, "
        f"and {checked_sums} supplement checksums"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyError, OSError, ValueError, ET.ParseError, subprocess.CalledProcessError) as error:
        print(f"FAIL: malformed or unavailable evidence: {error}", file=sys.stderr)
        raise SystemExit(1)
