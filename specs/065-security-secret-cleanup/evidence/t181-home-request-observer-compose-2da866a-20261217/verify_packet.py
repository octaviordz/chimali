#!/usr/bin/env python3
"""Verify source and candidate bindings for the T181 Compose follow-up."""

from __future__ import annotations

import argparse
import hashlib
import subprocess
from pathlib import Path

COMMIT = "2da866a8d65947f6431cc996828a408eca129718"
TREE = "2806dd6184c2769d788df527f4c4d64a43dd46c2"
SOURCES = {
    "Fido2HomeEventObserverLifecycleTest.kt": (
        "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/presentation/ui/Fido2HomeEventObserverLifecycleTest.kt",
        "888196fa89a7b7f4c70e635fffbc28a718a0ee06",
    ),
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
            raise SystemExit(f"FAIL: candidate Git blob mismatch: {path}")
        actual = subprocess.check_output(["git", "-C", str(repo), "show", f"{COMMIT}:{path}"])
        if hashlib.sha256(actual).hexdigest() != hashlib.sha256((here / snapshot).read_bytes()).hexdigest():
            raise SystemExit(f"FAIL: source snapshot mismatch: {path}")
    print("PASS: exact candidate/tree and four source Git blobs/snapshots verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
