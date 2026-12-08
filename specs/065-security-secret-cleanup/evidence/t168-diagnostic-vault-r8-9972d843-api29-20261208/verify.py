#!/usr/bin/env python3
"""Verify T168 candidate-bound diagnosticRelease API 29 evidence."""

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
ROW_ID = "U-APP-DIAGNOSTIC-VAULT-R8-001"
SOURCES = {
    "app/proguard-rules-diagnostic-vault.pro": ("b8bcc1aa1c054736852c4c4fcc9c068e9f779a79", "b427fc93b51cdde16b039298f79296052e81c1eb359b2e604275fec94b629007"),
    "app/build.gradle.kts": ("38a76c02a1a6a4e79798972c8cdceecf9cb38a74", "6f3bce714cf95bb8e4b34e9b7596ff8713c2ee1a326148e835127c4aedd984c8"),
    "app/src/androidTest/kotlin/com/chimali/di/VaultPasskeyWiringTest.kt": ("62dfa8d6546c798a74a8885ad2197d58b0122ad4", "796f80f1cb49ecba98a0d4d1a24c5b3861e40892bb910837fa7601b023a8ed02"),
}


def run(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=REPO, text=True, stderr=subprocess.STDOUT).strip()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def sha(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    try:
        metadata = json.loads((HERE / "run.json").read_text(encoding="utf-8"))
        require(run("cat-file", "-t", COMMIT) == "commit", "candidate commit missing")
        require(run("show", "-s", "--format=%T", COMMIT) == TREE, "candidate tree mismatch")
        require(metadata["candidate_commit"] == COMMIT and metadata["candidate_tree"] == TREE, "run metadata candidate mismatch")

        for path, (blob, digest) in SOURCES.items():
            require(run("rev-parse", f"{COMMIT}:{path}") == blob, f"candidate blob mismatch: {path}")
            contents = subprocess.check_output(["git", "show", f"{COMMIT}:{path}"], cwd=REPO)
            require(hashlib.sha256(contents).hexdigest() == digest, f"candidate source digest mismatch: {path}")
            require(metadata["source_sha256"].get(path) == digest, f"metadata source digest mismatch: {path}")

        build = (HERE / "gradle-build.txt").read_text(encoding="utf-8", errors="replace")
        require("assembleDiagnosticRelease" in build and "assembleDiagnosticReleaseAndroidTest" in build and "BUILD SUCCESSFUL" in build, "build transcript missing required successful tasks")
        device = (HERE / "device-run.txt").read_text(encoding="utf-8", errors="replace")
        for fragment in ("Device API: 29", "com.chimali.diagnosticrelease", "com.chimali.diagnosticrelease.test", "OK (1 test)", "uninstall exit codes target=0 test=0", "package:com.chimali.diagnosticrelease.t122probe"):
            require(fragment in device, f"device run transcript missing: {fragment}")
        require(metadata["test"] == "com.chimali.di.VaultPasskeyWiringTest#productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection", "test method metadata mismatch")
        require(metadata["result"] == {"tests": 1, "passed": 1, "failures": 0, "errors": 0, "skipped": 0, "instrumentation_result": "OK (1 test)"}, "run result metadata mismatch")

        csv_path = REPO / "specs/065-security-secret-cleanup/evidence/t168-independent-review-response-9972d843-20261208/t168-independent-review-response-completed.csv"
        with csv_path.open(encoding="utf-8-sig", newline="") as stream:
            rows = [row for row in csv.DictReader(stream) if row.get("usage_id") == ROW_ID]
        require(len(rows) == 1 and rows[0].get("reviewer_disposition") == "Unresolved", "reviewer row changed or missing; do not overwrite it")
        require("No exact-d441834 runtime supplement" in rows[0].get("reviewer_runtime_applicability_and_evidence", ""), "expected stale rationale context changed")
        print("PASS: exact 9972 candidate/tree and source blobs verified")
        print("PASS: diagnosticRelease build transcript and API 29 1/1 result verified")
        print("PASS: isolated target/test cleanup and unchanged reviewer row verified")
        print("PASS: reviewer disposition remains Unresolved pending independent reassessment")
        return 0
    except (AssertionError, OSError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
