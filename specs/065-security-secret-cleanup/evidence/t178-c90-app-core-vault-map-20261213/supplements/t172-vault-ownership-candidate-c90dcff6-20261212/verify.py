#!/usr/bin/env python3
"""Collect or verify sanitized T172 heap evidence for exact candidate c90dcff6."""
from __future__ import annotations
import argparse, csv, hashlib, json, re, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
COMMIT = "c90dcff66996510ae0f74a2b2fbf94654fe0fc55"
TREE = "fac6ddcd75d9f2b6b84023a50e7e010af0a956e2"
RAW_DEFAULT = Path(r"D:\temp\SEC065-heap-t172-c90dcff6-20261212")
RAW_RUNS = {
    "c90api29vaultdetailpass20261212": (29, "Physical Xiaomi Mi A2", "vault-detail disposal", "com.chimali.LeakCanaryMnemonicOwnerTest#vaultDetailDisposalClearsSyntheticNoteAndStoredItemOwners", ("baseline", "active", "disposed", "terminal"), 7),
    "c90api29vaultdelete20261212": (29, "Physical Xiaomi Mi A2", "VaultViewModel item deletion", "com.chimali.LeakCanaryMnemonicOwnerTest#vaultViewModelDeleteClearsSyntheticListedItemOwners", ("baseline", "active", "deleted", "terminal"), 3),
    "c90api35vaultdetail20261212": (35, "Android Test ATD emulator", "vault-detail disposal", "com.chimali.LeakCanaryMnemonicOwnerTest#vaultDetailDisposalClearsSyntheticNoteAndStoredItemOwners", ("baseline", "active", "disposed", "terminal"), 7),
    "c90api35vaultdelete20261212": (35, "Android Test ATD emulator", "VaultViewModel item deletion", "com.chimali.LeakCanaryMnemonicOwnerTest#vaultViewModelDeleteClearsSyntheticListedItemOwners", ("baseline", "active", "deleted", "terminal"), 3),
}
SOURCES = (
    "app/build.gradle.kts",
    "app/src/heapAudit/AndroidManifest.xml",
    "app/src/heapAudit/java/com/chimali/security/HeapAuditApplication.kt",
    "app/src/heapAudit/java/com/chimali/security/HeapAuditOwnerHostActivity.kt",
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
    "tools/security/HeapMarkerInspector.java",
    "tools/security/run-heap-capture.ps1",
)
APKS = ("tested-apks/app-heapAudit.apk", "tested-apks/app-heapAudit-androidTest.apk")
MARKER_RE = re.compile(r"^marker=(\d+) kind=([^ ]+) hits=(\d+) rooted=(\d+)$")

def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True).strip()

def blob_sha(relative: str) -> str:
    data = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{COMMIT}:{relative}"])
    return hashlib.sha256(data).hexdigest()

