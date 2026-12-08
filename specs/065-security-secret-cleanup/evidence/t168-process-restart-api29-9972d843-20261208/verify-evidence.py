#!/usr/bin/env python3
"""Verify the candidate-bound T168 process-restart API 29 supplement."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
COMMIT = "9972d843a02d1f924519e8c8f5875feb67ea22d6"
TREE = "e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b"


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=HERE, text=True).strip()


def main() -> None:
    manifest = json.loads((HERE / "evidence-manifest.json").read_text(encoding="utf-8"))
    candidate = manifest["candidate"]
    if candidate["commit"] != COMMIT or candidate["tree"] != TREE:
        fail("candidate identity mismatch")
    if git("rev-parse", f"{COMMIT}^{{tree}}") != TREE:
        fail("candidate tree does not resolve")
    checkout = manifest["executionCheckout"]["commit"]
    if git("rev-parse", f"{checkout}^{{commit}}") != checkout:
        fail("execution checkout commit does not resolve")
    subprocess.check_call(["git", "merge-base", "--is-ancestor", checkout, "HEAD"], cwd=HERE)
    changed = git("diff", "--name-only", COMMIT, checkout).splitlines()
    if len(changed) != manifest["executionCheckout"]["changedPathCountFromCandidate"]:
        fail("execution checkout path count mismatch")
    if any(not path.startswith("specs/") for path in changed):
        fail("non-spec source changed after candidate")

    for binding in manifest["sourceBindings"]:
        blob_id = git("rev-parse", f"{COMMIT}:{binding['path']}")
        if blob_id != binding["gitBlob"]:
            fail(f"candidate Git blob mismatch: {binding['path']}")
        content = subprocess.check_output(["git", "show", f"{COMMIT}:{binding['path']}"], cwd=HERE)
        if sha256(content) != binding["sha256"]:
            fail(f"candidate source SHA-256 mismatch: {binding['path']}")

    transcript_info = manifest["transcript"]
    transcript_path = HERE / transcript_info["path"]
    raw_transcript = transcript_path.read_bytes()
    if sha256(raw_transcript) != transcript_info["sha256"]:
        fail("instrumentation transcript digest mismatch")
    transcript = raw_transcript.decode("utf-8-sig", errors="replace")
    if transcript.count("OK (1 test)") != 2:
        fail("expected two passing single-test phases")
    if "Production app-process recovery passed with a synthetic P-256 credential." not in transcript:
        fail("runner success marker missing")
    if "BUILD SUCCESSFUL" not in transcript:
        fail("APK assembly did not report success")

    phases = transcript_info["phases"]
    expected_methods = [
        "registerSyntheticCredentialInProductionAppProcess",
        "recoverAndSignInFreshProductionAppProcess",
    ]
    if [phase["method"] for phase in phases] != expected_methods:
        fail("phase method list mismatch")
    if any(phase["tests"] != 1 or phase["passed"] != 1 or phase["failures"] or phase["errors"] for phase in phases):
        fail("phase result is not one passing test")

    cleanup = json.loads((HERE / manifest["cleanup"]["path"]).read_text(encoding="utf-8-sig"))
    if cleanup["api"] != "29" or cleanup["model"] != "Mi A2":
        fail("device identity mismatch")
    if cleanup["shrunkTargetPresent"] or cleanup["shrunkTestPresent"] or not cleanup["productionPackageStillInstalled"]:
        fail("post-run package cleanup/status mismatch")
    if not manifest["cleanup"]["targetPackageAbsentAfterRun"] or not manifest["cleanup"]["testPackageAbsentAfterRun"]:
        fail("package cleanup flags are not verified")

    for apk in manifest["builtApksNotCopied"]:
        path = Path(git("rev-parse", "--show-toplevel")) / apk["path"]
        if path.is_file() and (path.stat().st_size != apk["sizeBytes"] or sha256(path.read_bytes()) != apk["sha256"]):
            fail(f"built APK digest mismatch: {apk['path']}")

    if not manifest["limits"]["shrunkDebugIsDebuggable"] or not manifest["limits"]["r8OptimizationAndObfuscationDisabled"]:
        fail("debug/R8 limitation missing")
    if manifest["limits"]["productionR8OrSigningProven"] or manifest["limits"]["integrationOrReleaseAcceptance"]:
        fail("unsupported production/release claim")

    sums_path = HERE / "SHA256SUMS.txt"
    listed: set[str] = set()
    for line in sums_path.read_text(encoding="utf-8-sig").splitlines():
        parts = line.split(None, 1)
        if len(parts) != 2 or len(parts[0]) != 64:
            fail("malformed checksum entry")
        expected, name = parts[0].lower(), parts[1].strip().lstrip("*")
        if Path(name).name != name or name in listed or name == sums_path.name:
            fail("unsafe or duplicate checksum path")
        listed.add(name)
        path = HERE / name
        if not path.is_file() or sha256(path.read_bytes()) != expected:
            fail(f"bundle checksum mismatch: {name}")
    expected_files = {
        "README.md",
        "evidence-manifest.json",
        "instrumentation-output.txt",
        "post-run-package-check.json",
        "reviewer-reassessment-request.md",
        "verify-evidence.py",
    }
    if listed != expected_files:
        fail("checksum manifest does not cover the exact bundle files")

    print("PASS: candidate/tree/source blobs; two API 29 process-restart phases; synthetic data; package cleanup; APK, transcript and bundle checksums")


if __name__ == "__main__":
    try:
        main()
    except (KeyError, OSError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
