#!/usr/bin/env python3
"""Verify the exact-candidate T181 home request observer packet."""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

COMMIT = "9905bc4449790f4e83ca3cebd25983f60e08e59d"
TREE = "1d6257c8eede2b91be9cf62f7087d7adbf24adc4"
SOURCES = {
    "Fido2HomeScreen.kt": (
        "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/Fido2HomeScreen.kt",
        "de65a39a5d0149c1857422c3e32b57ebbd0f06f4",
    ),
    "Fido2HomeViewModel.kt": (
        "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/Fido2HomeViewModel.kt",
        "92cedd4acd46be52672995fbba68dcd9a1fce362",
    ),
    "PendingRequestNavigationTracker.kt": (
        "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/navigation/PendingRequestNavigationTracker.kt",
        "b5283d30469a81d4eb8e5e3f9286fa6cfee67609",
    ),
    "PendingRequestNavigationTrackerTest.kt": (
        "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/presentation/navigation/PendingRequestNavigationTrackerTest.kt",
        "e70a0020749d676a972cc245cbb39391db3d5b43",
    ),
}


def git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", type=Path, required=True)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    repo = args.repository.resolve()
    if git(repo, "rev-parse", COMMIT) != COMMIT:
        raise SystemExit("FAIL: candidate commit is unavailable")
    if git(repo, "rev-parse", f"{COMMIT}^{{tree}}") != TREE:
        raise SystemExit("FAIL: candidate tree mismatch")
    for snapshot, (path, expected_blob) in SOURCES.items():
        actual_blob = git(repo, "rev-parse", f"{COMMIT}:{path}")
        if actual_blob != expected_blob:
            raise SystemExit(f"FAIL: candidate Git blob mismatch: {path}")
        actual = subprocess.check_output(["git", "-C", str(repo), "show", f"{COMMIT}:{path}"])
        if hashlib.sha256(actual).hexdigest() != hashlib.sha256((here / snapshot).read_bytes()).hexdigest():
            raise SystemExit(f"FAIL: packet source snapshot mismatch: {path}")
    root = ET.parse(here / "PendingRequestNavigationTrackerTest.xml").getroot()
    expected = {"name": "com.chimali.fido2.presentation.navigation.PendingRequestNavigationTrackerTest", "tests": "4", "failures": "0", "errors": "0", "skipped": "0"}
    if any(root.get(key) != value for key, value in expected.items()):
        raise SystemExit(f"FAIL: JUnit summary mismatch: {root.attrib}")
    print("PASS: exact candidate/tree, four source blobs/snapshots, and 4/4 host report verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
