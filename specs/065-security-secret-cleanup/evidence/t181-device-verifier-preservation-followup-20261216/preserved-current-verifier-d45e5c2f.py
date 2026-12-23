#!/usr/bin/env python3
"""Verify the T181 disabled-tracing harness evidence and exact candidate binding."""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


EXPECTED_COMMIT = "217156ca121b3e4453176502ba7ab36fdfa233d7"
EXPECTED_TREE = "f2d27c92e637c0dc9a54c7c5af27572bf7f6f5d2"
SOURCE = "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/util/performance/LowerOverheadControlExplorationDeviceTest.kt"
EXPECTED_BLOB = "5c60dc35a62edc4db22c30ad94e1051ddce0f40a"
EXPECTED_APK = "6deec7dc582014ff0e3f0691ad8a502050bf12af59762ccd64c9bdf5659c1f1c"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def git(repository: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repository), *args], text=True).strip()


def verify_manifest(root: Path) -> int:
    manifest = root / "SHA256SUMS.txt"
    entries: dict[str, str] = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, relative = line.split("  ", 1)
        if relative in entries:
            raise ValueError(f"duplicate manifest path: {relative}")
        entries[relative] = digest.lower()
    actual = {
        path.relative_to(root).as_posix()
        for path in root.rglob("*")
        if path.is_file() and path.name not in {"SHA256SUMS.txt", "verify_packet.py"}
    }
    if set(entries) != actual:
        raise ValueError(f"manifest file-set mismatch: missing={sorted(actual-set(entries))}, extra={sorted(set(entries)-actual)}")
    for relative, expected in entries.items():
        actual_hash = sha256(root / Path(relative))
        if actual_hash != expected:
            raise ValueError(f"hash mismatch: {relative}")
    return len(entries)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True, type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    repo = args.repository.resolve()
    count = verify_manifest(root)

    commit = git(repo, "rev-parse", f"{EXPECTED_COMMIT}^{{commit}}")
    tree = git(repo, "show", "-s", "--format=%T", EXPECTED_COMMIT)
    blob = git(repo, "rev-parse", f"{EXPECTED_COMMIT}:{SOURCE}")
    if (commit, tree, blob) != (EXPECTED_COMMIT, EXPECTED_TREE, EXPECTED_BLOB):
        raise ValueError(f"candidate binding mismatch: commit={commit}, tree={tree}, blob={blob}")
    source_copy = root / "source" / Path(SOURCE).name
    candidate_bytes = subprocess.check_output(["git", "-C", str(repo), "show", f"{EXPECTED_COMMIT}:{SOURCE}"])
    if source_copy.read_bytes() != candidate_bytes:
        raise ValueError("copied source bytes differ from the candidate commit")
    source_text = source_copy.read_text(encoding="utf-8")
    if "assumeTrue(" not in source_text or "Android Q and enabled tracing required" not in source_text:
        raise ValueError("expected assumption guard is absent from copied source")

    apk = root / "apk" / "fido2-androidTest.apk"
    if sha256(apk) != EXPECTED_APK:
        raise ValueError("instrumentation APK digest mismatch")
    raw = (root / "instrumentation-raw.txt").read_text(encoding="utf-8", errors="replace")
    for evidence in ("AssumptionViolatedException", "INSTRUMENTATION_STATUS_CODE: -4", "OK (1 test)"):
        if evidence not in raw:
            raise ValueError(f"raw instrumentation transcript missing: {evidence}")
    compile_log = (root / "compile-output.txt").read_text(encoding="utf-8", errors="replace")
    if "BUILD SUCCESSFUL" not in compile_log:
        raise ValueError("compile log does not show success")
    old_report = (root / "prior-c90-device-report.xml").read_text(encoding="utf-8", errors="replace")
    if "IllegalStateException" not in old_report or "Android Q and enabled tracing required" not in old_report:
        raise ValueError("prior c90 failure report does not show the harness defect")
    zero_report = ET.parse(root / "excluded-gradle-connected-zero-tests.xml").getroot()
    if zero_report.attrib.get("tests") != "0":
        raise ValueError("excluded Gradle attempt is not identified as a zero-test report")
    print(f"PASS: {count} manifest files; exact commit/tree/source, APK and bounded skip evidence verified")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, subprocess.CalledProcessError, ET.ParseError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
