#!/usr/bin/env python3
"""Fail-closed verifier for d441's sanitized and restricted heap evidence."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.check_output(["git", "-C", str(HERE), "rev-parse", "--show-toplevel"], text=True).strip())
MANIFEST = HERE / "heap-evidence-manifest.json"
MARKER = re.compile(r"^marker=(\d+) kind=([^ ]+) hits=(\d+) rooted=(\d+)$", re.MULTILINE)
EXPECTED = {
    "mnemonic": ("activityDisposalClearsSyntheticMnemonicOwnerWithoutRetainingLifecycleObjects", 5),
    "passkey": ("credentialManagementDisposalClearsSyntheticPasskeyIdentityOwners", 3),
    "vaultviewdelete": ("vaultViewModelDeleteClearsSyntheticListedItemOwners", 4),
    "vaultdetail": ("vaultDetailDisposalClearsSyntheticNoteAndStoredItemOwners", 4),
    "vaultpayload": ("vaultPasswordAndCardDisposalClearsSyntheticPayloadOwners", 4),
}


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def file_entry(entry: dict, root: Path = HERE) -> Path:
    path = root / entry["path"]
    require(path.is_file(), f"artifact missing: {entry['path']}")
    require(path.stat().st_size == entry["bytes"] and sha(path) == entry["sha256"], f"artifact digest mismatch: {entry['path']}")
    return path


def main() -> int:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    candidate = manifest["candidate"]
    require(git("rev-parse", f"{candidate['commit']}^{{tree}}") == candidate["tree"], "candidate commit/tree mismatch")

    for binding in manifest["sourceBindings"]:
        blob = subprocess.check_output(["git", "show", f"{candidate['commit']}:{binding['path']}"], cwd=ROOT)
        require(hashlib.sha256(blob).hexdigest() == binding["sha256"], f"candidate source mismatch: {binding['path']}")

    build = manifest["build"]
    output_root = Path(build["outputWorktree"])
    for apk_key in ("targetApk", "androidTestApk"):
        apk = build[apk_key]
        path = output_root / apk["path"]
        require(path.is_file() and path.stat().st_size == apk["bytes"] and sha(path) == apk["sha256"], f"{apk_key} identity mismatch")
    file_entry(build["buildLog"])
    raw = Path(manifest["capture"]["rawArtifactDirectory"])
    compiled_classes = manifest["analysisTool"]["compiledClasses"]
    require(len(compiled_classes) == 4, "compiled analyzer class set incomplete")
    for class_entry in compiled_classes:
        class_path = raw / class_entry["restrictedPath"]
        require(class_path.is_file() and class_path.stat().st_size == class_entry["bytes"] and sha(class_path) == class_entry["sha256"], f"compiled analyzer class mismatch: {class_entry['restrictedPath']}")
    for dep in manifest["analysisTool"]["dependencies"]:
        require(re.fullmatch(r"[0-9a-f]{64}", dep["sha256"]) is not None and dep["bytes"] > 0, "invalid analyzer dependency binding")

    require(raw.is_dir(), "restricted raw artifact directory missing")
    acl = subprocess.check_output(["icacls.exe", str(raw)], text=True, errors="replace").lower()
    require(manifest["capture"]["aclInheritanceDisabled"] is True, "raw ACL inheritance not disabled")
    require("nt authority\\system:(oi)(ci)(f)" in acl, "SYSTEM Full Control ACL missing")
    user = manifest["capture"]["aclPrincipals"][1]["identity"].lower()
    require(user + ":(oi)(ci)(f)" in acl, "operator Full Control ACL missing")
    require(not any(token in acl for token in ("everyone:", "builtin\\users:", "authenticated users:")), "broad raw-artifact ACL principal present")
    acl_receipt = file_entry(manifest["capture"]["aclReceipt"])
    acl_text = acl_receipt.read_text(encoding="utf-8-sig")
    require("All raw files have effective ACL entries only for the operator and SYSTEM: True" in acl_text, "raw file ACL audit is incomplete")
    require("All HPROF file ACLs explicitly disable inheritance: True" in acl_text, "raw HPROF ACL audit is incomplete")
    require(sum(1 for path in raw.rglob("*") if path.is_file()) == manifest["capture"]["rawArtifactFileCount"], "raw artifact file count changed")
    expected_principals = {"nt authority\\system", user}
    acl_entry = re.compile(r"(?<!\S)([^:\r\n]+):\(([^)]*)\)")
    raw_files = [path for path in raw.rglob("*") if path.is_file()]
    for path in raw_files:
        output = subprocess.check_output(["icacls.exe", str(path)], text=True, errors="replace")
        entries = [(principal.strip().lower(), rights.upper()) for principal, rights in acl_entry.findall(output)]
        require({principal for principal, _ in entries} == expected_principals, f"raw file ACL principal mismatch: {path.name}")
        if path.suffix.lower() == ".hprof":
            require(all("F" in rights and "I" not in rights for _, rights in entries), f"raw HPROF ACL is inherited or lacks Full Control: {path.name}")

    runs = manifest["runs"]
    require(len(runs) == 10, "expected ten retained passing device runs")
    seen = set()
    hprof_paths = set()
    for run in runs:
        device = run["device"]
        key = (device["apiLevel"], run["cohort"])
        require(key not in seen, f"duplicate cohort/device result: {key}")
        seen.add(key)
        require(key[0] in (29, 35) and key[1] in EXPECTED, f"unexpected cohort/device: {key}")
        method, expected_checkpoints = EXPECTED[key[1]]
        require(run["testMethod"].endswith("#" + method), f"test method mismatch: {run['runId']}")
        require(run["result"] == {"tests": 1, "failures": 0, "errors": 0, "skipped": 0, "instrumentationExitCode": 0, "cleanupErrors": 0}, f"instrumentation did not pass exactly 1/1: {run['runId']}")
        file_entry(run["captureSummary"])
        transcript = file_entry(run["instrumentationTranscript"]).read_text(encoding="utf-8")
        require("OK (1 test)" in transcript and "FAILURES!!!" not in transcript, f"instrumentation transcript invalid: {run['runId']}")
        marker_path = raw / run["expectedMarkerDictionary"]["restrictedPath"]
        require(marker_path.is_file() and marker_path.stat().st_size == run["expectedMarkerDictionary"]["bytes"] and sha(marker_path) == run["expectedMarkerDictionary"]["sha256"], f"restricted marker dictionary mismatch: {run['runId']}")
        checkpoints = run["checkpoints"]
        require(len(checkpoints) == expected_checkpoints, f"checkpoint count mismatch: {run['runId']}")
        stages = {stage["checkpoint"] for stage in checkpoints}
        require("active" in stages and "terminal" in stages and "baseline" in stages, f"required checkpoint missing: {run['runId']}")
        for checkpoint in checkpoints:
            hprof = checkpoint["rawHprof"]
            path = raw / hprof["file"]
            require(path.is_file() and path.stat().st_size == hprof["bytes"] and sha(path) == hprof["sha256"], f"restricted HPROF mismatch: {hprof['file']}")
            hprof_paths.add(path.resolve())
            report = file_entry(checkpoint["sanitizedAnalysis"])
            text = report.read_text(encoding="utf-8")
            require("B64:" not in text and "CONTROL:" not in text, f"marker value leaked into report: {report.name}")
            parsed = [
                {"kind": kind, "hits": int(hits), "rooted": int(rooted)}
                for _, kind, hits, rooted in MARKER.findall(text)
            ]
            target = [item for item in parsed if item["kind"] != "positive-control"]
            control = [item for item in parsed if item["kind"] == "positive-control"]
            require(len(target) == checkpoint["targetMarkerCount"], f"target marker count mismatch: {report.name}")
            require(sum(x["hits"] for x in target) == checkpoint["targetMatches"], f"target hits mismatch: {report.name}")
            require(sum(x["rooted"] for x in target) == checkpoint["targetStronglyRootedMatches"], f"target root count mismatch: {report.name}")
            require(sum(x["hits"] for x in control) == checkpoint["positiveControlMatches"], f"positive control hits mismatch: {report.name}")
            require(sum(x["rooted"] for x in control) == checkpoint["positiveControlStronglyRootedMatches"] and sum(x["rooted"] for x in control) > 0, f"positive control not rooted: {report.name}")
            if checkpoint["checkpoint"] == "active":
                require(checkpoint["targetStronglyRootedTypes"] > 0, f"active target not strongly rooted: {report.name}")
            if checkpoint["checkpoint"] in ("disposed", "deleted", "terminal"):
                require(checkpoint["targetStronglyRootedTypes"] == 0 and checkpoint["targetStronglyRootedMatches"] == 0, f"target remains strongly rooted after disposal: {report.name}")

    require(len(seen) == 10 and sum(len(run["checkpoints"]) for run in runs) == 40, "cohort/run/checkpoint matrix incomplete")
    require(len(hprof_paths) == 40 and len(list(HERE.rglob("*.hprof"))) == 0, "raw HPROFs must remain outside Git")
    require(not list(HERE.rglob("*expected-markers*")), "marker dictionary must remain outside Git")
    require(manifest["capture"]["rawGitIncluded"] is False and manifest["capture"]["syntheticMarkerDictionariesGitIncluded"] is False, "raw privacy scope overstated")

    excluded = manifest["capture"]["excludedAttempts"]
    require(len(excluded) == 1 and excluded[0]["capturedHeapCount"] == 0, "expected one zero-test selector attempt to be excluded")
    excluded_summary = file_entry(excluded[0]["captureSummary"])
    excluded_data = json.loads(excluded_summary.read_text(encoding="utf-8-sig"))
    require("OK (0 tests)" in excluded_data.get("instrumentation", "") and excluded_data.get("stages") == [] and excluded_data.get("markersFile") is None, "excluded attempt unexpectedly produced evidence")
    file_entry(excluded[0]["instrumentation"])

    cleanup = manifest["auditPackageCleanup"]
    file_entry(cleanup["receipt"])
    require(cleanup["api29AndApi35PackagesUninstalled"] is True and cleanup["absenceVerified"] is True, "audit package cleanup is incomplete")
    require(manifest["capture"]["rawHprofCount"] == 40 and manifest["capture"]["runCount"] == 10 and manifest["capture"]["instrumentationPasses"] == 10 and manifest["capture"]["cleanupErrors"] == 0, "capture aggregate counts do not match")

    sums = HERE / "SHA256SUMS.txt"
    expected = {}
    for line in sums.read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        expected[name] = digest.lower()
    actual = {path.relative_to(HERE).as_posix() for path in HERE.rglob("*") if path.is_file() and path != sums}
    require(set(expected) == actual, "supplement checksum membership mismatch")
    for name, digest in expected.items():
        require(sha(HERE / name) == digest, f"supplement checksum mismatch: {name}")

    print("PASS: exact d441 source/build bindings; ten 1/1 runs; 40 restricted HPROFs; positive controls; zero post-disposal strong roots; unrooted limitations; ACL, package cleanup and checksums")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
