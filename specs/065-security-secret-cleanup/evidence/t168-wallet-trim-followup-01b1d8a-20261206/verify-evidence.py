#!/usr/bin/env python3
"""Verify exact-source API 35 evidence for the T168 wallet trim callback."""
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
        path = ROOT / name
        if not path.is_file() or digest(path.read_bytes()) != expected:
            fail(f"checksum mismatch: {name}")
    if listed != {p.name for p in ROOT.iterdir() if p.is_file() and p.name != SUMS.name}:
        fail("checksum index does not cover exactly the evidence files")

    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if data.get("schema") != "chimali.t168.wallet-trim-callback-supplement.v1":
        fail("schema mismatch")
    candidate = data["candidate"]
    commit = candidate["commit"]
    if git("rev-parse", f"{commit}^{{tree}}") != candidate["tree"]:
        fail("candidate tree identity mismatch")
    checkout = data["executionCheckout"]["commit"]
    changed = git("diff", "--name-only", commit, checkout).splitlines()
    if len(changed) != data["executionCheckout"]["changedPathCountFromCandidate"]:
        fail("checkout changed-path count mismatch")
    if any(not path.startswith("specs/") for path in changed):
        fail("checkout differs from candidate outside specs/")
    if data["executionCheckout"]["changedNonSpecPathCountFromCandidate"] != 0:
        fail("manifest records non-spec changes")

    for source in data["sourceBindings"]:
        raw = subprocess.run(["git", "show", f"{commit}:{source['path']}"], check=True, capture_output=True).stdout
        if digest(raw) != source["sha256"]:
            fail(f"candidate source digest mismatch: {source['path']}")

    run = data["run"]
    transcript = ROOT / run["transcript"]
    transcript_bytes = transcript.read_bytes()
    if digest(transcript_bytes) != run["transcriptSha256"]:
        fail("Gradle transcript digest mismatch")
    transcript_text = transcript_bytes.decode("utf-8-sig", errors="replace")
    if run["gradleExitCode"] != 0 or "BUILD SUCCESSFUL" not in transcript_text:
        fail("Gradle task did not record a successful run")
    if ":app:connectedShrunkDebugAndroidTest" not in transcript_text:
        fail("expected connectedShrunkDebugAndroidTest task is missing from Gradle output")

    report = ROOT / run["report"]
    report_bytes = report.read_bytes()
    if digest(report_bytes) != run["reportSha256"]:
        fail("JUnit XML digest mismatch")
    root = ET.fromstring(report_bytes)
    if root.tag != "testsuites" or tuple(int(root.get(k, "-1")) for k in ("tests", "failures", "errors", "skipped")) != (1, 0, 0, 0):
        fail("JUnit aggregate does not show exactly one passing test")
    suites = root.findall("testsuite")
    if len(suites) != 1 or suites[0].get("name") != "com.chimali.WalletSessionMemoryPressureCallbackTest":
        fail("unexpected JUnit suite identity")
    cases = suites[0].findall("testcase")
    if len(cases) != 1 or cases[0].get("name") != "severeAndroidTrimCallbacksFenceTheProductionWalletGeneration":
        fail("expected trim callback test case is missing")
    properties = {p.get("name"): p.get("value") for p in suites[0].findall("./properties/property")}
    if properties.get("device") != data["device"]["serial"]:
        fail("JUnit device does not match the manifest")

    result = ROOT / run["resultFile"]
    result_bytes = result.read_bytes()
    if digest(result_bytes) != run["resultFileSha256"] or result_bytes.decode("utf-8-sig").strip() != "0":
        fail("Gradle test-result exit file is not zero or digest mismatches")

    cleanup = data["cleanup"]
    cleanup_bytes = (ROOT / cleanup["record"]).read_bytes()
    if digest(cleanup_bytes) != cleanup["recordSha256"]:
        fail("cleanup record digest mismatch")
    cleanup_text = cleanup_bytes.decode("utf-8-sig", errors="replace")
    if not cleanup["targetAndTestPackagesAbsentAfterRun"]:
        fail("isolated test app package absence is not recorded")
    for needle in ("targetQueryExit=0", "targetQueryOutput=<empty>", "testQueryExit=0", "testQueryOutput=<empty>"):
        if needle not in cleanup_text:
            fail(f"post-run package check is missing: {needle}")
    if cleanup["manualUninstallCommandsSucceeded"]:
        fail("manifest incorrectly claims the explicit uninstall calls succeeded")

    print(f"candidate={commit} tree={candidate['tree']} device={data['device']['serial']} tests=1 passed=1 failures=0 errors=0 skipped=0")


if __name__ == "__main__":
    main()
