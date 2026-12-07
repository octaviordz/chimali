#!/usr/bin/env python3
"""Read-only verification of the d16 removed-path reassessment addendum."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
DEFAULT_PACKET = Path(r"D:\temp\t168-candidate-d16d1526-review-20261207")
DATA = json.loads((HERE / "evidence.json").read_text(encoding="utf-8"))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(repo: Path, *args: str, binary: bool = False):
    result = subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)
    return result.stdout if binary else result.stdout.decode("utf-8", "replace").strip()


def verify_sums() -> int:
    sums = HERE / "SHA256SUMS.txt"
    entries: dict[str, str] = {}
    for line in sums.read_text(encoding="ascii").splitlines():
        digest, name = line.split("  ", 1)
        if name in entries or Path(name).is_absolute() or ".." in Path(name).parts:
            raise ValueError(f"unsafe/duplicate checksum entry: {name}")
        entries[name] = digest
        path = HERE / name
        if not path.is_file() or sha(path.read_bytes()) != digest:
            raise ValueError(f"addendum digest mismatch: {name}")
    actual = {p.name for p in HERE.iterdir() if p.is_file() and p.name != sums.name}
    if actual != set(entries):
        raise ValueError("SHA256SUMS.txt does not cover the exact addendum file set")
    return len(entries)


def blob_sha(repo: Path, revision: str, path: str) -> str:
    return sha(git(repo, "show", f"{revision}:{path}", binary=True))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=HERE.parents[3])
    parser.add_argument("--packet", type=Path, default=DEFAULT_PACKET)
    args = parser.parse_args()
    repo = args.repo.resolve()
    packet = args.packet.resolve()
    candidate = DATA["candidate_commit"]
    if git(repo, "rev-parse", f"{candidate}^{{tree}}") != DATA["candidate_tree"]:
        raise ValueError("candidate commit/tree mismatch")
    refactor = DATA["refactor_commit"]
    git(repo, "merge-base", "--is-ancestor", refactor, candidate, binary=True)
    manifest = json.loads((packet / "candidate-run" / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("run_id") != DATA["capture_run_id"] or manifest.get("git", {}).get("source_commit") != candidate:
        raise ValueError("candidate capture identity mismatch")
    artifacts = {a["path"]: a["sha256"] for a in manifest.get("artifacts", [])}

    for row in DATA["rows"]:
        old_path = row["historical_path"]
        try:
            old_digest = blob_sha(repo, row["historical_parent_commit"], old_path)
        except subprocess.CalledProcessError:
            raise ValueError(f"historical source is missing from pre-refactor commit: {old_path}")
        if old_digest != row["historical_sha256"]:
            raise ValueError(f"historical source digest mismatch: {old_path}")
        if subprocess.run(["git", "-C", str(repo), "cat-file", "-e", f"{candidate}:{old_path}"], capture_output=True).returncode == 0:
            raise ValueError(f"historical path still exists in candidate: {old_path}")
        current_path = row["current_path"]
        if blob_sha(repo, candidate, current_path) != row["current_sha256"]:
            raise ValueError(f"candidate source digest mismatch: {current_path}")

        for report in row.get("reports", []):
            report_path = report["path"]
            report_file = packet / "candidate-run" / report_path
            if artifacts.get(report_path) != report["sha256"] or not report_file.is_file() or sha(report_file.read_bytes()) != report["sha256"]:
                raise ValueError(f"candidate report binding mismatch: {report_path}")
            root = ET.fromstring(report_file.read_bytes())
            if (int(root.attrib.get("tests", -1)) != report["tests"] or
                    int(root.attrib.get("failures", -1)) != 0 or
                    int(root.attrib.get("errors", -1)) != 0 or
                    int(root.attrib.get("skipped", -1)) != 0):
                raise ValueError(f"candidate JUnit counters mismatch: {report_path}")

    benchmark_path = DATA["rows"][1]["current_path"]
    if any("CredentialListScrollBenchmark" in suite.get("suite_name", "") for suite in manifest.get("suites", [])):
        raise ValueError(f"unexpected candidate macrobenchmark suite for {benchmark_path}")
    files = verify_sums()
    print(f"PASS candidate={candidate[:8]} rows=2 hmacReports=3 benchmarkRuntime=absent addendumFiles={files}")
    print("No reviewer disposition or source-equivalence claim is generated.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError, json.JSONDecodeError, ET.ParseError) as exc:
        raise SystemExit(f"ERROR: {exc}")
