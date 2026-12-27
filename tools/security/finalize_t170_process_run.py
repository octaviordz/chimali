#!/usr/bin/env python3
"""Bind a raw clipboard controller receipt to T176 build/device provenance."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True, type=Path)
    parser.add_argument("--evidence", required=True, type=Path)
    parser.add_argument("--raw-receipt", required=True, type=Path)
    parser.add_argument("--console-log", required=True, type=Path)
    parser.add_argument("--case", choices=("process-termination", "process-death"), required=True)
    parser.add_argument("--device-serial", required=True)
    parser.add_argument("--device-fingerprint", required=True)
    parser.add_argument("--target-device-apk-sha256", required=True)
    parser.add_argument("--observer-device-apk-sha256", required=True)
    parser.add_argument("--packages-uninstalled-and-absent", action="store_true")
    args = parser.parse_args()

    root, evidence = args.repository.resolve(), args.evidence.resolve()
    build_path = evidence / "build-provenance.json"
    build = json.loads(build_path.read_text(encoding="utf-8"))
    raw_path, log_path = args.raw_receipt.resolve(), args.console_log.resolve()
    raw = json.loads(raw_path.read_text(encoding="utf-8"))
    if raw.get("case") != args.case:
        raise SystemExit("FAIL: raw receipt case does not match requested case")
    if not raw.get("cleanupSucceeded") or not raw.get("emptyClipboardPreflight", {}).get("noClipboardMutation"):
        raise SystemExit("FAIL: raw receipt lacks successful teardown or metadata-only preflight")
    target = build["artifacts"]["targetApk"]["sha256"]
    observer = build["artifacts"]["observerApk"]["sha256"]
    if args.target_device_apk_sha256 != target or args.observer_device_apk_sha256 != observer:
        raise SystemExit("FAIL: installed device APK digest differs from candidate build")
    if not args.packages_uninstalled_and_absent:
        raise SystemExit("FAIL: temporary package uninstallation was not confirmed")

    relative_raw = raw_path.relative_to(evidence).as_posix()
    relative_log = log_path.relative_to(evidence).as_posix()
    run_id = raw["runId"]
    device = {
        "serial": args.device_serial,
        "model": "Mi A2",
        "sdk": 29,
        "physical": True,
        "fingerprint": args.device_fingerprint,
    }
    envelope = {
        "schemaVersion": 1,
        "runId": run_id,
        "case": args.case,
        "candidateCommit": build["candidateCommit"],
        "candidateTree": build["candidateTree"],
        "buildReceiptSha256": sha256(build_path),
        "targetApkSha256": target,
        "observerApkSha256": observer,
        "device": device,
        "emptyClipboardPreflight": raw["emptyClipboardPreflight"],
        "harnessInputs": build["harnessInputs"],
        "installedPackages": {
            "target": {"packageName": "com.chimali.clipboardaudit", "localApkSha256": target, "deviceApkSha256": args.target_device_apk_sha256},
            "observer": {"packageName": "com.chimali.clipboardaudit.test", "localApkSha256": observer, "deviceApkSha256": args.observer_device_apk_sha256},
        },
        "rawRunnerReceipt": {"path": relative_raw, "sha256": sha256(raw_path)},
        "consoleLog": {"path": relative_log, "sha256": sha256(log_path)},
        "teardown": {"packagesUninstalledAndAbsent": True},
        "runnerReceipt": raw,
    }
    path = evidence / f"run-{('ordinary-kill' if args.case == 'process-termination' else 'force-stop')}.json"
    path.write_text(json.dumps(envelope, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"PASS: bound {args.case} receipt {run_id} to build and installed APKs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
