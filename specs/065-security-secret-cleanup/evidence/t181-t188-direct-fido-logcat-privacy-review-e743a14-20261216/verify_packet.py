#!/usr/bin/env python3
"""Check packet self-integrity and included source/run bindings."""

from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    errors: list[str] = []
    manifest = ROOT / "SHA256SUMS.txt"
    for line in manifest.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        expected, relative = line.split("  ", 1)
        path = ROOT / relative
        if not path.is_file():
            errors.append(f"missing: {relative}")
        elif sha256(path) != expected:
            errors.append(f"digest mismatch: {relative}")

    bindings = ROOT / "source-bindings.csv"
    with bindings.open(newline="", encoding="utf-8-sig") as stream:
        for row in csv.DictReader(stream):
            copied_name = {
                "app/src/androidTestDiagnosticDebug/kotlin/com/chimali/security/DirectFidoPerformanceLogcatPrivacyTest.kt": "DirectFidoPerformanceLogcatPrivacyTest-diagnosticDebug.kt",
                "app/src/androidTestDiagnosticRelease/kotlin/com/chimali/security/DirectFidoPerformanceLogcatPrivacyTest.kt": "DirectFidoPerformanceLogcatPrivacyTest-diagnosticRelease.kt",
                "app/build.gradle.kts": "app-build.gradle.kts",
                "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt": "BaselineMeasurements.kt",
            }.get(row["path"])
            if copied_name is None:
                errors.append(f"unmapped source row: {row['path']}")
                continue
            copied = ROOT / "inputs" / copied_name
            if not copied.is_file() or sha256(copied) != row["sha256"]:
                errors.append(f"source copy digest mismatch: inputs/{copied_name}")

    for name in ("diagnosticDebug-instrumentation.txt", "diagnosticRelease-instrumentation.txt"):
        transcript = (ROOT / "runs" / name).read_text(encoding="utf-8-sig")
        if "OK (1 test)" not in transcript:
            errors.append(f"successful single-test result missing: runs/{name}")

    for line in (ROOT / "runs" / "installed-apk-hashes.txt").read_text(encoding="utf-8-sig").splitlines():
        local = re.search(r"sha256=([0-9a-f]{64})", line)
        installed = re.search(r"installed_sha256=([0-9a-f]{64})", line)
        if not local or not installed or local.group(1) != installed.group(1):
            errors.append(f"local/installed APK digest mismatch: {line}")

    if errors:
        print("FAIL:")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print("PASS: manifest entries, source copies, instrumentation outcomes, and local/installed APK digests verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
