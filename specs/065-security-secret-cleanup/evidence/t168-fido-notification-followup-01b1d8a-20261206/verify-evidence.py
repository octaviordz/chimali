#!/usr/bin/env python3
"""Verify exact-candidate FIDO notification privacy device evidence."""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent
MANIFEST = ROOT / "evidence-manifest.json"
SUMS = ROOT / "SHA256SUMS.txt"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def git(*args: str) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout.strip()


def main() -> None:
    if not SUMS.is_file():
        fail("checksum index is missing")
    listed: set[str] = set()
    for line in SUMS.read_text(encoding="utf-8").splitlines():
        parts = line.split(None, 1)
        if len(parts) != 2 or len(parts[0]) != 64:
            fail("malformed checksum entry")
        expected, name = parts[0].lower(), parts[1].strip().lstrip("*")
        if pathlib.PurePath(name).name != name or name == SUMS.name or name in listed:
            fail(f"unsafe or duplicate checksum entry: {name}")
        listed.add(name)
        file = ROOT / name
        if not file.is_file() or digest(file.read_bytes()) != expected:
            fail(f"checksum mismatch: {name}")
    if listed != {p.name for p in ROOT.iterdir() if p.is_file() and p.name != SUMS.name}:
        fail("checksum index does not cover exactly the evidence files")

    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if data.get("schema") != "chimali.t168.fido-notification-privacy-supplement.v1":
        fail("schema mismatch")
    candidate = data["candidate"]
    commit = candidate["commit"]
    if git("rev-parse", f"{commit}^{{tree}}") != candidate["tree"]:
        fail("candidate tree mismatch")
    checkout = data["executionCheckout"]["commit"]
    changed = git("diff", "--name-only", commit, checkout).splitlines()
    if len(changed) != data["executionCheckout"]["changedPathCountFromCandidate"]:
        fail("checkout changed path count mismatch")
    if any(not p.startswith("specs/") for p in changed) or data["executionCheckout"]["changedNonSpecPathCountFromCandidate"] != 0:
        fail("checkout differs from candidate outside specs/")
    for source in data["sourceBindings"]:
        raw = subprocess.run(["git", "show", f"{commit}:{source['path']}"], check=True, capture_output=True).stdout
        if digest(raw) != source["sha256"]:
            fail(f"candidate source digest mismatch: {source['path']}")

    run = data["run"]
    transcript = (ROOT / run["transcript"]).read_bytes()
    if digest(transcript) != run["transcriptSha256"]:
        fail("Gradle transcript hash mismatch")
    text = transcript.decode("utf-8-sig", errors="replace")
    if run["gradleExitCode"] != 0 or "BUILD SUCCESSFUL" not in text or ":feature:fido2:connectedAndroidDeviceTest" not in text:
        fail("target Gradle device test did not record success")

    report_bytes = (ROOT / run["report"]).read_bytes()
    if digest(report_bytes) != run["reportSha256"]:
        fail("JUnit report hash mismatch")
    report = ET.fromstring(report_bytes)
    if report.tag != "testsuites" or tuple(int(report.get(k, "-1")) for k in ("tests", "failures", "errors", "skipped")) != (2, 0, 0, 0):
        fail("JUnit totals are not two passing, unskipped tests")
    suites = report.findall("testsuite")
    if len(suites) != 1 or suites[0].get("name") != "com.chimali.fido2.service.Fido2AuthNotificationPrivacyDeviceTest":
        fail("JUnit suite identity mismatch")
    names = {case.get("name") for case in suites[0].findall("testcase")}
    if names != {"authenticationNotificationUsesRedactedPublicVersion", "cleanupRemovesSyntheticAuthenticationNotificationFromAndroidManager"}:
        fail("expected notification privacy and cleanup cases are missing")
    properties = {p.get("name"): p.get("value") for p in suites[0].findall("./properties/property")}
    if properties.get("device") != data["device"]["serial"]:
        fail("JUnit device identity mismatch")

    result = data["resultFile"]
    raw_result = (ROOT / result["path"]).read_bytes()
    if digest(raw_result) != result["sha256"] or raw_result.decode("utf-8-sig").strip() != "0" or result["exitCode"] != 0:
        fail("Gradle exit record mismatch")
    cleanup = data["postRunCleanup"]
    cleanup_raw = (ROOT / cleanup["path"]).read_bytes()
    if digest(cleanup_raw) != cleanup["sha256"] or not cleanup["testPackageAbsent"]:
        fail("post-run cleanup record mismatch")
    cleanup_text = cleanup_raw.decode("utf-8-sig", errors="replace")
    if "exit=0" not in cleanup_text or "output=<empty>" not in cleanup_text:
        fail("test package absence was not observed")

    print(f"candidate={commit} tree={candidate['tree']} device={data['device']['serial']} tests=2 passed=2 failures=0 errors=0 skipped=0")


if __name__ == "__main__":
    main()
