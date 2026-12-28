#!/usr/bin/env python3
"""Check the retained clean compile transcript against the exact T260 candidate."""

from __future__ import annotations

import argparse
import hashlib
import subprocess
from pathlib import Path

COMMIT = "d882912acb6f17c1087a077d70295b99257259bc"
TREE = "f11f6c41f553c0c8b466cca0477d0a065eac9ad8"
PARENT = "db78f38c470f980d2fb9a05aa513238a7538cb5b"
SOURCE = "app/src/androidTest/kotlin/com/chimali/ProductionProviderRegistrationTest.kt"
BLOB = "854501bc6cd513473623a7c116e4781c689eeedd"
SOURCE_SHA256 = "eeea25eec7bf808a9244205f5fab5761e10b59aef0c4cf9780fe3ca53613a7ab"


def git(repository: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repository), *args], text=True).strip()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", type=Path, required=True)
    parser.add_argument("--log", type=Path, required=True)
    args = parser.parse_args()
    repository = args.repository.resolve()
    log_path = args.log.resolve()
    log = log_path.read_text(encoding="utf-8-sig")

    checks = {
        "commit": git(repository, "rev-parse", COMMIT),
        "tree": git(repository, "rev-parse", f"{COMMIT}^{{tree}}"),
        "parent": git(repository, "rev-parse", f"{COMMIT}^"),
        "source blob": git(repository, "rev-parse", f"{COMMIT}:{SOURCE}"),
        "source SHA-256": hashlib.sha256(subprocess.check_output(["git", "-C", str(repository), "show", f"{COMMIT}:{SOURCE}"])).hexdigest(),
    }
    expected = {"commit": COMMIT, "tree": TREE, "parent": PARENT, "source blob": BLOB, "source SHA-256": SOURCE_SHA256}
    if checks != expected:
        raise SystemExit(f"FAIL: candidate source binding mismatch: {checks}")

    required = (
        "Elevated clean build retry start UTC:",
        "JDK: JetBrains JBR 21.0.10",
        ":app:compileShrunkDebugAndroidTestKotlin --no-daemon --offline --rerun-tasks",
        "BUILD SUCCESSFUL in 1m 3s",
        "156 actionable tasks: 156 executed",
        "Elevated retry exit code: 0",
    )
    missing = [item for item in required if item not in log]
    if missing:
        raise SystemExit(f"FAIL: successful clean compile transcript missing markers: {missing}")
    if ":app:connected" in log or "Instrumentation run completed" in log:
        raise SystemExit("FAIL: compile-only transcript unexpectedly indicates connected instrumentation")

    print("PASS: exact candidate commit/tree/parent/test blob and source SHA-256")
    print("PASS: JBR 21.0.10 / offline Gradle 9.6 focused compile success, 156 tasks executed")
    print("PASS: transcript is compile-only; no connected instrumentation result is claimed")


if __name__ == "__main__":
    main()
