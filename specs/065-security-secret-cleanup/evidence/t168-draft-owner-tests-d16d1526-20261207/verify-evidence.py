#!/usr/bin/env python3
"""Verify the exact-candidate typed draft source and captured JUnit report."""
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
SOURCES = {
    "feature/vault/src/main/java/com/chimali/feature/vault/ui/PasswordDraft.kt": "051cde221ee093457c7964554e442023690708255bfa5f708e12d282123265e8",
    "feature/vault/src/main/java/com/chimali/feature/vault/ui/CreditCardDraft.kt": "24cdd8e7d975e45601b0600d00643a9cabacc8c023833fb11587c78ec3271e1a",
    "feature/vault/src/main/java/com/chimali/feature/vault/ui/SecureNoteDraft.kt": "5cffb773386126f89ea6541629c4e5fa758ccfdfe92597e5797a05dc3408dfa8",
    "feature/vault/src/main/java/com/chimali/feature/vault/ui/MutableDraftField.kt": "1aa4f3fdd4001708373001f18fa283218954388e5ec40e34c9fab096fcb7e7ab",
    "feature/vault/src/test/java/com/chimali/feature/vault/ui/MutableDraftFieldTest.kt": "aa5e668de46867c03147843d73115f3a4dd6c51bf5d2ef78230af02bdd7dcd44",
}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    errors: list[str] = []
    manifest = json.loads((ROOT / "evidence-manifest.json").read_text(encoding="utf-8"))
    tree = subprocess.check_output(["git", "rev-parse", f"{COMMIT}^{{tree}}"], cwd=ROOT, text=True).strip()
    if manifest.get("candidate_commit") != COMMIT or manifest.get("candidate_tree") != TREE or tree != TREE:
        errors.append("candidate commit/tree identity mismatch")
    if manifest.get("capture_run_id") != "3d40a43e-33b4-43fd-9bf4-a2c959488763":
        errors.append("capture run mismatch")
    for path, expected in SOURCES.items():
        try:
            data = subprocess.check_output(["git", "show", f"{COMMIT}:{path}"], cwd=ROOT)
            if sha(data) != expected or manifest.get("sources", {}).get(path) != expected:
                errors.append(f"candidate source digest mismatch: {path}")
        except subprocess.CalledProcessError:
            errors.append(f"candidate source missing: {path}")

    report = manifest.get("report", {})
    report_path = ROOT / report.get("path", "")
    if not report_path.is_file() or sha(report_path.read_bytes()) != report.get("sha256"):
        errors.append("captured JUnit report missing or digest mismatch")
    else:
        try:
            suite = ET.parse(report_path).getroot()
            expected_counts = {"tests": "4", "failures": "0", "errors": "0", "skipped": "0"}
            if suite.tag != "testsuite" or any(suite.get(k) != v for k, v in expected_counts.items()):
                errors.append("JUnit suite counters do not match the manifest")
            names = {node.get("name") for node in suite.findall("testcase")}
            if names != {
                "replacementErasesPreviousStorageAndSubmissionRemainsIndependent",
                "lateInputAfterClosureIsIgnoredWithoutReadingOrCopyingIt",
                "failedReplacementPreservesRetryValueAndBorrowedSlicesAreWiped",
                "typedDraftsOwnAllMainFieldsAndRedactDiagnostics",
            }:
                errors.append("JUnit test case names mismatch")
            if suite.get("name") != report.get("suite") or report.get("key_test_case") not in names:
                errors.append("JUnit suite identity or mapped test case mismatch")
        except ET.ParseError as exc:
            errors.append(f"invalid JUnit XML: {exc}")

    sums = ROOT / "SHA256SUMS.txt"
    if not sums.is_file():
        errors.append("SHA256SUMS.txt missing")
    else:
        listed: set[str] = set()
        for line in sums.read_text(encoding="utf-8").splitlines():
            try:
                expected, relative = line.split("  ", 1)
                target = (ROOT / relative).resolve()
                if not target.is_relative_to(ROOT.resolve()) or not target.is_file() or sha(target.read_bytes()) != expected:
                    errors.append(f"checksum mismatch or unsafe path: {relative}")
                listed.add(relative.replace("\\", "/"))
            except ValueError:
                errors.append(f"malformed checksum entry: {line}")
        actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and p != sums}
        if listed != actual:
            errors.append(f"checksum file set mismatch: listed={len(listed)} actual={len(actual)}")

    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1
    print("PASS candidate=d16d1526 draftRows=3 sourceFiles=5 reportTests=4 failures=0 errors=0 skips=0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
