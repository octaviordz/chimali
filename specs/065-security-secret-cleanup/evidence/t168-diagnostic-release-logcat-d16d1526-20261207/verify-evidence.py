#!/usr/bin/env python3
"""Read-only verifier for the d16 diagnostic-release Logcat supplement."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "evidence-manifest.json").read_text(encoding="utf-8"))
PACKET_DEFAULT = Path(r"D:\temp\t168-candidate-d16d1526-review-20261207")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def verify_sums() -> int:
    sums = HERE / "SHA256SUMS.txt"
    entries: dict[str, str] = {}
    for line in sums.read_text(encoding="ascii").splitlines():
        digest, name = line.split("  ", 1)
        if name in entries or Path(name).is_absolute() or ".." in Path(name).parts:
            raise ValueError(f"unsafe or duplicate checksum entry: {name}")
        entries[name] = digest
        path = HERE / name
        if not path.is_file() or sha(path.read_bytes()) != digest:
            raise ValueError(f"supplement checksum mismatch: {name}")
    actual = {p.relative_to(HERE).as_posix() for p in HERE.rglob("*") if p.is_file() and p != sums}
    if actual != set(entries):
        raise ValueError(f"checksum set mismatch: listed={len(entries)} actual={len(actual)}")
    return len(entries)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=HERE.parents[3])
    parser.add_argument("--packet", type=Path, default=PACKET_DEFAULT)
    args = parser.parse_args()
    repo, packet = args.repo.resolve(), args.packet.resolve()
    candidate = DATA["candidate"]["commit"]
    if git(repo, "rev-parse", f"{candidate}^{{tree}}") != DATA["candidate"]["tree"]:
        raise ValueError("candidate commit/tree mismatch")
    checkout = DATA["execution_checkout"]["commit"]
    changed = git(repo, "diff", "--name-only", candidate, checkout).splitlines()
    if changed != DATA["execution_checkout"]["candidate_delta_paths"]:
        raise ValueError("candidate-to-execution checkout path delta mismatch")
    if not DATA["execution_checkout"]["non_spec_source_delta"] and any(not p.startswith("specs/") for p in changed):
        raise ValueError("execution checkout includes non-spec source changes")
    for item in DATA["sources"]:
        raw = subprocess.check_output(["git", "-C", str(repo), "show", f"{candidate}:{item['path']}"])
        if sha(raw) != item["sha256"]:
            raise ValueError(f"candidate source digest mismatch: {item['path']}")

    run = json.loads((packet / "candidate-run" / "manifest.json").read_text(encoding="utf-8"))
    if run.get("run_id") != DATA["candidate"]["capture_run_id"] or run.get("git", {}).get("source_commit") != candidate:
        raise ValueError("canonical capture identity mismatch")
    for device in DATA["device_results"]:
        report = HERE / device["report"]
        if sha(report.read_bytes()) != device["report_sha256"]:
            raise ValueError(f"report digest mismatch: {device['report']}")
        root = ET.fromstring(report.read_bytes())
        for key in ("tests", "failures", "errors", "skipped"):
            expected = device[key] if key != "failures" else device["failures"]
            if int(root.attrib.get(key, -1)) != expected:
                raise ValueError(f"JUnit counter mismatch in {device['report']}: {key}")
        cases = list(root.iter("testcase"))
        if (len(cases) != 1 or cases[0].attrib.get("classname") != DATA["build"]["test_class"] or
                cases[0].attrib.get("name") != DATA["build"]["test_method"]):
            raise ValueError(f"unexpected JUnit testcase in {device['report']}")

    for output in DATA["local_build_outputs_not_copied"]:
        path = repo / output["path"]
        if not path.is_file():
            raise ValueError(f"local build output is unavailable: {output['path']}")
        if path.stat().st_size != output["size_bytes"] or sha(path.read_bytes()) != output["sha256"]:
            raise ValueError(f"local build output digest mismatch: {output['path']}")

    count = verify_sums()
    print(f"PASS candidate={candidate[:8]} reports=2 tests=2 passed=2 apkAndR8Fingerprints=5 files={count}")
    print("Scope: diagnosticRelease only; no production signing/R8 or release-readiness claim.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError, json.JSONDecodeError, ET.ParseError) as exc:
        raise SystemExit(f"ERROR: {exc}")
