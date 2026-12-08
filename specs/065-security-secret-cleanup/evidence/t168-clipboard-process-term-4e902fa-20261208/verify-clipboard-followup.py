#!/usr/bin/env python3
"""Verify the candidate-bound T168 clipboard process-termination supplement."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
EVIDENCE = Path(__file__).resolve().parent


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def main() -> int:
    manifest = json.loads((EVIDENCE / "evidence-manifest.json").read_text(encoding="utf-8"))
    candidate = manifest["candidate"]
    commit = candidate["commit"]
    if git("show", "-s", "--format=%T", commit) != candidate["tree"]:
        raise ValueError("candidate commit/tree binding does not match")

    for binding in manifest["sourceBindings"]:
        content = subprocess.check_output(["git", "show", f"{commit}:{binding['path']}"], cwd=ROOT)
        if hashlib.sha256(content).hexdigest() != binding["sha256"]:
            raise ValueError(f"candidate source hash mismatch: {binding['path']}")

    receipt_path = EVIDENCE / manifest["run"]["receipt"]
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    run = manifest["run"]
    expected = {
        "runId": run["runId"],
        "case": run["case"],
        "timingVerification": run["timingVerification"],
        "terminalOutcomeStatus": run["terminalOutcomeStatus"],
        "syntheticMarkerCleanupStatus": run["syntheticMarkerCleanupStatus"],
        "targetProcessKilled": run["targetProcessKilled"],
        "targetBackgroundConfirmed": run["targetBackgroundConfirmed"],
        "scheduledDeadlineObserved": run["scheduledDeadlineObserved"],
    }
    for key, value in expected.items():
        if receipt.get(key) != value:
            raise ValueError(f"receipt mismatch for {key}: {receipt.get(key)!r}")
    if receipt.get("status") != "Observed (ordinary process terminated; clipboard independently observed as marker-match after scheduled deadline)":
        raise ValueError("receipt does not record the expected observed process-termination outcome")
    observation = receipt.get("observation", {})
    if observation.get("classification") != run["classification"] or observation.get("sensitiveFlag") is not True:
        raise ValueError("clipboard observation does not match the recorded sensitive synthetic marker")
    cleanup = receipt.get("testCleanup", {})
    if cleanup.get("classification") != "absent" or cleanup.get("cleanupOutcome") != "clear-request-submitted":
        raise ValueError("ownership-checked marker cleanup was not verified absent")
    if sha256(receipt_path) != run["receiptSha256"]:
        raise ValueError("receipt SHA-256 mismatch")
    if manifest["build"]["mergedObserverManifestSha256"] != sha256(EVIDENCE / manifest["build"]["mergedObserverManifest"]):
        raise ValueError("merged observer manifest SHA-256 mismatch")
    merged_manifest = (EVIDENCE / manifest["build"]["mergedObserverManifest"]).read_text(encoding="utf-8")
    if "LeakCanaryFileProvider" in merged_manifest:
        raise ValueError("audit observer manifest unexpectedly includes LeakCanary provider")
    if manifest["cleanup"]["bothPackagesUninstalled"] is not True or manifest["cleanup"]["packageAbsenceVerified"] is not True:
        raise ValueError("audit package cleanup is not recorded complete")

    checksum_path = EVIDENCE / "SHA256SUMS.txt"
    entries: dict[str, str] = {}
    for line in checksum_path.read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        entries[name] = digest.lower()
    actual_files = {p.name for p in EVIDENCE.iterdir() if p.is_file() and p.name != checksum_path.name}
    if set(entries) != actual_files:
        raise ValueError("supplement checksum manifest file set mismatch")
    for name, digest in entries.items():
        if sha256(EVIDENCE / name) != digest:
            raise ValueError(f"supplement checksum mismatch: {name}")

    print("PASS: exact candidate/tree, source hashes, process-termination receipt, sensitive marker, verified cleanup, merged manifest, package cleanup, and supplement checksums")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:  # keep verifier failure concise for review use
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
