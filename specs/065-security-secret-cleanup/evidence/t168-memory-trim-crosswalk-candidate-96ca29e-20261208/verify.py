#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

P = Path(__file__).resolve().parent
ROOT = P.parents[3]
COMMIT = "96ca29ef41305266b89f5d30eca7ce49aba21216"
TREE = "a28534d2786e05182d130a8e4c65bd189265c52a"
RUN = "273476c8-9b41-4fe1-bbd2-4c7230c772af"
CAPTURE_REL = Path("D:/temp/t168-candidate-96ca29e-capture-20261208") / RUN
SOURCES = {
    "ChimaliApplication.kt": "app/src/main/kotlin/com/chimali/ChimaliApplication.kt",
    "WalletSessionMemoryPressureCallbackTest.kt": "app/src/androidTest/kotlin/com/chimali/WalletSessionMemoryPressureCallbackTest.kt",
    "WalletSessionMemoryPressureTest.kt": "app/src/test/kotlin/com/chimali/WalletSessionMemoryPressureTest.kt",
    "WalletSessionMemoryPressure.kt": "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/WalletSessionMemoryPressure.kt",
}
REPORTS = {
    "WalletSessionMemoryPressureCallbackTest.xml": "app/build/outputs/androidTest-results/connected/shrunkDebug/TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml",
    "WalletSessionMemoryPressureTest.xml": "app/build/test-results/testShrunkDebugUnitTest/TEST-com.chimali.WalletSessionMemoryPressureTest.xml",
}


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(ROOT), *args], check=True, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    ).stdout.strip()


def require(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


require(git("cat-file", "-t", COMMIT) == "commit", "candidate commit missing")
require(git("rev-parse", f"{COMMIT}^{{tree}}") == TREE, "candidate tree mismatch")
manifest_path = P / "manifest.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
require(manifest["run_id"] == RUN, "capture run ID mismatch")
require(manifest["git"]["source_commit"] == COMMIT, "capture candidate commit mismatch")
require(manifest["git"]["source_tree"] == TREE, "capture candidate tree mismatch")
require(manifest["git"]["tested_tree"] == TREE, "capture tested tree mismatch")
device = manifest["device"]
require(device["api_level"] == "35", "expected API 35 capture")
require(device["device_serial"] == "emulator-5554", "unexpected capture device")

for copied_name, repo_path in SOURCES.items():
    copied = P / "sources" / copied_name
    expected = subprocess.run(
        ["git", "-C", str(ROOT), "show", f"{COMMIT}:{repo_path}"],
        check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    ).stdout
    require(copied.read_bytes() == expected, f"source blob mismatch: {repo_path}")

artifact_hashes = {x["path"]: x["sha256"] for x in manifest["artifacts"] if "path" in x}
for name, rel in REPORTS.items():
    report = P / "reports" / name
    capture_artifact = f"reports/tests/{rel}"
    require(capture_artifact in artifact_hashes, f"report absent from capture manifest: {rel}")
    require(digest(report) == artifact_hashes[capture_artifact], f"report digest mismatch: {name}")

callback_tree = ET.parse(P / "reports" / "WalletSessionMemoryPressureCallbackTest.xml").getroot()
callback_suites = [x for x in callback_tree.iter("testsuite") if x.attrib.get("name") == "com.chimali.WalletSessionMemoryPressureCallbackTest"]
require(len(callback_suites) == 1, "callback suite missing or duplicated")
callback_suite = callback_suites[0]
require((callback_suite.attrib.get("tests"), callback_suite.attrib.get("failures"), callback_suite.attrib.get("errors"), callback_suite.attrib.get("skipped")) == ("1", "0", "0", "0"), "callback suite counters mismatch")
callback_cases = [x for x in callback_suite.findall("testcase") if x.attrib.get("name") == "severeAndroidTrimCallbacksFenceTheProductionWalletGeneration"]
require(len(callback_cases) == 1, "required callback test case missing")

policy_tree = ET.parse(P / "reports" / "WalletSessionMemoryPressureTest.xml").getroot()
require(policy_tree.tag == "testsuite", "unexpected host report format")
require((policy_tree.attrib.get("tests"), policy_tree.attrib.get("failures"), policy_tree.attrib.get("errors"), policy_tree.attrib.get("skipped")) == ("3", "0", "0", "0"), "host suite counters mismatch")
expected_policy_cases = {
    "each required severe trim fences session and requests gc after clearing()",
    "non-required trim levels do not clear the wallet session or request gc()",
    "gc hint still runs when session clearing throws()",
}
actual_policy_cases = {x.attrib.get("name") for x in policy_tree.findall("testcase")}
require(actual_policy_cases == expected_policy_cases, "host policy cases mismatch")

six_packet = ROOT / "specs/065-security-secret-cleanup/evidence/t168-six-interface-api-review-candidate-96ca29e-20261208/verify.py"
subprocess.run(["python", "-B", str(six_packet)], check=True)

old_csv = ROOT / "specs/065-security-secret-cleanup/evidence/t168-independent-review-response-9972d843-20261208/t168-independent-review-response-completed.csv"
with old_csv.open(encoding="utf-8-sig", newline="") as stream:
    rows = list(csv.DictReader(stream))
row = next((x for x in rows if x["usage_id"] == "U-APP-SESSION-TRIM-001"), None)
require(row is not None and row["reviewer_disposition"] == "Unresolved", "prior 9972 reviewer disposition changed or row absent")
require(row["candidate_source_sha256"] == "a84919b46fcd152dd2f7ed12e2391f51c25ec505ad93d6d39dd563d309612b4c", "prior row source identity changed")

sum_lines = (P / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
expected_files = {x.relative_to(P).as_posix() for x in P.rglob("*") if x.is_file() and x.name != "SHA256SUMS.txt"}
recorded = {}
for line in sum_lines:
    value, rel = line.split(" *", 1)
    recorded[rel] = value
require(set(recorded) == expected_files, "checksum file set mismatch")
for rel, value in recorded.items():
    require(digest(P / rel) == value, f"supplement checksum mismatch: {rel}")

print("PASS: exact 96ca29e candidate, API 35 callback report, three host policy cases, prior unresolved row, and comparison packet verified")
