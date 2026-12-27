#!/usr/bin/env python3
"""Fail-closed verifier for c90 clipboard process-interruption evidence."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

C90_COMMIT = "c90dcff66996510ae0f74a2b2fbf94654fe0fc55"
C90_TREE = "fac6ddcd75d9f2b6b84023a50e7e010af0a956e2"
HEX64 = re.compile(r"^[0-9a-f]{64}$")
REQUIRED_INPUTS = {
    "app/build.gradle.kts",
    "app/src/clipboardAudit/AndroidManifest.xml",
    "app/src/clipboardAudit/java/com/chimali/security/ClipboardTargetCopyActivity.kt",
    "app/src/androidTest/AndroidManifest.xml",
    "app/src/androidTest/java/com/chimali/security/ClipboardObserverActivity.java",
    "gradle/wrapper/gradle-wrapper.properties",
    "gradle/libs.versions.toml",
    "settings.gradle.kts",
}
HARNESS_FILES = {
    "tools/security/run-clipboard-observation.ps1",
    "tools/security/clipboard-observation-classification.ps1",
    "tools/security/test-clipboard-controller-synthetic.ps1",
    "tools/security/record-t170-build-provenance.py",
    "tools/security/finalize_t170_process_run.py",
    "tools/security/verify_t170_process_evidence.py",
    "tools/security/test_verify_t170_process_evidence.py",
}


class VerificationError(ValueError):
    pass


def _fail(message: str) -> None:
    raise VerificationError(message)


def _json(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        _fail(f"invalid or unreadable JSON {path.name}: {exc}")
    if not isinstance(value, dict):
        _fail(f"JSON root must be an object: {path.name}")
    return value


def _git(root: Path, *args: str) -> str:
    try:
        return subprocess.check_output(["git", *args], cwd=root, text=True, stderr=subprocess.STDOUT).strip()
    except (OSError, subprocess.CalledProcessError) as exc:
        _fail(f"git verification failed: {exc}")


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    try:
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
    except OSError as exc:
        _fail(f"cannot read evidence input {path}: {exc}")
    return digest.hexdigest()


def _contained(root: Path, relative: str) -> Path:
    path = (root / relative).resolve()
    try:
        path.relative_to(root.resolve())
    except ValueError:
        _fail(f"path escapes repository: {relative}")
    return path


def _candidate_input_paths(root: Path) -> set[str]:
    tracked = _git(root, "ls-files", "-z").split("\0")
    prefixes = ("app/", "core/", "feature/", "gradle/", "buildSrc/", "build-logic/")
    root_files = {"build.gradle.kts", "settings.gradle.kts", "gradle.properties"}
    return {path for path in tracked if path and (path.startswith(prefixes) or path in root_files)}


def _check_artifact(root: Path, entry: dict, name: str) -> str:
    relative = entry.get("path")
    expected = entry.get("sha256")
    if not isinstance(relative, str) or not isinstance(expected, str) or not HEX64.fullmatch(expected):
        _fail(f"malformed {name} APK receipt")
    path = _contained(root, relative)
    if not path.is_file():
        _fail(f"missing {name} APK; stale or absent binary cannot be accepted")
    actual = _sha256(path)
    if actual != expected:
        _fail(f"{name} APK digest does not match build receipt; stale binary rejected")
    if entry.get("bytes") != path.stat().st_size:
        _fail(f"{name} APK byte count does not match build receipt")
    return actual


def verify_bundle(repository: Path, evidence: Path, *, expected_commit: str = C90_COMMIT,
                  expected_tree: str = C90_TREE, required_inputs: set[str] | None = None) -> dict:
    root = repository.resolve()
    evidence = evidence.resolve()
    try:
        evidence.relative_to(root)
    except ValueError:
        _fail("evidence directory must be inside the candidate checkout")

    actual_commit = _git(root, "rev-parse", "HEAD")
    actual_tree = _git(root, "rev-parse", "HEAD^{tree}")
    if actual_commit != expected_commit or actual_tree != expected_tree:
        _fail("candidate commit/tree does not match the required c90 identity")

    build_path = evidence / "build-provenance.json"
    if not build_path.is_file():
        _fail("missing build-provenance.json build receipt")
    build = _json(build_path)
    if build.get("schemaVersion") != 1 or build.get("candidateCommit") != actual_commit or build.get("candidateTree") != actual_tree:
        _fail("build receipt candidate identity mismatch")
    if build.get("candidateProductInputsExact") is not True or build.get("buildExitCode") != 0:
        _fail("build receipt does not establish successful build from exact candidate product inputs")
    if build.get("gradleVersion") != "9.6.0" or not isinstance(build.get("jdkVersion"), str):
        _fail("build receipt toolchain identity is missing or unexpected")
    inputs = build.get("inputs")
    input_contract = REQUIRED_INPUTS if required_inputs is None else required_inputs
    if not isinstance(inputs, dict) or not input_contract.issubset(inputs):
        _fail("build receipt omits required source, harness or Gradle inputs")
    if required_inputs is None and set(inputs) != _candidate_input_paths(root):
        _fail("build input inventory is incomplete or contains paths outside the candidate build scope")
    for relative, entry in inputs.items():
        if not isinstance(entry, dict):
            _fail(f"malformed build input receipt: {relative}")
        path = _contained(root, relative)
        if not path.is_file() or _sha256(path) != entry.get("sha256"):
            _fail(f"build input digest mismatch: {relative}")
        committed_blob = _git(root, "rev-parse", f"{actual_commit}:{relative}")
        if committed_blob != entry.get("gitBlob") or _git(root, "hash-object", relative) != committed_blob:
            _fail(f"build input {relative} does not match candidate Git blob")

    harness_inputs = build.get("harnessInputs")
    if not isinstance(harness_inputs, dict) or not HARNESS_FILES.issubset(harness_inputs):
        _fail("build provenance omits the T170 observation harness hashes")
    for relative, expected in harness_inputs.items():
        path = _contained(root, relative)
        if not path.is_file() or _sha256(path) != expected:
            _fail(f"observation harness digest mismatch: {relative}")

    build_log = build.get("buildLog")
    if not isinstance(build_log, dict):
        _fail("build receipt has no retained Gradle transcript binding")
    build_log_path = evidence / str(build_log.get("path", ""))
    if not build_log_path.is_file() or _sha256(build_log_path) != build_log.get("sha256"):
        _fail("Gradle build transcript is missing or does not match its receipt")

    template_path = evidence / "review-response-template.csv"
    if not template_path.is_file():
        _fail("missing corrected review-response-template.csv")
    try:
        with template_path.open("r", encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.reader(stream))
    except (OSError, csv.Error) as exc:
        _fail(f"cannot parse reviewer response template: {exc}")
    if len(rows) != 2 or not rows[0] or len(rows[0]) != len(rows[1]):
        _fail("review-response-template.csv has a malformed row or trailing field")

    artifacts = build.get("artifacts")
    if not isinstance(artifacts, dict):
        _fail("build receipt has no APK artifact map")
    target_sha = _check_artifact(root, artifacts.get("targetApk", {}), "target")
    observer_sha = _check_artifact(root, artifacts.get("observerApk", {}), "observer")
    build_digest = _sha256(build_path)

    run_files = sorted(evidence.glob("run-*.json"))
    if len(run_files) != 2:
        _fail("exactly two process run receipts are required")
    cases: set[str] = set()
    observed_pids: set[int] = set()
    for path in run_files:
        run = _json(path)
        case = run.get("case")
        if case not in {"process-termination", "process-death"} or case in cases:
            _fail("run receipts must contain one ordinary termination and one force-stop case")
        cases.add(case)
        if run.get("candidateCommit") != actual_commit or run.get("candidateTree") != actual_tree:
            _fail(f"candidate identity mismatch in {path.name}")
        if run.get("buildReceiptSha256") != build_digest:
            _fail(f"missing or mismatched build receipt binding in {path.name}")
        if run.get("targetApkSha256") != target_sha or run.get("observerApkSha256") != observer_sha:
            _fail(f"run APK digest does not match the clean build receipt in {path.name}")
        installed = run.get("installedPackages", {})
        for key, package_name, expected in (
            ("target", "com.chimali.clipboardaudit", target_sha),
            ("observer", "com.chimali.clipboardaudit.test", observer_sha),
        ):
            package = installed.get(key, {})
            if package.get("packageName") != package_name or package.get("localApkSha256") != expected or package.get("deviceApkSha256") != expected:
                _fail(f"installed {key} APK digest does not match the clean candidate build in {path.name}")
        if run.get("teardown", {}).get("packagesUninstalledAndAbsent") is not True:
            _fail(f"temporary test packages were not confirmed absent after teardown in {path.name}")
        for harness_path, digest in harness_inputs.items():
            if run.get("harnessInputs", {}).get(harness_path) != digest:
                _fail(f"run harness digest mismatch for {harness_path} in {path.name}")
        raw_runner = run.get("rawRunnerReceipt", {})
        raw_path_value = raw_runner.get("path")
        raw_hash = raw_runner.get("sha256")
        if not isinstance(raw_path_value, str) or not isinstance(raw_hash, str):
            _fail(f"raw runner receipt binding is missing in {path.name}")
        raw_path = _contained(evidence, raw_path_value)
        if not raw_path.is_file() or _sha256(raw_path) != raw_hash:
            _fail(f"raw runner receipt is missing or mismatched in {path.name}")
        if _json(raw_path) != run.get("runnerReceipt"):
            _fail(f"run envelope does not match its raw runner receipt in {path.name}")
        if run.get("runId") != run.get("runnerReceipt", {}).get("runId"):
            _fail(f"run identifier mismatch in {path.name}")
        console = run.get("consoleLog", {})
        console_path_value, console_hash = console.get("path"), console.get("sha256")
        if not isinstance(console_path_value, str) or not isinstance(console_hash, str):
            _fail(f"runner console log binding is missing in {path.name}")
        console_path = _contained(evidence, console_path_value)
        if not console_path.is_file() or _sha256(console_path) != console_hash:
            _fail(f"runner console log is missing or mismatched in {path.name}")
        device = run.get("device", {})
        if device.get("model") != "Mi A2" or device.get("sdk") != 29 or device.get("physical") is not True:
            _fail(f"run is not bound to the physical Mi A2/API 29 in {path.name}")
        if device.get("serial") != "2ac6876" or not str(device.get("fingerprint", "")).startswith("xiaomi/jasmine/jasmine_sprout:10/"):
            _fail(f"run device fingerprint or serial does not identify the Mi A2 cohort in {path.name}")
        preflight = run.get("emptyClipboardPreflight", {})
        schema_version = preflight.get("schemaVersion", 1)
        if (schema_version not in {1, 2} or
                preflight.get("classification") != "absent" or
                preflight.get("windowFocused") is not True or
                preflight.get("deviceLocked") is not False or
                preflight.get("noClipboardMutation") is not True):
            _fail(f"empty-clipboard preflight is missing or failed in {path.name}")
        if schema_version == 2 and (
                preflight.get("runId") != run.get("runId") or
                preflight.get("observerRunId") != run.get("runId") or
                preflight.get("cleanupOutcome") != "not-requested" or
                preflight.get("capabilityControl") != "not-run" or
                not isinstance(preflight.get("elapsedRealtimeMs"), int)):
            _fail(f"empty-clipboard preflight is missing or failed in {path.name}")
        receipt = run.get("runnerReceipt", {})
        if receipt.get("case") != case or receipt.get("waitPastScheduledDeadline") is not True:
            _fail(f"wrong runner case or no post-deadline wait in {path.name}")
        if receipt.get("scheduledDeadlineObserved") is not True or receipt.get("timingVerification") != "Verified":
            _fail(f"scheduled deadline not independently verified in {path.name}")
        ready = receipt.get("targetReady") or {}
        observation = receipt.get("observation") or {}
        deadline = ready.get("scheduledElapsedMs")
        observed = observation.get("elapsedRealtimeMs")
        published = ready.get("publicationElapsedMs")
        if (ready.get("runId") != run.get("runId") or ready.get("publication") != "MetadataConfirmed" or
                not isinstance(published, int) or not isinstance(deadline, int) or not isinstance(observed, int)):
            _fail(f"publication or elapsed-time evidence missing in {path.name}")
        if deadline - published != 30_000:
            _fail(f"clipboard schedule is not exactly 30 seconds from publication in {path.name}")
        if observed < deadline:
            _fail(f"post-deadline observation occurred before the scheduled deadline in {path.name}")
        if observation.get("classification") not in {"marker-match", "absent", "replaced", "inaccessible"}:
            _fail(f"invalid post-deadline metadata classification in {path.name}")
        if observation.get("classification") == "marker-match" and observation.get("sensitiveFlag") is not True:
            _fail(f"retained marker lacks sensitive metadata confirmation in {path.name}")
        if receipt.get("terminalOutcomeStatus") != "NoTerminalOutcomeObserved" or receipt.get("attemptOutcomeObserved") is not False:
            _fail(f"run must distinguish observer evidence from app cleanup in {path.name}")
        if receipt.get("targetPidDuringObservation") is not None or not isinstance(receipt.get("observerPid"), int):
            _fail(f"termination or observer PID evidence missing in {path.name}")
        if receipt.get("targetPidBeforeCase") == receipt.get("observerPid"):
            _fail(f"target and observer PID are not distinct in {path.name}")
        for pid in (receipt.get("targetPidBeforeCase"), receipt.get("observerPid")):
            if not isinstance(pid, int) or pid in observed_pids:
                _fail(f"run PIDs are missing or reused across interruption cases in {path.name}")
            observed_pids.add(pid)
        if case == "process-termination":
            if not (receipt.get("targetBackgroundConfirmed") is True and receipt.get("targetProcessKillRequested") is True and
                    receipt.get("targetProcessKilled") is True and receipt.get("targetTerminationMethod") == "AmKillBackgroundProcess"):
                _fail("ordinary process-termination evidence is incomplete")
        else:
            if not (receipt.get("targetForceStopped") is True and receipt.get("targetTerminationMethod") == "ForceStop"):
                _fail("force-stop evidence is incomplete")
        if receipt.get("cleanupSucceeded") is not True:
            _fail(f"observer teardown did not complete in {path.name}")
        cleanup = receipt.get("testCleanup") or {}
        cleanup_status = receipt.get("syntheticMarkerCleanupStatus")
        if observation.get("classification") == "marker-match":
            if cleanup.get("cleanupOutcome") != "clear-request-submitted" or cleanup.get("classification") != "absent":
                _fail(f"synthetic marker was not ownership-cleared and verified absent in {path.name}")
            if cleanup_status != "verified-absent-after-clear-request":
                _fail(f"synthetic marker teardown status is not verified in {path.name}")
        elif cleanup_status == "unverified":
            _fail(f"synthetic marker teardown is unverified in {path.name}")

    if cases != {"process-termination", "process-death"}:
        _fail("both required interruption cases are missing")
    return {"candidateCommit": actual_commit, "candidateTree": actual_tree, "runCount": len(run_files),
            "targetApkSha256": target_sha, "observerApkSha256": observer_sha, "buildReceiptSha256": build_digest}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True, type=Path)
    parser.add_argument("--evidence", required=True, type=Path)
    args = parser.parse_args()
    try:
        report = verify_bundle(args.repository, args.evidence)
    except VerificationError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print("PASS: candidate, build inputs/APK hashes, empty preflights, both post-deadline receipts and safe teardown verified")
    print(json.dumps(report, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
