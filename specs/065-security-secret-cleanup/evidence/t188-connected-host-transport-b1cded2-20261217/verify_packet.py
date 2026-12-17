#!/usr/bin/env python3
"""Verify exact candidate bindings for the T188 connected-host packet."""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

COMMIT = "b1cded2d8976bfdf0e3d50299f869352059122f6"
TREE = "1184fbb1a4a0899936b17f6b998759713de4803f"
SOURCES = {
    "Fido2Transport.kt": (
        "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/Fido2Transport.kt",
        "31093aa8b3d125ec74881f0efc7a804eb59d6e93",
    ),
    "ProcessTransportSelectionTest.kt": (
        "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/ProcessTransportSelectionTest.kt",
        "ff8b7620128f004fbdf8cb0175594ddbd16938cd",
    ),
}


def git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", type=Path, required=True)
    repo = parser.parse_args().repository.resolve()
    here = Path(__file__).resolve().parent
    if git(repo, "rev-parse", COMMIT) != COMMIT or git(repo, "rev-parse", f"{COMMIT}^{{tree}}") != TREE:
        raise SystemExit("FAIL: candidate commit/tree mismatch")
    for snapshot, (path, expected_blob) in SOURCES.items():
        if git(repo, "rev-parse", f"{COMMIT}:{path}") != expected_blob:
            raise SystemExit(f"FAIL: source Git blob mismatch: {path}")
        actual = subprocess.check_output(["git", "-C", str(repo), "show", f"{COMMIT}:{path}"])
        if hashlib.sha256(actual).hexdigest() != hashlib.sha256((here / snapshot).read_bytes()).hexdigest():
            raise SystemExit(f"FAIL: source snapshot mismatch: {path}")
    root = ET.parse(here / "ProcessTransportSelectionTest.xml").getroot()
    expected = {"name": "com.chimali.fido2.data.transport.ProcessTransportSelectionTest", "tests": "19", "failures": "0", "errors": "0", "skipped": "0"}
    if any(root.get(key) != value for key, value in expected.items()):
        raise SystemExit(f"FAIL: JUnit summary mismatch: {root.attrib}")
    print("PASS: candidate/tree, two source blobs/snapshots, and 19/19 host report verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
