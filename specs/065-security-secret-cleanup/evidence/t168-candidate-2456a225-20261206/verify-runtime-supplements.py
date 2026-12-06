#!/usr/bin/env python3
"""Verify candidate-bound T168 heap and clipboard supplements plus restricted raw bindings."""
from __future__ import annotations
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

PACKET = Path(__file__).resolve().parent
REPO = PACKET.parents[3]
EXPECTED_COMMIT = "2456a2254ef597ccd63e5e34af9626a04c869720"
EXPECTED_TREE = "a546944d4dbb5a92c428271ab05e4ab98bbc108f"
BAD_FIELDS = {"expectedToken", "markerValue", "syntheticMarkerValue", "clipboardText", "clipboardContent", "clipDataText", "rawText", "plaintext"}


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def verify_sums(folder: Path) -> int:
    manifest = folder / "SHA256SUMS.txt"
    entries: dict[str, str] = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, rel = line.split("  ", 1)
        require(rel not in entries, f"duplicate checksum entry: {folder.name}/{rel}")
        require(not Path(rel).is_absolute() and ".." not in Path(rel).parts, f"unsafe manifest path: {rel}")
        entries[rel] = digest
        target = folder / rel
        require(target.is_file(), f"missing supplement file: {target}")
        require(sha(target) == digest, f"checksum mismatch: {target}")
    actual = {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file() and p != manifest}
    require(actual == set(entries), f"supplement manifest does not cover exact file set: {folder}")
    return len(entries)


def git_blob(commit: str, relpath: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(REPO), "show", f"{commit}:{relpath}"])


def verify_repo_source(commit: str, item: dict, label: str) -> None:
    path = Path(item["path"])
    rel = path.relative_to(REPO).as_posix()
    content = git_blob(commit, rel)
    require(hashlib.sha256(content).hexdigest() == item["sha256"], f"candidate source hash mismatch: {label}/{rel}")
    require(len(content) == item["bytes"], f"candidate source size mismatch: {label}/{rel}")


def verify_raw_acl(raw: Path, manifest: dict) -> None:
    require(raw.is_dir(), f"restricted raw evidence path is not accessible: {raw}")
    acl = manifest["capture"]["rawArtifactAcl"]
    allowed = {item["identity"] for item in acl}
    require(len(allowed) == 2 and manifest["capture"].get("rawArtifactDirectoryInheritanceDisabled") is True,
            f"raw heap ACL declaration is incomplete: {raw}")
    if os.name == "nt":
        result = subprocess.run(["icacls", str(raw)], capture_output=True, text=True, check=False)
        require(result.returncode == 0, f"cannot inspect restricted ACL: {raw}")
        text = result.stdout
        for principal in allowed:
            require(principal in text, f"expected restricted ACL principal missing: {principal}")
        for broad in ("Everyone:", "BUILTIN\\Users:", "Authenticated Users:"):
            require(broad.lower() not in text.lower(), f"unexpected broad ACL on {raw}: {broad}")


def verify_cleanup_receipt(manifest: dict) -> None:
    item = manifest["capture"]["auditPackageCleanupReceipt"]
    path = Path(item["path"])
    require(path.is_file() and sha(path) == item["sha256"], f"audit package cleanup receipt hash mismatch: {path}")
    require(path.stat().st_size == item["bytes"], f"audit package cleanup receipt size mismatch: {path}")
    receipt = json.loads(path.read_text(encoding="utf-8"))
    require(receipt["candidateCommit"] == EXPECTED_COMMIT and receipt["candidateTree"] == EXPECTED_TREE,
            "cleanup receipt candidate identity mismatch")
    checks = receipt["checks"]
    require(receipt["checkCount"] == item["checkCount"] == len(checks) == 8, "cleanup receipt check count mismatch")
    require(all(c["packageAbsent"] and c["processStopped"] for c in checks), "an audit package was not confirmed absent/stopped")
    require({c["serial"] for c in checks} == {"2ac6876", "emulator-5554"}, "cleanup receipt device set mismatch")


