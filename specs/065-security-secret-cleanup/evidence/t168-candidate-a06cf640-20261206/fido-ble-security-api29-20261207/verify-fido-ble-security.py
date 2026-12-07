#!/usr/bin/env python3
"""Verify the API 29 FIDO BLE security follow-up against candidate a06cf640."""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
PACKET = HERE.parent
COMMIT = "a06cf6400fae57c991cbf2a4be97ded66fce269f"
TREE = "aeed8e59a53375f9da513773564584bb4ac2cd26"
SOURCE = "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleSecurityDeviceTest.kt"
SUITE = "com.chimali.fido2.data.transport.FidoBleSecurityDeviceTest"


def sha(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=PACKET, text=True).strip()


def main() -> None:
    evidence = json.loads((HERE / "fido-ble-security-evidence.json").read_text(encoding="utf-8"))
    if git("rev-parse", f"{COMMIT}^{{tree}}") != TREE:
        raise ValueError("candidate tree mismatch")
    if git("rev-parse", f"{COMMIT}:{SOURCE}") != evidence["build"]["candidate_test_source_git_blob_sha1"]:
        raise ValueError("candidate test source blob mismatch")
    local_source = PACKET.parents[3] / SOURCE
    if sha(local_source) != evidence["build"]["test_source_sha256"]:
        raise ValueError("current source bytes mismatch")
    report = HERE / evidence["result"]["junit_report"]
    if sha(report) != evidence["result"]["junit_report_sha256"]:
        raise ValueError("JUnit report hash mismatch")
    root = ET.parse(report).getroot()
    suites = [root] if root.tag == "testsuite" else list(root.iter("testsuite"))
    suite = next((item for item in suites if item.attrib.get("name") == SUITE), None)
    if suite is None:
        raise ValueError("expected test suite not found")
    counts = {key: int(suite.attrib.get(key, "0")) for key in ("tests", "failures", "errors", "skipped")}
    if counts != {"tests": 4, "failures": 0, "errors": 0, "skipped": 0}:
        raise ValueError(f"unexpected JUnit counters: {counts}")
    capture = json.loads((PACKET / "candidate-run" / "manifest.json").read_text(encoding="utf-8"))
    if sha(PACKET / "candidate-run" / "manifest.json") != evidence["candidate"]["capture_manifest_sha256"]:
        raise ValueError("candidate capture manifest digest mismatch")
    capture_suite = next((item for item in capture["suites"] if item.get("suite_name") == SUITE), None)
    if not capture_suite or any(capture_suite.get(key) != val for key, val in {"tests": 4, "executed": 4, "successful": 4, "failures": 0, "errors": 0, "skipped": 0}.items()):
        raise ValueError("API 35 candidate capture suite result mismatch")
    apk = PACKET.parents[3] / evidence["build"]["test_apk_path_when_local"]
    if apk.is_file() and sha(apk) != evidence["build"]["test_apk_sha256"]:
        raise ValueError("local test APK digest mismatch")
    if evidence["device_run"]["api_level"] != 29 or evidence["result"]["gradle_exit_code"] != 0:
        raise ValueError("device API or Gradle exit code mismatch")
    print("PASS: candidate source/tree, API 29 JUnit result, API 35 capture result, test APK when local, and device/API bindings")


if __name__ == "__main__":
    main()