def collect(raw: Path) -> tuple[dict, list[dict]]:
    if git("rev-parse", "HEAD") != COMMIT or git("rev-parse", "HEAD^{tree}") != TREE:
        raise ValueError("active checkout is not the exact c90dcff6 candidate")
    sources = []
    for relative in SOURCES:
        path = ROOT / relative
        if not path.is_file() or sha(path) != blob_sha(relative):
            raise ValueError(f"candidate source differs or is missing: {relative}")
        sources.append({"path": relative, "sha256": sha(path)})
    raw_paths = []
    rows = []
    runs = []
    for run_id, (api, device, cohort, method, stages, target_count) in RAW_RUNS.items():
        summary_path = raw / f"{run_id}_capture-summary.json"
        marker_path = raw / f"{run_id}_expected-markers.txt"
        summary = json.loads(summary_path.read_text(encoding="utf-8-sig"))
        if summary.get("runId") != run_id or summary.get("testMethod") != method or summary.get("instrumentationExitCode") != 0 or "OK (1 test)" not in summary.get("instrumentation", "") or summary.get("cleanupErrors") != []:
            raise ValueError(f"instrumentation did not pass cleanly: {run_id}")
        markers = [line for line in marker_path.read_text(encoding="utf-8").splitlines() if line]
        if len(markers) != target_count + 1 or not markers[-1].startswith("CONTROL:"):
            raise ValueError(f"expected marker/control count mismatch: {run_id}")
        summary_stages = {item["file"]: item for item in summary.get("stages", [])}
        if set(summary_stages) != {f"{run_id}_{stage}.hprof" for stage in stages}:
            raise ValueError(f"checkpoint set mismatch: {run_id}")
        run_rows = []
        for stage in stages:
            hprof = raw / f"{run_id}_{stage}.hprof"
            analysis = raw / f"{run_id}_{stage}-analysis.txt"
            if not hprof.is_file() or not analysis.is_file():
                raise ValueError(f"missing checkpoint artifacts: {run_id}/{stage}")
            if sha(hprof) != summary_stages[hprof.name].get("sha256", "").lower():
                raise ValueError(f"capture SHA mismatch: {hprof.name}")
            parsed = []
            for line in analysis.read_text(encoding="utf-8-sig").splitlines():
                m = MARKER_RE.match(line)
                if m:
                    i, kind, hits, rooted = m.groups()
                    parsed.append({"index": int(i), "kind": kind, "hits": int(hits), "rooted": int(rooted)})
            if [p["index"] for p in parsed] != list(range(1, target_count + 2)) or parsed[-1]["kind"] != "positive-control":
                raise ValueError(f"analysis marker count/order mismatch: {hprof.name}")
            targets, control = parsed[:-1], parsed[-1]
            if control["rooted"] < 1:
                raise ValueError(f"positive control was not strongly rooted: {hprof.name}")
            if stage == "baseline" and any(t["rooted"] for t in targets):
                raise ValueError(f"target was rooted at baseline: {hprof.name}")
            if stage == "active" and not any(t["rooted"] for t in targets):
                raise ValueError(f"active target was not strongly rooted: {hprof.name}")
            if stage in ("disposed", "deleted", "terminal") and any(t["rooted"] for t in targets):
                raise ValueError(f"target remained strongly rooted after cleanup: {hprof.name}")
            row = {"run_id": run_id, "api": api, "device": device, "cohort": cohort, "checkpoint": stage,
                   "target_markers": target_count, "target_hits": sum(t["hits"] for t in targets),
                   "target_strongly_rooted": sum(t["rooted"] for t in targets),
                   "positive_control_hits": control["hits"], "positive_control_strongly_rooted": control["rooted"]}
            rows.append(row)
            run_rows.append(row)
            for p in (hprof, analysis):
                raw_paths.append(p)
        if run_rows[0]["target_strongly_rooted"] != 0 or run_rows[1]["target_strongly_rooted"] == 0 or any(r["target_strongly_rooted"] for r in run_rows[2:]):
            raise ValueError(f"root-reachability lifecycle assertion mismatch: {run_id}")
        runs.append({"runId": run_id, "api": api, "device": device, "cohort": cohort, "testMethod": method,
                     "instrumentation": "PASS: 1 test", "cleanupErrors": [], "markerCount": target_count,
                     "captureSummarySha256": sha(summary_path), "markerDictionarySha256": sha(marker_path),
                     "checkpoints": [{k: r[k] for k in ("checkpoint", "target_hits", "target_strongly_rooted", "positive_control_hits", "positive_control_strongly_rooted")} for r in run_rows]})
        raw_paths.extend((summary_path, marker_path))
        instrument = raw / f"{run_id}_instrumentation.txt"
        err = raw / f"{run_id}_instrumentation.txt.err"
        if instrument.is_file(): raw_paths.append(instrument)
        if err.is_file(): raw_paths.append(err)
    for rel in APKS:
        path = raw / rel
        if not path.is_file(): raise ValueError(f"restricted tested APK missing: {rel}")
        raw_paths.append(path)
    inspector_class = raw / "analyzer/HeapMarkerInspector.class"
    if not inspector_class.is_file(): raise ValueError("compiled heap inspector missing")
    raw_paths += list((raw / "analyzer/lib").glob("*.jar"))
    raw_paths += list((raw / "analyzer").glob("*.class"))
    raw_records = [{"path": p.relative_to(raw).as_posix(), "bytes": p.stat().st_size, "sha256": sha(p)} for p in sorted(set(raw_paths))]
    failed_id = "c90api29vaultdetail20261212"
    failed_summary = json.loads((raw / f"{failed_id}_capture-summary.json").read_text(encoding="utf-8-sig"))
    excluded = {"runId": failed_id, "instrumentationExitCode": failed_summary.get("instrumentationExitCode"),
                "reason": "Setup attempt failed before instrumentation because the heapAudit packages were not installed; zero checkpoints captured; not an app behavior result.",
                "checkpointCount": len(failed_summary.get("stages", []))}
    raw_records.append({"path": f"{failed_id}_capture-summary.json", "bytes": (raw / f"{failed_id}_capture-summary.json").stat().st_size, "sha256": sha(raw / f"{failed_id}_capture-summary.json")})
    for rel in (f"{failed_id}_instrumentation.txt", f"{failed_id}_instrumentation.txt.err"):
        p = raw / rel
        if p.is_file(): raw_records.append({"path": rel, "bytes": p.stat().st_size, "sha256": sha(p)})
    dependencies = [{"path": p.relative_to(raw).as_posix(), "sha256": sha(p), "bytes": p.stat().st_size} for p in sorted((raw / "analyzer/lib").glob("*.jar"))]
    manifest = {"schema": "t172-vault-heap-candidate-c90dcff6-v1", "recordedAtUtc": datetime.now(timezone.utc).isoformat(),
                "claimScope": "Exact-candidate c90 synthetic heap root-reachability evidence only; owner dispositions unchanged",
                "candidate": {"commit": COMMIT, "tree": TREE}, "sources": sources,
                "build": {"variant": "heapAudit (debuggable, unshrunk, test-only)", "command": ":app:assembleHeapAudit :app:assembleHeapAuditAndroidTest -PchimaliTestBuildType=heapAudit",
                          "gradle": "9.6.0", "gradleUserHome": "D:/packages/gradle", "apkHashes": [{"path": p, "sha256": sha(raw / p), "bytes": (raw / p).stat().st_size} for p in APKS]},
                "analyzer": {"source": "tools/security/HeapMarkerInspector.java", "compiledClassSha256": sha(inspector_class), "shark": "2.14", "dependencies": dependencies,
                             "referenceReferentsExcluded": True},
                "runs": runs, "excludedSetupAttempt": excluded, "restrictedRawDirectory": str(raw), "rawFiles": raw_records,
                "limits": ["Only synthetic data in the heapAudit debug/unshrunk variant was used; API 29 is one physical Mi A2 and API 35 is an AOSP ATD emulator.",
                           "Zero strongly rooted target matches mean no Java GC-root path was found at these captured checkpoints. Unrooted matches remain and have unknown origin.",
                           "These observations do not prove byte-level zeroization or erasure from native/provider/OS/Compose/IME, database/WAL/media, process-death, production R8/signing, iOS, other OEMs or physical storage.",
                           "The deletion cohort is direct VaultViewModel orchestration, not a full UI deletion ceremony; the detail cohort uses a host-owned ViewModelStore, not a full live vault ceremony.",
                           "All ten T172 owner dispositions remain Unresolved pending candidate-specific independent review; T168 remains Pending."]}
    return manifest, rows

