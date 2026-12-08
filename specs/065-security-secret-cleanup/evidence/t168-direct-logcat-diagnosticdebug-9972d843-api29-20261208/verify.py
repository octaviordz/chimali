#!/usr/bin/env python3
"""Verify exact-candidate diagnosticDebug direct Logcat evidence."""

from __future__ import annotations

import csv
import hashlib
import json
import pathlib
import subprocess
import sys


HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
COMMIT = "9972d843a02d1f924519e8c8f5875feb67ea22d6"
TREE = "e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b"
ROW_ID = "U-APP-DIAG-DIRECT-SINK-DEBUG-001"
SOURCES = {
    "app/src/androidTestDiagnosticDebug/kotlin/com/chimali/security/DirectFidoPerformanceLogcatPrivacyTest.kt": ("b835984b1646ec5e551c99c90ac620ee03240c86", "908ed1cf86fef7bc1d25be268d7d55c124626cf60ef0f49112dfb030aa17b31f"),
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt": ("987f0cdcc0863c0f9cfdd3a028886d8131b6311b", "9f56c17a105a83799f559909b90248981d87cc47a625a923343b1dd0f081f840"),
    "app/build.gradle.kts": ("38a76c02a1a6a4e79798972c8cdceecf9cb38a74", "6f3bce714cf95bb8e4b34e9b7596ff8713c2ee1a326148e835127c4aedd984c8"),
}


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=REPO, text=True, stderr=subprocess.STDOUT).strip()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def main() -> int:
    try:
        data = json.loads((HERE / "run.json").read_text(encoding="utf-8"))
        require(git("cat-file", "-t", COMMIT) == "commit", "candidate commit missing")
        require(git("show", "-s", "--format=%T", COMMIT) == TREE, "candidate tree mismatch")
        require(data.get("candidate_commit") == COMMIT and data.get("candidate_tree") == TREE, "run candidate binding mismatch")
        for path, (blob, digest) in SOURCES.items():
            require(git("rev-parse", f"{COMMIT}:{path}") == blob, f"candidate blob mismatch: {path}")
            contents = subprocess.check_output(["git", "show", f"{COMMIT}:{path}"], cwd=REPO)
            require(hashlib.sha256(contents).hexdigest() == digest, f"candidate source hash mismatch: {path}")
            require(data["source_sha256"].get(path) == digest, f"metadata source hash mismatch: {path}")

        build = (HERE / "gradle-build.txt").read_text(encoding="utf-8", errors="replace")
        require("assembleDiagnosticDebug" in build and "assembleDiagnosticDebugAndroidTest" in build and "BUILD SUCCESSFUL" in build, "build transcript incomplete")
        device = (HERE / "device-run.txt").read_text(encoding="utf-8", errors="replace")
        for token in ("Device API: 29", "com.chimali.diagnosticdebug", "com.chimali.diagnosticdebug.test", "DirectFidoPerformanceLogcatPrivacyTest:.", "OK (1 test)", "uninstall exit codes target=0 test=0", "unrelated package check: package:com.chimali.diagnosticrelease.t122probe"):
            require(token in device, f"device transcript missing: {token}")
        require(data.get("test") == "com.chimali.security.DirectFidoPerformanceLogcatPrivacyTest#directPerformanceLogcatSinkEmitsOnlyFixedOperationAndTimingFields", "test method mismatch")
        require(data.get("result", {}).get("passed") == 1 and data["result"].get("failures") == 0 and data["result"].get("errors") == 0, "test result metadata mismatch")

        csv_path = REPO / "specs/065-security-secret-cleanup/evidence/t168-independent-review-response-9972d843-20261208/t168-independent-review-response-completed.csv"
        with csv_path.open(encoding="utf-8-sig", newline="") as stream:
            rows = [row for row in csv.DictReader(stream) if row.get("usage_id") == ROW_ID]
        require(len(rows) == 1 and rows[0].get("reviewer_disposition") == "Unresolved", "reviewer row changed or missing")
        print("PASS: exact 9972 candidate/tree and relevant source blobs verified")
        print("PASS: diagnosticDebug build and API 29 direct-sink test verified (1/1)")
        print("PASS: temporary package cleanup and unchanged reviewer status verified")
        return 0
    except (AssertionError, OSError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
