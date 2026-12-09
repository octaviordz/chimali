#!/usr/bin/env python3
"""Build a sanitized, candidate-bound index for the restricted 43aa heap captures."""
from __future__ import annotations

import csv
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

P = pathlib.Path(__file__).resolve().parent
REPO = P.parents[4]
RAW = pathlib.Path(r"D:\temp\SEC065-heap-candidate-43aa3a9-20261209")
CANDIDATE_CHECKOUT = pathlib.Path(r"D:\temp\chimali-t168-candidate-cd38b73")
COMMIT = "43aa3a965b52057f4b89d10d092785c314a3c180"
TREE = "285b69ea6f8b88d1d412057e5ca4cb12207ce085"
SOURCE = "app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt"
APK_PATHS = {
    "target": CANDIDATE_CHECKOUT / "app/build/outputs/apk/heapAudit/app-heapAudit.apk",
    "test": CANDIDATE_CHECKOUT / "app/build/outputs/apk/androidTest/heapAudit/app-heapAudit-androidTest.apk",
}
APK_COPY = RAW / "apk-artifacts"
RESULTS = P / "heap-results.csv"
ARTIFACTS = P / "restricted-artifact-manifest.json"


def sha(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(REPO), *args], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.decode().strip()


def record(path: pathlib.Path, role: str) -> dict[str, object]:
    return {"path": str(path), "role": role, "size_bytes": path.stat().st_size, "sha256": sha(path)}


