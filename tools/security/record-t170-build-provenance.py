#!/usr/bin/env python3
"""Record clean c90 product inputs and exact clipboardAudit APK digests."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

COMMIT = "c90dcff66996510ae0f74a2b2fbf94654fe0fc55"
TREE = "fac6ddcd75d9f2b6b84023a50e7e010af0a956e2"
HARNESS = (
    "tools/security/run-clipboard-observation.ps1",
    "tools/security/clipboard-observation-classification.ps1",
    "tools/security/test-clipboard-controller-synthetic.ps1",
    "tools/security/record-t170-build-provenance.py",
    "tools/security/finalize_t170_process_run.py",
    "tools/security/verify_t170_process_evidence.py",
    "tools/security/test_verify_t170_process_evidence.py",
)


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def candidate_inputs(root: Path) -> dict[str, dict[str, str]]:
    raw = subprocess.check_output(["git", "ls-tree", "-r", "-z", "HEAD"], cwd=root)
    tree_entries: dict[str, str] = {}
    for item in raw.split(b"\0"):
        if not item:
            continue
        metadata, path_bytes = item.split(b"\t", 1)
        _, kind, blob = metadata.decode("ascii").split(" ", 2)
        path = path_bytes.decode("utf-8")
        if kind != "blob":
            continue
        if path.startswith(("app/", "core/", "feature/", "gradle/", "buildSrc/", "build-logic/")) or path in {
            "build.gradle.kts", "settings.gradle.kts", "gradle.properties"
        }:
            tree_entries[path] = blob
    result = {}
    for path, expected_blob in sorted(tree_entries.items()):
        absolute = root / Path(path)
        current_blob = git(root, "hash-object", path)
        if current_blob != expected_blob:
            raise RuntimeError(f"candidate build input differs from c90 Git blob: {path}")
        result[path] = {"sha256": sha256(absolute), "gitBlob": expected_blob}
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True, type=Path)
    parser.add_argument("--evidence", required=True, type=Path)
    args = parser.parse_args()
    root = args.repository.resolve()
    evidence = args.evidence.resolve()
    if git(root, "rev-parse", "HEAD") != COMMIT or git(root, "rev-parse", "HEAD^{tree}") != TREE:
        raise SystemExit("FAIL: candidate is not the exact c90 commit/tree")
    execution = json.loads((evidence / "build-execution.json").read_text(encoding="utf-8-sig"))
    if execution["exitCode"] != 0 or "clean" not in execution["command"]:
        raise SystemExit("FAIL: no successful clean build execution receipt")
    candidates = candidate_inputs(root)
    target = root / "app/build/outputs/apk/clipboardAudit/app-clipboardAudit.apk"
    observer = root / "app/build/outputs/apk/androidTest/clipboardAudit/app-clipboardAudit-androidTest.apk"
    for path in (target, observer):
        if not path.is_file():
            raise SystemExit(f"FAIL: expected APK missing: {path}")
    harness_inputs = {name: sha256(root / Path(name)) for name in HARNESS}
    receipt = {
        "schemaVersion": 1,
        "candidateCommit": COMMIT,
        "candidateTree": TREE,
        "candidateProductInputsExact": True,
        "inputCount": len(candidates),
        "inputs": candidates,
        "harnessInputs": harness_inputs,
        "gradleVersion": "9.6.0",
        "jdkVersion": "25.0.4.1 (Android Studio JBR)",
        "androidSdk": {
            "sdkRoot": str(Path.home() / "AppData/Local/Android/Sdk"),
            "compileSdk": 37,
            "buildTools": "37.0.0",
        },
        "buildCommand": execution["command"],
        "buildStartedUtc": execution["startedUtc"],
        "buildFinishedUtc": execution["finishedUtc"],
        "buildExitCode": execution["exitCode"],
        "buildLog": {"path": "build-gradle.log", "sha256": sha256(evidence / "build-gradle.log")},
        "artifacts": {
            "targetApk": {"path": target.relative_to(root).as_posix(), "sha256": sha256(target), "bytes": target.stat().st_size},
            "observerApk": {"path": observer.relative_to(root).as_posix(), "sha256": sha256(observer), "bytes": observer.stat().st_size},
        },
        "recordedAtUtc": datetime.now(timezone.utc).isoformat(),
        "interpretation": "APK outputs are built from the exact committed c90 product/build input tree. T176's verifier and runner additions are external harness overlays and are separately hashed; they do not alter the candidate APK source inputs.",
    }
    destination = evidence / "build-provenance.json"
    destination.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"PASS: wrote {destination.name}; {len(candidates)} exact candidate inputs; target={receipt['artifacts']['targetApk']['sha256']}; observer={receipt['artifacts']['observerApk']['sha256']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
