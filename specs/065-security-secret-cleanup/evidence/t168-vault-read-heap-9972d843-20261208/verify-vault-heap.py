#!/usr/bin/env python3
"""Fail-closed verifier for the candidate 9972d843 vault heap supplement."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
COMMIT = "9972d843a02d1f924519e8c8f5875feb67ea22d6"
TREE = "e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b"
MARKER = re.compile(r"^marker=(\d+) kind=([^ ]+) hits=(\d+) rooted=(\d+)$", re.MULTILINE)


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True).strip()


def verify_acl(path: Path, allowed: set[str], require_protected: bool = False) -> None:
    output = subprocess.check_output(["icacls.exe", str(path)], text=True, errors="replace")
    entries = []
    for line in output.splitlines():
        if line.strip().lower().startswith(str(path).lower()):
            continue
        match = re.match(r"^\s*(.+?):\((.+)\)\s*$", line)
        if match:
            entries.append((match.group(1).strip().lower(), match.group(2).upper()))
    require(entries, f"no ACL entries read for {path.name}")
    require(all(principal in allowed for principal, _ in entries), f"unexpected ACL principal on {path.name}")
    require(all("(F)" in f"({rights})" for _, rights in entries), f"Full Control missing on {path.name}")
    if require_protected:
        require(all("(I)" not in f"({rights})" for _, rights in entries), f"inherited ACL entry remains on {path.name}")


def main() -> int:
    manifest_path = HERE / "heap-evidence-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    require(manifest["candidate"] == {"commit": COMMIT, "tree": TREE}, "candidate identity mismatch")
    require(git("rev-parse", f"{COMMIT}^{{tree}}") == TREE, "candidate Git tree mismatch")

    for binding in manifest["sourceBindings"]:
        blob = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{COMMIT}:{binding['path']}"])
        require(hashlib.sha256(blob).hexdigest() == binding["sha256"], f"candidate source hash mismatch: {binding['path']}")

    build = manifest["build"]
    build_log = HERE / build["buildLog"]["path"]
    require(build_log.is_file() and sha(build_log) == build["buildLog"]["sha256"], "build log digest mismatch")
    require("BUILD SUCCESSFUL" in build_log.read_text(encoding="utf-8", errors="replace"), "heapAudit build did not succeed")
    for key in ("targetApk", "androidTestApk"):
        apk = build[key]
        path = Path(build["outputWorktree"]) / apk["path"]
        require(path.is_file() and path.stat().st_size == apk["bytes"] and sha(path) == apk["sha256"], f"{key} identity mismatch")

    raw = Path(manifest["capture"]["rawArtifactDirectory"]).resolve()
    require(raw.is_dir() and not raw.is_relative_to(ROOT.resolve()), "raw artifacts must remain outside the repository")
    raw_inventory = manifest["restrictedFileInventory"]
    actual_files = {path.name for path in raw.iterdir() if path.is_file()}
    expected_files = {item["name"] for item in raw_inventory}
    require(actual_files == expected_files, "restricted raw artifact membership changed")
    raw_bytes = 0
    for item in raw_inventory:
        path = raw / item["name"]
        require(path.stat().st_size == item["bytes"] and sha(path) == item["sha256"], f"restricted artifact digest mismatch: {path.name}")
        raw_bytes += path.stat().st_size

    acl_text = (HERE / manifest["capture"]["restrictedAclReceipt"]).read_text(encoding="utf-8-sig")
    require("Directory inheritance disabled: True" in acl_text, "restricted raw directory inheritance is not disabled")
    require("All raw files have effective ACL entries only for the operator and SYSTEM: True" in acl_text, "raw ACL receipt incomplete")
    require("All HPROF file ACLs explicitly disable inheritance: True" in acl_text, "HPROF ACL receipt incomplete")
    operator = next(line.split(": ", 1)[1] for line in acl_text.splitlines() if line.startswith("Current operator: ")).lower()
    allowed = {operator, "nt authority\\system"}
    verify_acl(raw, allowed, require_protected=True)
    for item in raw_inventory:
        verify_acl(raw / item["name"], allowed, require_protected=item["name"].lower().endswith(".hprof"))
    hprofs = [path for path in raw_inventory if path["name"].lower().endswith(".hprof")]
    require(len(hprofs) == 8, "expected exactly eight raw HPROFs")
    require(not list(HERE.rglob("*.hprof")), "raw HPROFs must not be included in the evidence packet")

    require(manifest["capture"]["rawArtifactFileCount"] == len(raw_inventory), "raw file count mismatch")
    require(manifest["capture"]["rawHprofCount"] == 8 and manifest["capture"]["rawHprofBytes"] == sum(item["bytes"] for item in hprofs), "raw HPROF aggregate mismatch")
    require(raw_bytes == sum(item["bytes"] for item in raw_inventory), "raw artifact aggregate mismatch")

    expected_devices = {29: "Mi A2", 35: "Android 15 ATD"}
    seen_devices: set[int] = set()
    for run in manifest["capture"]["runs"]:
        device = run["device"]
        api = device["apiLevel"]
        require(api in expected_devices and device["alias"] == expected_devices[api], "unexpected device binding")
        require(api not in seen_devices, "duplicate device run")
        seen_devices.add(api)
        require(run["testMethod"] == "com.chimali.LeakCanaryMnemonicOwnerTest#vaultViewModelDeleteClearsSyntheticListedItemOwners", "test method mismatch")
        require(run["instrumentation"] == {"tests": 1, "failures": 0, "errors": 0, "skipped": 0, "exitCode": 0, "cleanupErrors": 0, "transcript": run["instrumentation"]["transcript"]}, "instrumentation result mismatch")
        summary_path = raw / run["captureSummary"]["restrictedFile"]
        summary = json.loads(summary_path.read_text(encoding="utf-8-sig"))
        require(summary["runId"] == run["runId"] and summary["testMethod"] == run["testMethod"], "capture summary identity mismatch")
        require(summary["instrumentationExitCode"] == 0 and "OK (1 test)" in summary["instrumentation"] and summary["cleanupErrors"] == [], "instrumentation did not pass cleanly")
        require(len(run["checkpoints"]) == 4, "expected four checkpoints per run")
        require({stage["checkpoint"] for stage in run["checkpoints"]} == {"baseline", "active", "deleted", "terminal"}, "checkpoint set mismatch")
        for stage in run["checkpoints"]:
            analysis = raw / stage["restrictedAnalysis"]["restrictedFile"]
            text = analysis.read_text(encoding="utf-8", errors="replace")
            require("B64:" not in text and "CONTROL:" not in text, "unexpected marker dictionary content in analysis")
            rows = [(kind, int(hits), int(rooted)) for _, kind, hits, rooted in MARKER.findall(text)]
            target = [row for row in rows if row[0] != "positive-control"]
            controls = [row for row in rows if row[0] == "positive-control"]
            require(len(target) == 3 and len(controls) == 1, f"marker categories mismatch: {analysis.name}")
            actual = {
                "targetMarkerKinds": len(target),
                "targetMatches": sum(row[1] for row in target),
                "targetStronglyRootedTypes": sum(row[2] > 0 for row in target),
                "targetStronglyRootedMatches": sum(row[2] for row in target),
                "positiveControlMatches": sum(row[1] for row in controls),
                "positiveControlStronglyRootedMatches": sum(row[2] for row in controls),
            }
            for key, value in actual.items():
                require(stage[key] == value, f"sanitized {key} mismatch: {analysis.name}")
            require(actual["positiveControlStronglyRootedMatches"] > 0, f"positive control not rooted: {analysis.name}")
            if stage["checkpoint"] == "active":
                require(actual["targetStronglyRootedMatches"] > 0, "active target markers are not rooted")
            if stage["checkpoint"] in ("deleted", "terminal"):
                require(actual["targetStronglyRootedMatches"] == 0, "target markers remain strongly rooted after deletion")
                require(actual["targetMatches"] > 0, "unrooted post-deletion matches were omitted")
    require(seen_devices == {29, 35}, "API 29/API 35 cohort incomplete")

    cleanup = json.loads((HERE / manifest["auditPackageCleanup"]["receipt"]).read_text(encoding="utf-8-sig"))
    require(len(cleanup) == 2 and {item["apiLevel"] for item in cleanup} == {29, 35}, "cleanup device set mismatch")
    require(all(item["targetPackageAbsent"] and item["observerPackageAbsent"] for item in cleanup), "synthetic audit package cleanup not verified")

    sums = HERE / "SHA256SUMS.txt"
    expected = {}
    for line in sums.read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        expected[name] = digest.lower()
    actual_files = {path.relative_to(HERE).as_posix() for path in HERE.rglob("*") if path.is_file() and path != sums}
    require(set(expected) == actual_files, "evidence checksum membership mismatch")
    for name, digest in expected.items():
        require(sha(HERE / name) == digest, f"evidence checksum mismatch: {name}")

    print("PASS: candidate/tree/source/APK bindings; two passing device runs; eight restricted HPROFs; marker counts; ACL and cleanup receipts; evidence checksums")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