def verify_heap() -> tuple[int, int]:
    folder = PACKET / "heap-api29-api35-20261206"
    manifest = json.loads((folder / "heap-evidence-manifest.json").read_text(encoding="utf-8"))
    require(manifest["candidate"] == {"commit": EXPECTED_COMMIT, "tree": EXPECTED_TREE}, "heap candidate identity mismatch")
    require(manifest["capture"]["runCount"] == 10 and manifest["capture"]["checkpointCount"] == 40, "heap capture counts mismatch")
    require(manifest["capture"]["instrumentationPasses"] == 10 and manifest["capture"]["instrumentationFailures"] == 0 and manifest["capture"]["cleanupErrors"] == 0, "heap run failure/cleanup count mismatch")
    raw = Path(manifest["capture"]["rawArtifactDirectory"])
    verify_raw_acl(raw, manifest)
    verify_cleanup_receipt(manifest)
    for field in ("androidTestSource", "captureScript"):
        verify_repo_source(EXPECTED_COMMIT, manifest["deviceBuild"][field], field)
    verify_repo_source(EXPECTED_COMMIT, manifest["analysisTool"]["source"], "heap analyzer")
    runs = manifest["runs"]
    require(len(runs) == 10, "heap manifest run count mismatch")
    checkpoint_count = 0
    for run in runs:
        markers_path = raw / f"{run['runId']}_expected-markers.txt"
        require(markers_path.is_file() and sha(markers_path) == run["markerDictionary"]["sha256"], f"marker dictionary mismatch: {run['runId']}")
        marker_bytes = []
        for line in markers_path.read_text(encoding="utf-8").splitlines():
            if line.startswith("B64:"):
                marker_bytes.append(base64.b64decode(line[4:]))
            elif line.startswith("CONTROL:"):
                marker_bytes.append(line[len("CONTROL:"):].encode())
            else:
                marker_bytes.append(line.encode())
        require(len(run["checkpoints"]) >= 3, f"missing heap checkpoints: {run['runId']}")
        for checkpoint in run["checkpoints"]:
            checkpoint_count += 1
            raw_hprof = raw / checkpoint["rawHprofFile"]
            report = folder / checkpoint["analysisFile"]
            raw_report = Path(str(raw_hprof) + ".heap-analysis.txt")
            require(raw_hprof.is_file() and raw_hprof.stat().st_size == checkpoint["rawHprofBytes"] and sha(raw_hprof) == checkpoint["rawHprofSha256"], f"raw HPROF mismatch: {checkpoint['rawHprofFile']}")
            require(report.is_file() and report.stat().st_size == checkpoint["analysisBytes"] and sha(report) == checkpoint["analysisSha256"], f"packet analysis mismatch: {report.name}")
            require(raw_report.is_file() and sha(raw_report) == checkpoint["analysisSha256"], f"raw analysis mismatch: {raw_report.name}")
            data = report.read_bytes()
            require(not any(marker and marker in data for marker in marker_bytes), f"synthetic marker value leaked into report: {report.name}")
            lines = [line for line in data.decode("utf-8").splitlines() if line.startswith("marker=")]
            controls = [line for line in lines if "kind=positive-control" in line]
            targets = [line for line in lines if "kind=positive-control" not in line]
            require(controls and all(re.search(r"rooted=[1-9][0-9]*", line) for line in controls), f"positive control not rooted: {report.name}")
            require(checkpoint["positiveControlRooted"] > 0, f"manifest positive-control count is empty: {report.name}")
            if checkpoint["checkpoint"] in {"disposed", "deleted", "terminal"}:
                require(all(re.search(r"rooted=0\b", line) for line in targets), f"target marker strongly rooted after terminal owner event: {report.name}")
                require(checkpoint["sensitiveMarkerRooted"] == 0, f"manifest terminal root count is nonzero: {report.name}")
    require(checkpoint_count == 40, f"heap checkpoint count mismatch: {checkpoint_count}")
    return verify_sums(folder), checkpoint_count


