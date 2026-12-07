#!/usr/bin/env python3
"""Verify candidate binding and bounded startup-permission Logcat reports."""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent
COMMIT = "d16d1526bbbabce5454528f84f1b8f0891486e53"
TREE = "da06f9a54bc4324f91f1e1b666e79377bb2d4c39"
EXPECTED_SOURCES = {
    "app/src/androidTest/kotlin/com/chimali/security/MainActivityPermissionDiagnosticInstrumentedTest.kt": "624845a7c5933183aeb142d14662864a4928e63792f520f479463b584a3f95f9",
    "app/src/main/kotlin/com/chimali/MainActivity.kt": "62059b98d1b86964d582004252c348fae220f7e60dca742e5296e8241a05ac9e",
    "app/build.gradle.kts": "6f3bce714cf95bb8e4b34e9b7596ff8713c2ee1a326148e835127c4aedd984c8",
    "app/proguard-rules.pro": "344c8faa9b8dd40b8b714341434e2e2e3b0c1a313e5873b10be14159057ca766",
    "app/proguard-rules-diagnostic-probe.pro": "a9c65913a980f263ceb835da89563402c0ddba85675bcbdc5a2c660d171d2721",
}
EXPECTED_REPORTS = {
    "reports/api29.xml": ("Mi A2 - 10", "2ac6876"),
    "reports/api35.xml": ("dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15", "emulator-5554"),
}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def main() -> int:
    errors: list[str] = []
    manifest = json.loads((ROOT / "evidence-manifest.json").read_text(encoding="utf-8"))
    tree = git("rev-parse", f"{COMMIT}^{{tree}}")
    if manifest.get("candidate_commit") != COMMIT or tree != TREE or manifest.get("candidate_tree") != TREE:
        errors.append("candidate commit/tree mismatch")
    if manifest.get("capture_run_id") != "3d40a43e-33b4-43fd-9bf4-a2c959488763":
        errors.append("candidate capture run mismatch")

    for relative, expected in EXPECTED_SOURCES.items():
        try:
            data = subprocess.check_output(["git", "show", f"{COMMIT}:{relative}"], cwd=ROOT)
            if sha256(data) != expected or manifest.get("sources", {}).get(relative) != expected:
                errors.append(f"candidate source digest mismatch: {relative}")
        except subprocess.CalledProcessError:
            errors.append(f"candidate source unavailable: {relative}")

    for relative, expected_identity in EXPECTED_REPORTS.items():
        path = ROOT / relative
        if not path.is_file():
            errors.append(f"report missing: {relative}")
            continue
        report_bytes = path.read_bytes()
        if sha256(report_bytes) != next((r.get("sha256") for r in manifest.get("reports", []) if r.get("path") == relative), None):
            errors.append(f"report digest mismatch: {relative}")
        try:
            root = ET.fromstring(report_bytes)
            if root.tag != "testsuites" or any(root.get(key) != "1" if key == "tests" else root.get(key) != "0" for key in ("tests", "failures", "errors", "skipped")):
                errors.append(f"report is not exactly one passing test: {relative}")
            cases = list(root.iter("testcase"))
            if len(cases) != 1 or cases[0].get("classname") != "com.chimali.security.MainActivityPermissionDiagnosticInstrumentedTest" or cases[0].get("name") != "deniedPermissionWarningOmitsSyntheticKeyFromLogcat":
                errors.append(f"unexpected test case: {relative}")
            props = {p.get("name"): p.get("value") for p in root.iter("property")}
            if props.get("device") != expected_identity[1]:
                errors.append(f"device identity mismatch: {relative}")
            record = next((r for r in manifest.get("reports", []) if r.get("path") == relative), {})
            if record.get("device_name") != expected_identity[0] or record.get("tests") != 1 or record.get("failures") != 0 or record.get("errors") != 0 or record.get("skipped") != 0:
                errors.append(f"manifest test/device counters mismatch: {relative}")
        except ET.ParseError as exc:
            errors.append(f"invalid JUnit XML {relative}: {exc}")

    if manifest.get("variant", {}).get("name") != "diagnosticRelease" or manifest.get("variant", {}).get("debuggable") is not False or manifest.get("variant", {}).get("production_signing_or_r8_claim") is not False:
        errors.append("variant scope is missing or overclaims production evidence")
    if manifest.get("test", {}).get("invokes_activity_callback") is not False:
        errors.append("test scope incorrectly claims Activity callback coverage")
    excerpt = ROOT / "r8-retention-excerpt.txt"
    retention = manifest.get("r8_retention_observation", {})
    if not excerpt.is_file() or sha256(excerpt.read_bytes()) != retention.get("excerpt_sha256"):
        errors.append("R8 retention excerpt missing or mismatched")
    elif "logDeniedStartupPermissions(java.util.Map,kotlin.jvm.functions.Function2)" not in excerpt.read_text(encoding="utf-8"):
        errors.append("R8 excerpt does not identify the retained permission warning method")

    checksum_path = ROOT / "SHA256SUMS.txt"
    if not checksum_path.is_file():
        errors.append("SHA256SUMS.txt missing")
    else:
        listed: set[str] = set()
        for line in checksum_path.read_text(encoding="utf-8").splitlines():
            try:
                expected, relative = line.split("  ", 1)
                path = (ROOT / relative).resolve()
                if not path.is_relative_to(ROOT.resolve()) or not path.is_file() or sha256(path.read_bytes()) != expected:
                    errors.append(f"checksum missing, escaping, or mismatched: {relative}")
                listed.add(relative.replace("\\", "/"))
            except ValueError:
                errors.append(f"malformed checksum line: {line}")
        actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and p != checksum_path}
        if listed != actual:
            errors.append(f"checksum file set mismatch: listed={len(listed)} actual={len(actual)}")

    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors))
        return 1
    print("PASS candidate=d16d1526 reports=2 tests=2 passed=2 API29+API35 sourceFingerprints=5")
    return 0


if __name__ == "__main__":
    sys.exit(main())
