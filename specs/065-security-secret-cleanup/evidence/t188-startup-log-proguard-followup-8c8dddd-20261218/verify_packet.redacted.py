#!/usr/bin/env python3
"""Verify the sealed T188 startup-log/R8 supplement and optional repository binding."""

from __future__ import annotations

import argparse
import csv
import hashlib
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent
CANDIDATE = "8c8dddd564f032ef61031989234a6e0c58d6c09c"
TREE = "391f12006850df34403c5d6e980af4f2251a96dc"


def sha(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", type=pathlib.Path)
    args = parser.parse_args()

    manifest = ROOT / "SHA256SUMS.txt"
    if not manifest.is_file():
        fail("SHA256SUMS.txt missing")
    declared: dict[str, str] = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, rel = line.split("  ", 1)
        if rel in declared:
            fail(f"duplicate manifest entry: {rel}")
        declared[rel] = digest
    actual = {
        p.relative_to(ROOT).as_posix(): sha(p)
        for p in ROOT.rglob("*")
        if p.is_file() and p != manifest
    }
    if declared != actual:
        fail(f"manifest mismatch (missing={set(actual)-set(declared)}, extra={set(declared)-set(actual)}, changed={[k for k in set(actual)&set(declared) if actual[k] != declared[k]]})")

    candidate_text = (ROOT / "candidate.txt").read_text(encoding="utf-8")
    if CANDIDATE not in candidate_text or TREE not in candidate_text:
        fail("candidate identity file mismatch")

    report = ET.parse(ROOT / "reports/TEST-ASUS_AI2302 - 15.xml").getroot()
    if report.attrib.get("tests") != "1" or any(report.attrib.get(k) != "0" for k in ("failures", "errors", "skipped")):
        fail("JUnit aggregate is not 1/1 pass")
    testcase = report.find(".//testcase")
    if testcase is None or testcase.attrib.get("name") != "deniedPermissionWarningOmitsSyntheticKeyFromLogcat":
        fail("focused JUnit case missing")
    if report.find(".//property[@name='device'][@value='[redacted-device]']") is None:
        fail("JUnit device identity mismatch")

    excerpt = (ROOT / "r8-retention-excerpt.txt").read_text(encoding="utf-8")
    if "logDeniedStartupPermissions(java.util.Map,kotlin.jvm.functions.Function2)" not in excerpt:
        fail("R8 mapping excerpt does not retain expected method")
    log = (ROOT / "reports/startup-warning-logcat.txt").read_text(encoding="utf-8")
    if "Some startup permissions were denied at startup." not in log or "SEC065_PERMISSION_BEGIN_" not in log or "SEC065_PERMISSION_END_" not in log:
        fail("captured Logcat does not show fixed warning between markers")
    if "SEC065_PERMISSION_" in log.split("Some startup permissions were denied at startup.", 1)[1].split("SEC065_PERMISSION_END_", 1)[0]:
        fail("synthetic permission marker appears in captured warning segment")
    transcript = (ROOT / "gradle-run.txt").read_text(encoding="utf-8")
    if "BUILD SUCCESSFUL" not in transcript or "Exit code: 0" not in transcript or "connectedDiagnosticReleaseAndroidTest" not in transcript:
        fail("Gradle transcript does not show successful focused run")
    r8_transcript = (ROOT / "r8-build.txt").read_text(encoding="utf-8")
    if "BUILD SUCCESSFUL" not in r8_transcript or "Exit code: 0" not in r8_transcript or "minifyDiagnosticReleaseWithR8" not in r8_transcript:
        fail("captured R8 rebuild transcript is missing or unsuccessful")

    if args.repository:
        repo = args.repository.resolve()
        tree = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{CANDIDATE}^{{tree}}"], text=True).strip()
        if tree != TREE:
            fail(f"candidate tree mismatch: {tree}")
        with (ROOT / "source-bindings.csv").open(encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                blob = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{CANDIDATE}:{row['path']}"], text=True).strip()
                if blob != row["git_blob"]:
                    fail(f"Git blob mismatch: {row['path']}")
                content = subprocess.check_output(["git", "-C", str(repo), "show", f"{CANDIDATE}:{row['path']}"], text=False)
                if hashlib.sha256(content).hexdigest() != row["sha256"]:
                    fail(f"source snapshot mismatch: {row['path']}")
                snapshot = ROOT / "candidate-source" / pathlib.Path(row["path"])
                if not snapshot.is_file() or sha(snapshot) != row["sha256"]:
                    fail(f"included source snapshot mismatch: {row['path']}")
    print(f"PASS: {len(declared)} packet hashes; candidate/tree; ASUS API 35 JUnit 1/1; R8 method retention excerpt; bounded Logcat assertion" + ("; Git source bindings" if args.repository else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
