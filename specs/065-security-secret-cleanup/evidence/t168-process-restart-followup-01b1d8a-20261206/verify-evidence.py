#!/usr/bin/env python3
"""Verify candidate binding and results for the T168 app restart supplement."""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
MANIFEST = ROOT / "evidence-manifest.json"
SUMS = ROOT / "SHA256SUMS.txt"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(*args: str) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout.strip()


def main() -> None:
    if not SUMS.is_file():
        fail("checksum index is missing")
    listed: set[str] = set()
    for line in SUMS.read_text(encoding="utf-8").splitlines():
        parts = line.split(None, 1)
        if len(parts) != 2 or len(parts[0]) != 64:
            fail("malformed checksum entry")
        expected, name = parts[0].lower(), parts[1].strip().lstrip("*")
        if pathlib.PurePath(name).name != name or name == SUMS.name or name in listed:
            fail(f"unsafe or duplicate checksum entry: {name}")
        listed.add(name)
        path = ROOT / name
        if not path.is_file() or sha256(path.read_bytes()) != expected:
            fail(f"checksum mismatch: {name}")
    expected_files = {p.name for p in ROOT.iterdir() if p.is_file() and p.name != SUMS.name}
    if listed != expected_files:
        fail("checksum index does not cover exactly the evidence files")

    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if data.get("schema") != "chimali.t168.production-app-process-restart-supplement.v1":
        fail("schema mismatch")
    candidate = data["candidate"]
    commit = candidate["commit"]
    if git("rev-parse", f"{commit}^{{tree}}") != candidate["tree"]:
        fail("candidate tree identity mismatch")
    checkout = data["executionCheckout"]["commit"]
    changed = git("diff", "--name-only", commit, checkout).splitlines()
    if len(changed) != data["executionCheckout"]["changedPathCountFromCandidate"]:
        fail("checkout changed-path count mismatch")
    if any(not path.startswith("specs/") for path in changed):
        fail("checkout differs from candidate outside specs/")
    if data["executionCheckout"]["changedNonSpecPathCountFromCandidate"] != 0:
        fail("manifest claims nonzero non-spec paths")

    for source in data["sourceBindings"]:
        content = subprocess.run(
            ["git", "show", f"{commit}:{source['path']}"],
            check=True,
            capture_output=True,
        ).stdout
        if sha256(content) != source["sha256"]:
            fail(f"candidate source digest mismatch: {source['path']}")

    run = data["run"]
    transcript = ROOT / run["transcript"]
    raw = transcript.read_bytes()
    if sha256(raw) != run["transcriptSha256"]:
        fail("transcript digest mismatch")
    output = raw.decode("utf-8-sig", errors="replace")
    if output.count("OK (1 test)") != 2:
        fail("expected two successful one-test instrumentation phases")
    if output.count("com.chimali.ProductionAppProcessRestartTest:.") < 2:
        fail("test class output is missing from one or both phases")
    if "Production app-process recovery passed with a synthetic P-256 credential." not in output:
        fail("runner success summary is missing")
    if run.get("exitCode") != 0 or run["phases"] != [
        {"method": "registerSyntheticCredentialInProductionAppProcess", "tests": 1, "passed": 1, "failures": 0, "errors": 0},
        {"method": "recoverAndSignInFreshProductionAppProcess", "tests": 1, "passed": 1, "failures": 0, "errors": 0},
    ]:
        fail("phase result summary mismatch")
    if not all(data["cleanup"].values()):
        fail("package cleanup was not recorded as successful")
    cleanup_path = ROOT / data["cleanup"]["observation"]
    cleanup_bytes = cleanup_path.read_bytes()
    if sha256(cleanup_bytes) != data["cleanup"]["observationSha256"]:
        fail("package cleanup observation digest mismatch")
    cleanup_text = cleanup_bytes.decode("utf-8-sig", errors="replace")
    if cleanup_text.count("exit=0") != 2 or cleanup_text.count("output=<empty>") != 2:
        fail("both disposable app packages were not observed absent")

    repo_root = pathlib.Path(git("rev-parse", "--show-toplevel"))
    for apk in data.get("builtApksNotCopied", []):
        local_apk = repo_root / apk["path"]
        if local_apk.is_file() and (
            local_apk.stat().st_size != apk["sizeBytes"] or sha256(local_apk.read_bytes()) != apk["sha256"]
        ):
            fail(f"local APK differs from recorded build: {apk['path']}")

    print(
        f"candidate={commit} tree={candidate['tree']} device={data['device']['serial']} "
        "phases=2 tests=2 passed=2 failures=0 errors=0"
    )


if __name__ == "__main__":
    main()
