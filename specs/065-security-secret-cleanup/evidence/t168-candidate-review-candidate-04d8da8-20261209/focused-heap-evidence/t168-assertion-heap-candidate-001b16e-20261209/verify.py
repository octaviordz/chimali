#!/usr/bin/env python3
"""Verify the candidate-bound assertion heap supplement and restricted raw files."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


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
    commit = manifest["candidate"]["commit"]
    tree = subprocess.check_output(
        ["git", "-C", str(args.repo), "rev-parse", f"{commit}^{{tree}}"], text=True
    ).strip()
    if tree != manifest["candidate"]["tree"]:
        raise SystemExit(f"candidate tree mismatch: {tree}")

    for source in manifest["source_files"]:
        content = subprocess.check_output(
            ["git", "-C", str(args.repo), "show", f"{commit}:{source['path']}"]
        )
        if hashlib.sha256(content).hexdigest() != source["sha256"]:
            raise SystemExit(f"candidate source hash mismatch: {source['path']}")

    for apk in manifest["apk_files"]:
        path = args.repo / apk["path"]
        if not path.is_file() or sha256(path) != apk["sha256"]:
            raise SystemExit(f"APK fingerprint mismatch: {apk['path']}")

    sums_path = packet / "SHA256SUMS.txt"
    for line in sums_path.read_text(encoding="ascii").splitlines():
        expected, name = line.split("  ", 1)
        path = packet / name
        if not path.is_file() or sha256(path) != expected:
            raise SystemExit(f"packet file hash mismatch: {name}")

    for run in manifest["runs"]:
        summary_path = args.restricted_dir / f"{run['run_id']}_capture-summary.json"
        summary = json.loads(summary_path.read_text(encoding="utf-8-sig"))
        if summary["instrumentationExitCode"] != 0 or "OK (1 test)" not in summary["instrumentation"]:
            raise SystemExit(f"instrumentation did not pass: {run['run_id']}")
        if summary["cleanupErrors"] or len(summary["stages"]) != 3:
            raise SystemExit(f"capture incomplete: {run['run_id']}")
        markers = args.restricted_dir / f"{run['run_id']}_expected-markers.txt"
        if sha256(markers) != run["restricted_expected_markers_sha256"]:
            raise SystemExit(f"marker dictionary hash mismatch: {run['run_id']}")
        for stage in run["stages"]:
            path = args.restricted_dir / stage["file"]
            if not path.is_file() or sha256(path) != stage["sha256"]:
                raise SystemExit(f"raw HPROF mismatch: {stage['file']}")

    print(
        "PASS: candidate/tree and source hashes, packet checksums, both 1/1 device runs, "
        "six raw HPROFs and marker-dictionary hashes verified."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
