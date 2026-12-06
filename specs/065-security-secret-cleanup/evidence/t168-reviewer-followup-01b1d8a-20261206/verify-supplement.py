#!/usr/bin/env python3
"""Verify the T168 01b1d8a LocalProfileLifecycleTest supplemental evidence."""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent
MANIFEST = ROOT / "supplement-manifest.json"
SUMS = ROOT / "SHA256SUMS.txt"


def digest(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    if not SUMS.is_file():
        fail("supplement checksum index is missing")
    listed: set[str] = set()
    for line in SUMS.read_text(encoding="utf-8").splitlines():
        parts = line.split(None, 1)
        if len(parts) != 2 or len(parts[0]) != 64:
            fail("malformed supplement checksum entry")
        expected, name = parts[0].lower(), parts[1].strip().lstrip("*")
        if pathlib.PurePath(name).name != name or name == SUMS.name or name in listed:
            fail(f"unsafe or duplicate checksum entry: {name}")
        listed.add(name)
        path = ROOT / name
        if not path.is_file() or digest(path) != expected:
            fail(f"supplement checksum mismatch: {name}")
    expected_files = {p.name for p in ROOT.iterdir() if p.is_file() and p.name != SUMS.name}
    if listed != expected_files:
        fail("supplement checksum index does not cover exactly the supplement files")

    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if data.get("schema") != "chimali.t168.local-profile-test-supplement.v1":
        fail("supplement schema mismatch")
    candidate = data.get("candidate", {})
    commit = candidate.get("commit")
    expected_tree = candidate.get("tree")
    tree = subprocess.run(["git", "rev-parse", f"{commit}^{{tree}}"], check=True, capture_output=True, text=True).stdout.strip()
    if tree != expected_tree:
        fail("candidate tree identity mismatch")
    checkout = data.get("executionCheckout", {}).get("commit")
    changed = subprocess.run(["git", "diff", "--name-only", commit, checkout], check=True, capture_output=True, text=True).stdout.splitlines()
    if len(changed) != data["executionCheckout"].get("changedPathCountFromCandidate"):
        fail("execution checkout changed path count mismatch")
    if any(not path.startswith("specs/") for path in changed):
        fail("execution checkout differs from candidate outside specs/")
    if data["executionCheckout"].get("changedNonSpecPathCountFromCandidate") != 0:
        fail("manifest does not record a specs-only overlay")

    for source in data.get("sourceBindings", []):
        content = subprocess.run(["git", "show", f"{commit}:{source['path']}"], check=True, capture_output=True).stdout
        if hashlib.sha256(content).hexdigest() != source.get("sha256"):
            fail(f"candidate source hash mismatch: {source['path']}")

    for run in data.get("runs", []):
        report = ROOT / run["report"]
        result = ROOT / run["resultFile"]
        if not report.is_file() or digest(report) != run.get("reportSha256"):
            fail(f"report digest mismatch: {report.name}")
        if not result.is_file() or digest(result) != run.get("resultFileSha256"):
            fail(f"instrumentation exit-file digest mismatch: {result.name}")
        if result.read_text(encoding="utf-8").strip() != str(run.get("instrumentationExitCode")) or run.get("instrumentationExitCode") != 0:
            fail(f"instrumentation exit code is not zero: {run['device']['serial']}")
        root = ET.parse(report).getroot()
        if root.tag != "testsuites" or (int(root.get("tests", -1)), int(root.get("failures", -1)), int(root.get("errors", -1)), int(root.get("skipped", -1))) != (7, 0, 0, 0):
            fail(f"suite totals mismatch: {report.name}")
        suites = root.findall("testsuite")
        if len(suites) != 1 or suites[0].get("name") != "com.chimali.fido2.data.crypto.LocalProfileLifecycleTest":
            fail(f"unexpected test class: {report.name}")
        if sum(len(s.findall("testcase")) for s in suites) != 7:
            fail(f"expected seven LocalProfileLifecycleTest cases: {report.name}")
        device_props = {p.get("name"): p.get("value") for p in suites[0].findall("./properties/property")}
        if device_props.get("device") != run["device"]["serial"]:
            fail(f"test report device does not match manifest: {report.name}")

    if data.get("postRunDeviceCleanup", {}).get("matchingPackagesFound") != 0:
        fail("test packages remain according to cleanup record")
    print(f"candidate={commit} tree={tree} runs={len(data['runs'])} cases=14 failures=0 errors=0 skipped=0")


if __name__ == "__main__":
    main()
