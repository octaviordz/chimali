#!/usr/bin/env python3
"""Verify the candidate binding and focused T234 API 35 instrumentation result."""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

EXPECTED_COMMIT = "0be6f33caa257dce4947f9464c13d3e8f3302b5b"
EXPECTED_TREE = "17bce5c8deded8e50fbaebe7bd5aa743b3a1053d"
EXPECTED_PARENT = "3e25fec8c972ab1b5b0bd40e63ab9cac09663fd6"
EXPECTED_ORIGINAL_PACKET_SHA256 = "a1e5ba350e73590170616412ea2b4fc55076ea409cb04503e2f2234b1653d965"
EXPECTED_TEST = "com.chimali.fido2.presentation.ui.BiometricPromptComponentIdentityBoundaryDeviceTest"
EXPECTED_CASE = "promptReceivesCurrentIdentityAndCancelsWhenIdentityChangesOrComponentDisposes"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_manifest(root: Path) -> None:
    manifest = root / "SHA256SUMS.txt"
    listed: dict[str, str] = {}
    for line in manifest.read_text(encoding="ascii").splitlines():
        digest, name = line.split("  ", 1)
        if name in listed:
            raise ValueError(f"duplicate manifest entry: {name}")
        listed[name] = digest.lower()
    actual = {
        path.name for path in root.iterdir()
        if path.is_file() and path.name != "SHA256SUMS.txt"
    }
    if actual != set(listed):
        raise ValueError("manifest does not cover the exact packet file set")
    for name, expected in listed.items():
        if sha(root / name) != expected:
            raise ValueError(f"SHA-256 mismatch: {name}")


def verify_original_packet(root: Path) -> None:
    archive = root / "original-zero-test-review-packet-3e25fec8.zip"
    if sha(archive) != EXPECTED_ORIGINAL_PACKET_SHA256:
        raise ValueError("original review packet digest mismatch")
    with zipfile.ZipFile(archive) as bundle:
        if bundle.testzip() is not None:
            raise ValueError("original review packet ZIP CRC failure")
        manifest = bundle.read("SHA256SUMS.txt").decode("ascii").splitlines()
        listed: dict[str, str] = {}
        for line in manifest:
            digest, name = line.split("  ", 1)
            if name in listed:
                raise ValueError(f"duplicate original-packet entry: {name}")
            listed[name] = digest.lower()
        actual = {
            name for name in bundle.namelist()
            if not name.endswith("/") and name != "SHA256SUMS.txt"
        }
        if actual != set(listed):
            raise ValueError("original packet manifest does not cover exact archive members")
        for name, expected in listed.items():
            if hashlib.sha256(bundle.read(name)).hexdigest() != expected:
                raise ValueError(f"original packet member hash mismatch: {name}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True, type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    verify_manifest(root)
    verify_original_packet(root)

    identity = subprocess.check_output(
        ["git", "-C", str(args.repository.resolve()), "show", "-s", "--format=%H%n%T%n%P", EXPECTED_COMMIT],
        text=True,
    ).splitlines()
    if len(identity) != 3 or identity[0] != EXPECTED_COMMIT or identity[1] != EXPECTED_TREE:
        raise ValueError("candidate commit/tree mismatch")
    if identity[2].split()[0] != EXPECTED_PARENT:
        raise ValueError("candidate parent mismatch")

    report = ET.parse(root / "api35-device-test-result.xml").getroot()
    suite = report.find(f"testsuite[@name='{EXPECTED_TEST}']")
    if suite is None:
        raise ValueError("expected focused test suite missing")
    totals = tuple(int(report.get(name, "-1")) for name in ("tests", "failures", "errors", "skipped"))
    suite_totals = tuple(int(suite.get(name, "-1")) for name in ("tests", "failures", "errors", "skipped"))
    if totals != (1, 0, 0, 0) or suite_totals != totals:
        raise ValueError(f"unexpected test totals: root={totals}, suite={suite_totals}")
    cases = suite.findall("testcase")
    if len(cases) != 1 or cases[0].get("name") != EXPECTED_CASE:
        raise ValueError("focused testcase identity mismatch")
    if suite.find("failure") is not None or suite.find("error") is not None:
        raise ValueError("focused testcase contains failure/error")

    print(f"PASS: exact candidate {EXPECTED_COMMIT} / tree {EXPECTED_TREE}; API 35 focused test 1/1")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, subprocess.CalledProcessError, ET.ParseError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
