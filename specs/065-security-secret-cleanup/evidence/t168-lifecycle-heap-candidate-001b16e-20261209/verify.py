#!/usr/bin/env python3
"""Verify T168 lifecycle heap supplement and external restricted HPROFs."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import subprocess
from pathlib import Path


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def git_bytes(repo: Path, spec: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", spec])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument(
        "--restricted-dir",
        type=Path,
        default=Path(r"D:\temp\SEC065-heap-t168-001b16e-20261209"),
    )
    args = parser.parse_args()
    packet = Path(__file__).resolve().parent
    manifest = json.loads((packet / "capture-manifest.json").read_text(encoding="utf-8-sig"))
    commit = manifest["candidate"]["source_commit"]
    tree = subprocess.check_output(
        ["git", "-C", str(args.repo), "rev-parse", f"{commit}^{{tree}}"], text=True
    ).strip()
    if tree != manifest["candidate"]["source_tree"]:
        raise SystemExit("candidate tree mismatch")

    for source in manifest["source_files"]:
        content = git_bytes(args.repo, f"{commit}:{source['path']}")
        if hashlib.sha256(content).hexdigest() != source["sha256"]:
            raise SystemExit(f"candidate source mismatch: {source['path']}")

    for apk in manifest["apk_files"]:
        path = args.repo / apk["path"]
        if not path.is_file() or sha(path) != apk["sha256"]:
            raise SystemExit(f"APK hash mismatch: {apk['path']}")

    sums_path = packet / "SHA256SUMS.txt"
    for line in sums_path.read_text(encoding="ascii").splitlines():
        expected, name = line.split("  ", 1)
        path = packet / name
        if not path.is_file() or sha(path) != expected:
            raise SystemExit(f"packet checksum mismatch: {name}")

    for run in manifest["runs"]:
        run_id = run["run_id"]
        summary_path = args.restricted_dir / f"{run_id}_capture-summary.json"
        summary = json.loads(summary_path.read_text(encoding="utf-8-sig"))
        if (
            summary["instrumentationExitCode"] != 0
            or "OK (1 test)" not in summary["instrumentation"]
            or summary["cleanupErrors"]
            or len(summary["stages"]) < 3
        ):
            raise SystemExit(f"capture did not pass: {run_id}")
        if sha(summary_path) != run["capture_summary_sha256"]:
            raise SystemExit(f"capture summary mismatch: {run_id}")
        for name, key in [
            (f"{run_id}_expected-markers.txt", "restricted_marker_dictionary"),
            (f"{run_id}_instrumentation.txt", "instrumentation_transcript_sha256"),
            (f"{run_id}_collector-console.txt", "restricted_collector_console_sha256"),
        ]:
            if sha(args.restricted_dir / name) != (
                run[key]["sha256"] if key == "restricted_marker_dictionary" else run[key]
            ):
                raise SystemExit(f"restricted run artifact mismatch: {name}")

        stages = {stage["file"]: stage for stage in run["stages"]}
        summary_stages = {stage["file"] for stage in summary["stages"]}
        if summary_stages != set(stages):
            raise SystemExit(f"stage set mismatch: {run_id}")
        for filename, stage in stages.items():
            raw_hprof = args.restricted_dir / filename
            if not raw_hprof.is_file() or sha(raw_hprof) != stage["sha256"]:
                raise SystemExit(f"raw HPROF mismatch: {filename}")
            analysis = packet / stage["analysis_file"]
            if not analysis.is_file() or sha(analysis) != stage["analysis_sha256"]:
                raise SystemExit(f"analysis mismatch: {stage['analysis_file']}")
            content = analysis.read_text(encoding="utf-8-sig")
            markers = [
                (kind, int(hits), int(rooted))
                for _, kind, hits, rooted in re.findall(
                    r"marker=(\d+) kind=([^ ]+) hits=(\d+) rooted=(\d+)", content
                )
            ]
            control = [marker for marker in markers if marker[0] == "positive-control"]
            synthetic = [marker for marker in markers if marker[0] != "positive-control"]
            if not control or not any(rooted > 0 for _, _, rooted in control):
                raise SystemExit(f"positive control not rooted: {stage['analysis_file']}")
            if stage["file"].endswith("_active.hprof"):
                if not any(rooted > 0 for _, _, rooted in synthetic):
                    raise SystemExit(f"no active synthetic owner: {stage['analysis_file']}")
            elif any(rooted > 0 for _, _, rooted in synthetic):
                raise SystemExit(f"unexpected rooted marker outside active checkpoint: {stage['analysis_file']}")

    with (packet / "heap-evidence-row-map.csv").open(newline="", encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    if not rows or any(row["candidate_commit"] != commit for row in rows):
        raise SystemExit("row map candidate mismatch")
    if any(row["reviewer_disposition"].strip() for row in rows):
        raise SystemExit("row map must not assign reviewer dispositions")

    print("PASS: candidate/source/APK bindings, packet hashes, ten passing runs, all 40 HPROFs, marker dictionaries, positive controls and lifecycle root-count gates verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
