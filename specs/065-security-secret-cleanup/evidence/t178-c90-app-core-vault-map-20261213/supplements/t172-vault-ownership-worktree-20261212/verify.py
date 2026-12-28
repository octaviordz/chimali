#!/usr/bin/env python3
"""Collect or verify sanitized T172 vault heap evidence against restricted captures."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CANDIDATE = "8183b9d82ccbdf10c6b9038c3122b7ab11a9538c"
TREE = "67efb19350ce8e2a4756e737172fd591515b3507"
RUNS = {
    "t172vaultdetailapi29": {"api": 29, "device": "Physical Xiaomi Mi A2", "cohort": "password-and-card-detail-disposal", "checkpoints": ("baseline", "active", "disposed", "terminal"), "markers": 22},
    "t172vaultdetailapi35": {"api": 35, "device": "Android Test ATD emulator", "cohort": "password-and-card-detail-disposal", "checkpoints": ("baseline", "active", "disposed", "terminal"), "markers": 22},
    "t172vaultdeleteapi29": {"api": 29, "device": "Physical Xiaomi Mi A2", "cohort": "vault-viewmodel-item-deletion", "checkpoints": ("baseline", "active", "deleted", "terminal"), "markers": 4},
    "t172vaultdeleteapi35": {"api": 35, "device": "Android Test ATD emulator", "cohort": "vault-viewmodel-item-deletion", "checkpoints": ("baseline", "active", "deleted", "terminal"), "markers": 4},
}
METHODS = {
    "password-and-card-detail-disposal": "com.chimali.LeakCanaryMnemonicOwnerTest#vaultPasswordAndCardDisposalClearsSyntheticPayloadOwners",
    "vault-viewmodel-item-deletion": "com.chimali.LeakCanaryMnemonicOwnerTest#vaultViewModelDeleteClearsSyntheticListedItemOwners",
}
SOURCES = (
    "app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt",
    "feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultViewModel.kt",
    "feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultModule.kt",
    "feature/vault/src/main/java/com/chimali/feature/vault/api/VaultMvi.kt",
    "feature/vault/src/main/java/com/chimali/feature/vault/api/VaultService.kt",
    "feature/vault/src/main/java/com/chimali/feature/vault/ui/LabelManagerScreen.kt",
    "feature/vault/src/main/java/com/chimali/feature/vault/ui/LabelSelection.kt",
    "feature/vault/src/main/java/com/chimali/feature/vault/ui/model/LabelUiModel.kt",
    "feature/vault/src/main/java/com/chimali/feature/vault/ui/PasswordDetailScreen.kt",
    "feature/vault/src/main/java/com/chimali/feature/vault/ui/EntrySaveError.kt",
    "feature/vault/src/main/java/com/chimali/feature/vault/ui/components/LegibleSecretText.kt",
    "feature/vault/src/main/java/com/chimali/feature/vault/ui/VaultListScreen.kt",
    "feature/vault/src/main/java/com/chimali/feature/vault/ui/navigation/VaultNavGraph.kt",
    "feature/vault/src/androidTest/java/com/chimali/feature/vault/ui/SensitiveDetailScreenDisposalTest.kt",
    "feature/vault/src/androidTest/java/com/chimali/feature/vault/ui/LabelManagerLifecycleCleanupTest.kt",
    "feature/vault/src/androidTest/java/com/chimali/feature/vault/ui/navigation/VaultOwnershipNavigationTest.kt",
    "tools/security/HeapMarkerInspector.java",
    "tools/security/run-heap-capture.ps1",
)
APK_PATHS = (
    "app/build/outputs/apk/heapAudit/app-heapAudit.apk",
    "app/build/outputs/apk/androidTest/heapAudit/app-heapAudit-androidTest.apk",
)
ANALYSIS_RE = re.compile(r"^marker=(\d+) kind=([^ ]+) hits=(\d+) rooted=(\d+)$")


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True).strip()


def collect(raw: Path) -> tuple[dict, list[dict]]:
    head = git("rev-parse", "HEAD")
    tree = git("rev-parse", "HEAD^{tree}")
    if head != CANDIDATE or tree != TREE:
        raise ValueError(f"base identity mismatch: {head}/{tree}")
    source_rows = []
    for relative in SOURCES:
        path = ROOT / relative
        if not path.is_file():
            raise ValueError(f"source missing: {relative}")
        current = sha(path)
        committed = hashlib.sha256(subprocess.check_output(["git", "-C", str(ROOT), "show", f"HEAD:{relative}"])).hexdigest()
        if current != committed:
            raise ValueError(f"T172 source differs from base candidate: {relative}")
        source_rows.append({"path": relative, "sha256": current, "matchesBaseCandidate": True})

    with (HERE / "vault-row-map.csv").open(encoding="utf-8-sig", newline="") as stream:
        mapping = list(csv.DictReader(stream))
    index_path = HERE.parents[0] / "t168-unresolved-source-index-8183b9d-20261212.csv"
    with index_path.open(encoding="utf-8-sig", newline="") as stream:
        expected_rows = {row["usage_id"]: row for row in csv.DictReader(stream) if row["source_path"].startswith("feature/vault/")}
    if len(mapping) != 10 or len({row["usage_id"] for row in mapping}) != 10 or {row["usage_id"] for row in mapping} != set(expected_rows):
        raise ValueError("T172 row map must contain exactly the ten indexed vault IDs, once each")
    for row in mapping:
        if row["source_path"] != expected_rows[row["usage_id"]]["source_path"]:
            raise ValueError(f"mapped source path mismatch: {row['usage_id']}")
        path = ROOT / row["source_path"]
        committed = hashlib.sha256(subprocess.check_output(["git", "-C", str(ROOT), "show", f"HEAD:{row['source_path']}"])).hexdigest()
        if sha(path) != row["source_sha256"].lower() or sha(path) != committed:
            raise ValueError(f"mapped source hash mismatch: {row['usage_id']}")

    report_dir = HERE / "reports"
    xml_files = list(report_dir.glob("*.xml"))
    host_files = [path for path in xml_files if not path.name.startswith(("nav-", "detail-", "label-"))]
    host_totals = {"reports": len(host_files), "tests": 0, "failures": 0, "errors": 0, "skipped": 0}
    for path in host_files:
        root = ET.parse(path).getroot()
        suites = [root] if root.tag == "testsuite" else list(root.iter("testsuite"))
        for suite in suites:
            for field in ("tests", "failures", "errors", "skipped"):
                host_totals[field] += int(suite.attrib.get(field, "0"))
    if host_totals != {"reports": 23, "tests": 119, "failures": 0, "errors": 0, "skipped": 0}:
        raise ValueError(f"vault host suite aggregate mismatch: {host_totals}")
    device_totals = {prefix: [] for prefix in ("nav-", "detail-", "label-")}
    for prefix in device_totals:
        for path in xml_files:
            if not path.name.startswith(prefix):
                continue
            root = ET.parse(path).getroot()
            suite = next(root.iter("testsuite"))
            device_totals[prefix].append({"file": path.name, "tests": int(suite.attrib.get("tests", "0")), "failures": int(suite.attrib.get("failures", "0")), "errors": int(suite.attrib.get("errors", "0")), "skipped": int(suite.attrib.get("skipped", "0"))})
        expected_count = {"nav-": 21, "detail-": 6, "label-": 1}[prefix]
        if len(device_totals[prefix]) != 3 or any(row["tests"] != expected_count or row["failures"] or row["errors"] or row["skipped"] for row in device_totals[prefix]):
            raise ValueError(f"device suite report mismatch: {prefix}")

    copied_apks = []
    for relative in APK_PATHS:
        source = ROOT / relative
        if not source.is_file():
            raise ValueError(f"APK missing: {relative}")
        destination = raw / "tested-apks" / source.name
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists() and sha(destination) != sha(source):
            raise ValueError(f"restricted APK copy differs: {destination.name}")
        if not destination.exists():
            shutil.copy2(source, destination)
        copied_apks.append({"path": relative, "restrictedCopy": str(destination.relative_to(raw)), "bytes": source.stat().st_size, "sha256": sha(source)})

    runs = []
    csv_rows = []
    for run_id, meta in RUNS.items():
        summary_path = raw / f"{run_id}_capture-summary.json"
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        cohort = meta["cohort"]
        if summary.get("testMethod") != METHODS[cohort] or summary.get("instrumentationExitCode") != 0 or "OK (1 test)" not in summary.get("instrumentation", "") or summary.get("cleanupErrors") != []:
            raise ValueError(f"instrumentation did not pass cleanly: {run_id}")
        if {s["file"] for s in summary.get("stages", [])} != {f"{run_id}_{x}.hprof" for x in meta["checkpoints"]}:
            raise ValueError(f"checkpoint set mismatch: {run_id}")
        marker_file = raw / f"{run_id}_expected-markers.txt"
        if not marker_file.is_file():
            raise ValueError(f"restricted marker dictionary missing: {run_id}")
        checkpoint_rows = []
        positive_index = meta["markers"]
        for stage_name in meta["checkpoints"]:
            heap = raw / f"{run_id}_{stage_name}.hprof"
            analysis = raw / f"{run_id}_{stage_name}-analysis.txt"
            if not heap.is_file() or not analysis.is_file():
                raise ValueError(f"checkpoint file missing: {run_id}/{stage_name}")
            stage = next(s for s in summary["stages"] if s["file"] == heap.name)
            heap_hash = sha(heap)
            if stage.get("sha256", "").lower() != heap_hash:
                raise ValueError(f"capture digest mismatch: {heap.name}")
            parsed = []
            for line in analysis.read_text(encoding="utf-8").splitlines():
                match = ANALYSIS_RE.match(line)
                if match:
                    index, kind, hits, rooted = match.groups()
                    parsed.append({"index": int(index), "kind": kind, "hits": int(hits), "rooted": int(rooted)})
            if len(parsed) != meta["markers"] or [x["index"] for x in parsed] != list(range(1, positive_index + 1)) or parsed[-1]["kind"] != "positive-control":
                raise ValueError(f"marker set or positive control mismatch: {heap.name}")
            targets = parsed[:-1]
            control = parsed[-1]
            if control["rooted"] < 1:
                raise ValueError(f"positive control was not rooted: {heap.name}")
            if stage_name == "baseline" and any(x["rooted"] for x in targets):
                raise ValueError(f"target marker is strongly rooted before the cohort: {heap.name}")
            if stage_name == "active" and not any(x["rooted"] for x in targets):
                raise ValueError(f"active target owner was not rooted: {heap.name}")
            if stage_name in {"disposed", "deleted", "terminal"} and any(x["rooted"] for x in targets):
                raise ValueError(f"target marker remains strongly rooted after cleanup: {heap.name}")
            record = {
                "name": stage_name,
                "file": heap.name,
                "bytes": heap.stat().st_size,
                "sha256": heap_hash,
                "analysisFile": analysis.name,
                "analysisSha256": sha(analysis),
                "targetMarkerCount": len(targets),
                "targetHits": sum(x["hits"] for x in targets),
                "targetStronglyRooted": sum(x["rooted"] for x in targets),
                "positiveControlHits": control["hits"],
                "positiveControlStronglyRooted": control["rooted"],
            }
            checkpoint_rows.append(record)
            csv_rows.append({"run_id": run_id, "api": meta["api"], "device": meta["device"], "cohort": cohort, **{k: record[k] for k in ("name", "targetMarkerCount", "targetHits", "targetStronglyRooted", "positiveControlHits", "positiveControlStronglyRooted")}})
        runs.append({
            "runId": run_id,
            "device": meta["device"],
            "api": meta["api"],
            "cohort": cohort,
            "method": METHODS[cohort],
            "instrumentation": "PASS: 1 test",
            "cleanupErrors": [],
            "captureSummary": {"file": summary_path.name, "bytes": summary_path.stat().st_size, "sha256": sha(summary_path)},
            "markerDictionaryRestricted": {"file": marker_file.name, "bytes": marker_file.stat().st_size, "sha256": sha(marker_file)},
            "checkpoints": checkpoint_rows,
        })

    manifest = {
        "schema": "t172-vault-ownership-heap-worktree-v1",
        "recordedAtUtc": datetime.now(timezone.utc).isoformat(),
        "claimScope": "Synthetic heap root-reachability observations from dirty implementation worktree; no candidate-wide acceptance",
        "baseCandidate": {"commit": CANDIDATE, "tree": TREE},
        "worktree": {"branch": git("branch", "--show-current"), "dirty": bool(git("status", "--porcelain")),
                     "t172SourcesMatchBaseCandidate": True,
                     "otherWorktreeChangesAffectCaptureAPK": ["AppNavGraph/AppRoutingState and clipboard observer test sources are compiled in the app APK; the direct VaultViewModel harness does not exercise them."]},
        "validationReports": {"host": host_totals, "device": device_totals},
        "build": {"variant": "heapAudit (debuggable, unshrunk, test-only)",
                  "tasks": ["-PchimaliTestBuildType=heapAudit :app:assembleHeapAuditAndroidTest :app:assembleHeapAudit"],
                  "gradle": "9.6.0", "gradleUserHome": "D:/packages/gradle", "sources": source_rows, "apks": copied_apks},
        "analysis": {"inspector": "tools/security/HeapMarkerInspector.java", "shark": "2.14", "referenceReferentsExcluded": True,
                     "inspectorClassSha256": sha(raw / "analyzer" / "HeapMarkerInspector.class")},
        "rawDirectory": str(raw),
        "runs": runs,
        "limits": [
            "The worktree contains unrelated implementation/evidence edits. APK digests and unchanged T172 source hashes are recorded; this is not a clean canonical capture or candidate-wide test result.",
            "Only synthetic data in a debuggable, unshrunk heapAudit variant was used. API 35 is an emulator; API 29 is one physical Xiaomi device.",
            "Zero strongly rooted matches are limited to Java GC-root reachability in these dumps. Unrooted matches remain and their origin is unknown; no byte-level zeroization, native/provider/OS/renderer, storage/WAL/media, process-death, production R8/signing, iOS or OEM-wide claim is made.",
            "ViewModel deletion exercises repository/aggregate deletion separately from UI orchestration; the detail disposal cohort does not include live IME/renderer observation.",
        ],
    }
    return manifest, csv_rows


def write_csv(path: Path, rows: list[dict]) -> None:
    fields = ("run_id", "api", "device", "cohort", "name", "targetMarkerCount", "targetHits", "targetStronglyRooted", "positiveControlHits", "positiveControlStronglyRooted")
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-dir", type=Path, required=True)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--collect", action="store_true")
    group.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    raw = args.raw_dir.resolve()
    manifest_path = HERE / "heap-evidence-manifest.json"
    csv_path = HERE / "heap-marker-results.csv"
    manifest, rows = collect(raw)
    if args.collect:
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        write_csv(csv_path, rows)
        print("PASS: collected 4 vault cohorts (16 HPROFs) with positive controls and zero strong target roots at terminal checkpoints")
        return 0
    saved = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["recordedAtUtc"] = saved.get("recordedAtUtc")
    if saved != manifest:
        raise ValueError("manifest mismatch; source, raw capture, analysis, APK, or identity changed")
    import io
    expected = io.StringIO(newline="")
    fields = ("run_id", "api", "device", "cohort", "name", "targetMarkerCount", "targetHits", "targetStronglyRooted", "positiveControlHits", "positiveControlStronglyRooted")
    writer = csv.DictWriter(expected, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
    if csv_path.read_text(encoding="utf-8").replace("\r\n", "\n") != expected.getvalue().replace("\r\n", "\n"):
        raise ValueError("sanitized heap result CSV differs from restricted observations")
    print("PASS: candidate/source/APK bindings, 16 HPROFs, 16 analyses, and sanitized checkpoint results verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