def write_csv(path: Path, rows: list[dict]) -> None:
    fields = ("run_id", "api", "device", "cohort", "checkpoint", "target_markers", "target_hits", "target_strongly_rooted", "positive_control_hits", "positive_control_strongly_rooted")
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-dir", type=Path, default=RAW_DEFAULT)
    group = parser.add_mutually_exclusive_group(required=True); group.add_argument("--collect", action="store_true"); group.add_argument("--verify", action="store_true")
    args = parser.parse_args(); raw = args.raw_dir.resolve(); manifest, rows = collect(raw)
    manifest_path = HERE / "heap-evidence-manifest.json"; csv_path = HERE / "heap-results.csv"
    if args.collect:
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        write_csv(csv_path, rows)
        print("PASS: exact c90 candidate; four clean captures, sixteen HPROFs, four positive controls, zero rooted target matches after cleanup")
        return 0
    saved = json.loads(manifest_path.read_text(encoding="utf-8-sig")); manifest["recordedAtUtc"] = saved.get("recordedAtUtc")
    if saved != manifest: raise ValueError("manifest mismatch: candidate, source, APK, raw capture or analysis changed")
    import io
    expected = io.StringIO(newline=""); fields=("run_id","api","device","cohort","checkpoint","target_markers","target_hits","target_strongly_rooted","positive_control_hits","positive_control_strongly_rooted")
    w=csv.DictWriter(expected, fieldnames=fields); w.writeheader(); w.writerows(rows)
    if csv_path.read_text(encoding="utf-8-sig").replace("\r\n","\n") != expected.getvalue().replace("\r\n","\n"):
        raise ValueError("sanitized heap-results.csv differs from restricted HPROF analysis")
    sums = HERE / "SHA256SUMS.txt"
    for line in sums.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip(): continue
        expected_hash, relative = line.split("  ", 1)
        local_path = HERE / relative
        if not local_path.is_file() or sha(local_path) != expected_hash.lower(): raise ValueError(f"local evidence hash mismatch: {relative}")
    print("PASS: c90 candidate/source/APK binding, four captures, 16 HPROFs and analyses, restricted hashes and sanitized results")
    return 0
if __name__ == "__main__":
    try: raise SystemExit(main())
    except Exception as e: print(f"FAIL: {e}"); raise