def verify_clipboard() -> tuple[int, int]:
    folder = PACKET / "clipboard-api29-api35-20261206"
    manifest = json.loads((folder / "clipboard-evidence-manifest.json").read_text(encoding="utf-8"))
    require(manifest["candidate"] == {"commit": EXPECTED_COMMIT, "tree": EXPECTED_TREE}, "clipboard candidate identity mismatch")
    require(manifest["capture"]["runCount"] == 16 and len(manifest["runs"]) == 16, "clipboard observation count mismatch")
    require(manifest["capture"]["auditPackagesUninstalledAndAbsenceVerified"] is True, "clipboard packages not recorded absent")
    raw = Path(manifest["capture"]["rawOutputDirectory"])
    require(raw.is_dir(), f"restricted clipboard output path is not accessible: {raw}")
    verify_cleanup_receipt(manifest)
    owner_clear = manifest["capture"]["ownerAuthorizedPostTestClearReceipt"]
    owner_clear_path = folder / owner_clear["file"]
    require(owner_clear_path.is_file() and owner_clear_path.stat().st_size == owner_clear["bytes"] and
            sha(owner_clear_path) == owner_clear["sha256"], "owner-authorized clear receipt hash/size mismatch")
    owner_clear_data = json.loads(owner_clear_path.read_text(encoding="utf-8"))
    require(owner_clear_data["candidateCommit"] == EXPECTED_COMMIT and owner_clear_data["candidateTree"] == EXPECTED_TREE and
            owner_clear_data["clipboardTextOrTokenRecorded"] is False, "owner-authorized clear receipt identity/privacy mismatch")
    require(owner_clear_data["targetClearReceipt"]["stage"] == "clear-success" and
            owner_clear_data["postClearMetadataObservation"]["sensitiveFlag"] is None and
            owner_clear_data["postClearMetadataObservation"]["cleanupOutcome"] == "not-requested", "owner-authorized clear result mismatch")
    for name, item in manifest["build"]["sourceBindings"].items():
        if name not in {"targetApk", "androidTestApk"}:
            verify_repo_source(EXPECTED_COMMIT, item, name)
    statuses = {}
    run_records = {}
    for run in manifest["runs"]:
        artifact = run["observationArtifact"]
        committed = folder / artifact["file"]
        local = raw / artifact["file"]
        require(committed.is_file() and local.is_file(), f"clipboard observation missing: {artifact['file']}")
        require(committed.stat().st_size == artifact["bytes"] and sha(committed) == artifact["sha256"] == sha(local), f"clipboard observation hash mismatch: {artifact['file']}")
        data = json.loads(committed.read_text(encoding="utf-8"))
        def inspect(value):
            if isinstance(value, dict):
                for key, child in value.items():
                    require(key not in BAD_FIELDS, f"raw clipboard value field present: {key}")
                    inspect(child)
            elif isinstance(value, list):
                for child in value:
                    inspect(child)
        inspect(data)
        require(data["runId"] == run["runId"] and data["case"] == run["case"], f"clipboard run identity mismatch: {artifact['file']}")
        statuses[run["case"]] = statuses.get(run["case"], 0) + 1
        run_records[run["runId"]] = data
    require(statuses == {"scheduled-attempt": 2, "process-termination": 2, "process-death": 2, "app-switch": 2, "clipboard-replaced": 3, "repeat-copy": 1, "manual-clear": 1, "locked-sleep": 3}, f"clipboard case distribution mismatch: {statuses}")
    repeat = run_records["2456_api29_repeat_copy_20261206"]
    require(repeat["status"].startswith("Passed") and repeat["timingVerification"] == "Verified" and
            repeat["supersededOutcome"]["outcome"] == "Superseded" and
            repeat["targetOutcome"]["outcome"] == "ClearRequestSubmitted" and
            repeat["observation"]["classification"] == "absent", "API 29 repeated-copy behavior mismatch")
    manual = run_records["2456_api29_manual_clear_20261206"]
    require(manual["status"].startswith("Passed") and manual["targetOutcome"]["outcome"] == "ManualClearSubmitted" and
            manual["observation"]["classification"] == "absent", "API 29 manual-clear behavior mismatch")
    sleep = run_records["2456_api29_locked_sleep_20261206"]
    require(sleep["status"].startswith("Unverified") and sleep["failureCode"] == "SecureKeyguardRemained" and
            sleep["secureKeyguardObservedAfterWake"] is True and sleep["targetOutcome"]["outcome"] == "SkippedOwnershipUnavailable" and
            sleep["observation"] is None, "API 29 locked-sleep result was not preserved as unverified")
    sleep_retry = run_records["2456_api29_locked_sleep_retry_20261206"]
    require(sleep_retry["status"].startswith("Passed") and sleep_retry["timingVerification"] == "Verified" and
            sleep_retry["secureKeyguardObservedAfterWake"] is True and sleep_retry["manualUnlockObserved"] is True and
            sleep_retry["targetOutcome"]["outcome"] == "SkippedOwnershipUnavailable" and
            sleep_retry["observation"]["classification"] == "marker-match" and
            sleep_retry["testCleanup"]["cleanupOutcome"] == "clear-request-submitted" and
            sleep_retry["testCleanup"]["classification"] == "absent" and
            sleep_retry["syntheticMarkerCleanupStatus"] == "verified-absent-after-clear-request",
            "API 29 locked-sleep retry did not verify safe skip and observer cleanup")
    emulator_sleep = run_records["2456_api35_locked_sleep_20261206"]
    require(emulator_sleep["status"].startswith("Passed") and emulator_sleep["targetOutcome"]["outcome"] == "SkippedOwnershipUnavailable" and
            emulator_sleep["observation"]["classification"] == "marker-match" and
            emulator_sleep["testCleanup"]["cleanupOutcome"] == "clear-request-submitted" and
            emulator_sleep["testCleanup"]["classification"] == "absent", "API 35 locked-sleep evidence mismatch")
    return verify_sums(folder), len(manifest["runs"])


def main() -> int:
    try:
        commit = subprocess.check_output(["git", "-C", str(REPO), "rev-parse", EXPECTED_COMMIT], text=True).strip()
        tree = subprocess.check_output(["git", "-C", str(REPO), "rev-parse", f"{EXPECTED_COMMIT}^{{tree}}"], text=True).strip()
        require(commit == EXPECTED_COMMIT and tree == EXPECTED_TREE, "candidate Git identity mismatch")
        heap_files, heap_dumps = verify_heap()
        clipboard_files, clipboard_runs = verify_clipboard()
        print(f"PASS: exact candidate {commit[:8]}/{tree[:8]}; heap {heap_dumps} dumps/{heap_files} files; clipboard {clipboard_runs} observations/{clipboard_files} files; restricted raw bindings and cleanup receipt verified.")
        return 0
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