def main() -> None:
    if git("rev-parse", f"{COMMIT}^{{tree}}") != TREE:
        raise SystemExit("candidate tree does not match the expected 43aa3a9 tree")
    checkout_head = subprocess.run(["git", "-C", str(CANDIDATE_CHECKOUT), "rev-parse", "HEAD"], check=True, text=True, capture_output=True).stdout.strip()
    if checkout_head != COMMIT:
        raise SystemExit("candidate build checkout is not at the exact candidate commit")
    if not RAW.is_dir():
        raise SystemExit("restricted raw heap directory is unavailable")

    for label, source in APK_PATHS.items():
        if not source.is_file():
            raise SystemExit(f"candidate heapAudit {label} APK is unavailable")
        destination = APK_COPY / source.name
        APK_COPY.mkdir(parents=True, exist_ok=True)
        if not destination.exists() or sha(destination) != sha(source):
            shutil.copy2(source, destination)
    acl = subprocess.run(["icacls", str(APK_COPY), "/inheritance:r", "/grant:r", "*S-1-5-18:(OI)(CI)F", f"*{subprocess.run(['whoami','/user','/fo','csv','/nh'],check=True,capture_output=True,text=True).stdout.strip().split(',')[1].strip(' \"')}:(OI)(CI)F"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    del acl
    user_sid = subprocess.run(["powershell", "-Command", "[Security.Principal.WindowsIdentity]::GetCurrent().User.Value"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True).stdout.strip()
    for file in APK_COPY.iterdir():
        subprocess.run(["icacls", str(file), "/inheritance:r", "/grant:r", "*S-1-5-18:F", f"*{user_sid}:F"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    source_sha = hashlib.sha256(subprocess.run(["git", "-C", str(REPO), "show", f"{COMMIT}:{SOURCE}"], check=True, stdout=subprocess.PIPE).stdout).hexdigest()
    source_local = CANDIDATE_CHECKOUT / SOURCE
    if sha(source_local) != source_sha:
        raise SystemExit("candidate heap test source differs from the committed source blob")
    analyzer = REPO / "tools/security/HeapMarkerInspector.java"
    analyzer_sha = sha(analyzer)
    committed_analyzer_sha = hashlib.sha256(subprocess.run(["git", "-C", str(REPO), "show", f"{COMMIT}:tools/security/HeapMarkerInspector.java"], check=True, stdout=subprocess.PIPE).stdout).hexdigest()
    if analyzer_sha != committed_analyzer_sha:
        raise SystemExit("heap inspector differs from the exact candidate source blob")
    class_files = sorted((RAW / "tools").glob("*.class"))
    if not class_files:
        raise SystemExit("compiled heap inspector classes are unavailable")

    artifact_rows: list[dict[str, object]] = []
    summaries = sorted(RAW.glob("api*/**/*_capture-summary.json"))
    if len(summaries) != 10:
        raise SystemExit(f"expected 10 capture summaries, found {len(summaries)}")
    result_rows: list[dict[str, object]] = []
    target_zero_checkpoints = {"disposed", "deleted", "terminal"}
    for summary_path in summaries:
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        run_id = summary["runId"]
        device = "Mi A2" if summary["serial"] == "2ac6876" else "Android Test ATD"
        api = 29 if device == "Mi A2" else 35
        if summary.get("instrumentationExitCode") != 0 or summary.get("cleanupErrors"):
            raise SystemExit(f"instrumentation failed or cleanup errors recorded for {run_id}")
        transcript = summary.get("instrumentation", "")
        if not re.search(r"OK \(1 test\)", transcript):
            raise SystemExit(f"instrumentation transcript did not report exactly one passing test for {run_id}")
        marker_path = pathlib.Path(summary["markersFile"])
        if not marker_path.is_file():
            raise SystemExit(f"restricted expected-marker dictionary missing for {run_id}")
        artifact_rows.append(record(summary_path, "capture-summary"))
        artifact_rows.append(record(marker_path, "restricted-marker-dictionary"))
        instrumentation_path = summary_path.with_name(f"{run_id}_instrumentation.txt")
        error_path = instrumentation_path.with_suffix(instrumentation_path.suffix + ".err")
        if not instrumentation_path.is_file() or not error_path.is_file():
            raise SystemExit(f"instrumentation transcript/stderr missing for {run_id}")
        artifact_rows.append(record(instrumentation_path, "instrumentation-transcript"))
        artifact_rows.append(record(error_path, "instrumentation-stderr"))

        for stage in summary["stages"]:
            hprof = summary_path.parent / stage["file"]
            analysis = hprof.with_suffix(".heap-analysis.txt")
            if not hprof.is_file() or sha(hprof).upper() != stage["sha256"].upper():
                raise SystemExit(f"HPROF missing or digest mismatch: {hprof.name}")
            if not analysis.is_file():
                raise SystemExit(f"sanitized analysis output missing for {hprof.name}")
            artifact_rows.append(record(hprof, "restricted-hprof"))
            artifact_rows.append(record(analysis, "restricted-analysis-output"))
            checkpoint = hprof.stem.rsplit("_", 1)[-1]
            parsed: list[tuple[str, int, int]] = []
            for line in analysis.read_text(encoding="utf-8", errors="replace").splitlines():
                m = re.match(r"marker=\d+ kind=([a-zA-Z0-9_-]+) hits=(\d+) rooted=(\d+)$", line)
                if m:
                    parsed.append((m.group(1), int(m.group(2)), int(m.group(3))))
            if not parsed:
                raise SystemExit(f"no marker summary rows in analysis output for {hprof.name}")
            target = [x for x in parsed if x[0] != "positive-control"]
            positive = [x for x in parsed if x[0] == "positive-control"]
            if len(positive) != 1 or positive[0][2] < 1:
                raise SystemExit(f"positive control was not rooted exactly once in {hprof.name}")
            target_roots = sum(x[2] for x in target)
            if checkpoint == "active" and target_roots < 1:
                raise SystemExit(f"active checkpoint has no rooted target marker: {hprof.name}")
            if checkpoint in target_zero_checkpoints and target_roots != 0:
                raise SystemExit(f"post-disposal checkpoint has rooted target markers: {hprof.name}")
            result_rows.append({
                "candidate_commit": COMMIT,
                "candidate_tree": TREE,
                "run_id": run_id,
                "device": device,
                "api_level": api,
                "cohort": run_id.split("_")[1],
                "checkpoint": checkpoint,
                "hprof_file": hprof.name,
                "hprof_size_bytes": hprof.stat().st_size,
                "hprof_sha256": sha(hprof),
                "analysis_file": analysis.name,
                "analysis_sha256": sha(analysis),
                "target_marker_kinds": len(target),
                "target_hits_total": sum(x[1] for x in target),
                "target_rooted_total": target_roots,
                "positive_control_hits": positive[0][1],
                "positive_control_rooted": positive[0][2],
            })

    for name, source in APK_PATHS.items():
        stored = APK_COPY / source.name
        if not stored.is_file() or sha(stored) != sha(source):
            raise SystemExit(f"preserved candidate APK mismatch: {name}")
        artifact_rows.append(record(stored, f"candidate-heapAudit-{name}-apk"))
    for class_file in class_files:
        artifact_rows.append(record(class_file, "compiled-heap-inspector-class"))
    artifact_rows.append(record(analyzer, "candidate-heap-inspector-source"))
    if len(result_rows) != 40:
        raise SystemExit(f"expected 40 checkpoint results, found {len(result_rows)}")

    fields = list(result_rows[0])
    with RESULTS.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(result_rows)
    manifest = {
        "schema": "ChimaliT168HeapSupplementV1",
        "candidate_commit": COMMIT,
        "candidate_tree": TREE,
        "capture_type": "supplemental-exact-candidate-heap-audit-not-canonical-coverage",
        "restricted_root": str(RAW),
        "device_cohorts": [
            {"name": "Mi A2", "api_level": 29, "serial": "2ac6876"},
            {"name": "Android Test ATD", "api_level": 35, "serial": "emulator-5554"},
        ],
        "source": {"path": SOURCE, "sha256": source_sha},
        "apk_artifacts": {k: {"restricted_path": str(APK_COPY / v.name), "sha256": sha(APK_COPY / v.name), "size_bytes": (APK_COPY / v.name).stat().st_size} for k, v in APK_PATHS.items()},
        "heap_inspector": {"path": "tools/security/HeapMarkerInspector.java", "sha256": analyzer_sha, "shark_version": "2.14", "compiled_classes": [{"path": str(x), "sha256": sha(x)} for x in class_files]},
        "instrumentation_runs": len(summaries),
        "hprof_count": sum(1 for x in artifact_rows if x["role"] == "restricted-hprof"),
        "analysis_count": sum(1 for x in artifact_rows if x["role"] == "restricted-analysis-output"),
        "results_csv_sha256": sha(RESULTS),
        "restricted_artifacts": sorted(artifact_rows, key=lambda x: (str(x["role"]), str(x["path"]))),
        "interpretation": {
            "active_owner_checkpoints_rooted": True,
            "post_disposal_delete_terminal_rooted_target_markers": 0,
            "checkpoints_with_unrooted_target_matches": sum(int(x["target_hits_total"]) > 0 and int(x["target_rooted_total"]) == 0 for x in result_rows),
            "post_disposal_delete_terminal_checkpoints_with_unrooted_matches": sum(x["checkpoint"] in target_zero_checkpoints and int(x["target_hits_total"]) > 0 and int(x["target_rooted_total"]) == 0 for x in result_rows),
            "post_disposal_delete_terminal_checkpoint_count": sum(x["checkpoint"] in target_zero_checkpoints for x in result_rows),
            "claim_limit": "No byte-level zeroization, object absence, ART/native/provider/OS erasure, persistence/WAL/media erasure, or production R8/signing claim.",
        },
    }
    ARTIFACTS.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {RESULTS.name}: {len(result_rows)} sanitized checkpoints; {manifest['hprof_count']} HPROFs; {manifest['analysis_count']} analyses")


if __name__ == "__main__":
    main()
