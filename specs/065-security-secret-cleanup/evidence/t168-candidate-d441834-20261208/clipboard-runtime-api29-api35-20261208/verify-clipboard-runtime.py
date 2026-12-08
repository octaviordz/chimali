#!/usr/bin/env python3
"""Verify the exact-candidate T168 clipboard runtime supplement."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path


EVIDENCE = Path(__file__).resolve().parent
ROOT = Path(
    subprocess.check_output(
        ["git", "-C", str(EVIDENCE), "rev-parse", "--show-toplevel"], text=True
    ).strip()
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def reject_sensitive_keys(value: object) -> None:
    if isinstance(value, dict):
        forbidden = {"clipboardtext", "expectedtoken", "password", "secretvalue"}
        if any(str(key).lower() in forbidden for key in value):
            raise ValueError("receipt contains a prohibited clipboard/secret value field")
        for child in value.values():
            reject_sensitive_keys(child)
    elif isinstance(value, list):
        for child in value:
            reject_sensitive_keys(child)


def main() -> int:
    manifest_path = EVIDENCE / "evidence-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    candidate = manifest["candidate"]
    if git("show", "-s", "--format=%T", candidate["commit"]) != candidate["tree"]:
        raise ValueError("candidate commit/tree binding mismatch")
    if git("rev-parse", f"{candidate['commit']}^{{commit}}") != candidate["commit"]:
        raise ValueError("candidate commit is unavailable")

    for binding in manifest["sourceBindings"]:
        content = subprocess.check_output(
            ["git", "show", f"{candidate['commit']}:{binding['path']}"], cwd=ROOT
        )
        if hashlib.sha256(content).hexdigest() != binding["sha256"]:
            raise ValueError(f"candidate source hash mismatch: {binding['path']}")

    build = manifest["build"]
    for digest_field in ("targetApkSha256", "observerTestApkSha256", "mergedObserverManifestSha256"):
        if not re.fullmatch(r"[0-9a-f]{64}", build[digest_field]):
            raise ValueError(f"invalid recorded build digest: {digest_field}")
    merged_manifest = EVIDENCE / build["mergedObserverManifest"]
    if sha256(merged_manifest) != build["mergedObserverManifestSha256"]:
        raise ValueError("merged observer manifest digest mismatch")
    if "LeakCanaryFileProvider" in merged_manifest.read_text(encoding="utf-8"):
        raise ValueError("unexpected LeakCanary provider in observer manifest")

    expected_statuses = {
        (29, "scheduled-attempt"): "Passed (scheduled cleanup request observed; clipboard independently observed as absent)",
        (35, "scheduled-attempt"): "Passed (scheduled cleanup request observed; clipboard independently observed as absent)",
        (29, "process-termination"): "Observed (ordinary process terminated; clipboard independently observed as marker-match after scheduled deadline)",
        (35, "process-termination"): "Observed (ordinary process terminated; clipboard independently observed as marker-match after scheduled deadline)",
    }
    seen: set[tuple[int, str]] = set()
    for run in manifest["runs"]:
        receipt_path = EVIDENCE / run["receipt"]
        if sha256(receipt_path) != run["receiptSha256"]:
            raise ValueError(f"receipt digest mismatch: {run['receipt']}")
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        reject_sensitive_keys(receipt)
        key = (run["deviceApi"], run["case"])
        if key in seen or key not in expected_statuses:
            raise ValueError(f"duplicate or unexpected run identity: {key}")
        seen.add(key)
        if receipt.get("runId") != run["runId"] or receipt.get("case") != run["case"]:
            raise ValueError(f"receipt identity mismatch: {run['receipt']}")
        if receipt.get("status") != expected_statuses[key] or receipt.get("status") != run["status"]:
            raise ValueError(f"unexpected run status: {run['receipt']}")
        if receipt.get("syntheticMarkerCleanupStatus") != run["cleanupStatus"]:
            raise ValueError(f"marker cleanup status mismatch: {run['receipt']}")
        observation = receipt.get("observation") or {}
        if observation.get("classification") != run["classification"]:
            raise ValueError(f"clipboard classification mismatch: {run['receipt']}")
        if run["case"] == "scheduled-attempt":
            if (receipt.get("targetOutcome") or {}).get("outcome") != "ClearRequestSubmitted":
                raise ValueError("scheduled run did not record a submitted clear request")
            if observation.get("classification") != "absent":
                raise ValueError("scheduled run did not observe clipboard absence")
            if run["cleanupStatus"] != "marker-not-present-at-observation":
                raise ValueError("scheduled run cleanup disposition is inaccurate")
        else:
            if receipt.get("targetTerminationMethod") != "AmKillBackgroundProcess":
                raise ValueError("termination run did not use ordinary am kill")
            if receipt.get("targetBackgroundConfirmed") is not True:
                raise ValueError("target was not confirmed backgrounded before am kill")
            if receipt.get("targetProcessKilled") is not True:
                raise ValueError("target process termination was not confirmed")
            if receipt.get("scheduledDeadlineObserved") is not True or receipt.get("timingVerification") != "Verified":
                raise ValueError("observation did not occur after the scheduled deadline")
            if receipt.get("terminalOutcomeStatus") != "NoTerminalOutcomeObserved":
                raise ValueError("termination run unexpectedly claims an app terminal outcome")
            if observation.get("sensitiveFlag") is not True:
                raise ValueError("remaining synthetic marker was not marked sensitive")
            cleanup = receipt.get("testCleanup") or {}
            if cleanup.get("cleanupOutcome") != "clear-request-submitted" or cleanup.get("classification") != "absent":
                raise ValueError("ownership-checked observer cleanup was not verified absent")
            if run["cleanupStatus"] != "verified-absent-after-clear-request":
                raise ValueError("post-termination cleanup disposition is inaccurate")

    if seen != set(expected_statuses):
        raise ValueError(f"missing runtime runs: {set(expected_statuses) - seen}")
    cleanup = manifest["cleanup"]
    if not all(
        cleanup[field] is True
        for field in (
            "bothPackagesUninstalledOnApi29",
            "bothPackagesUninstalledOnApi35",
            "packageAbsenceVerifiedOnBothDevices",
        )
    ):
        raise ValueError("audit package cleanup is incomplete")
    if manifest["syntheticOnly"] is not True or manifest["clipboardTextIncluded"] is not False:
        raise ValueError("supplement scope must be synthetic-only and contain no clipboard text")

    sums_path = EVIDENCE / "SHA256SUMS.txt"
    entries: dict[str, str] = {}
    for line in sums_path.read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        entries[name] = digest.lower()
    expected_files = {path.name for path in EVIDENCE.iterdir() if path.is_file() and path.name != sums_path.name}
    if set(entries) != expected_files:
        raise ValueError("checksum manifest file set mismatch")
    for name, digest in entries.items():
        if sha256(EVIDENCE / name) != digest:
            raise ValueError(f"checksum mismatch: {name}")

    print("PASS: candidate/tree and source bindings, four API 29/API 35 receipts, synthetic cleanup, package removal, merged manifest, and checksums")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
