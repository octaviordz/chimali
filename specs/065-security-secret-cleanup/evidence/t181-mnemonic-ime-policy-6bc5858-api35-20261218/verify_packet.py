#!/usr/bin/env python3
"""Verify hashes and candidate/result bindings for the T181/T207 packet."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def git(repository: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repository), *args],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True, type=Path)
    args = parser.parse_args()
    packet = Path(__file__).resolve().parent
    repository = args.repository.resolve()
    provenance = json.loads((packet / "provenance.json").read_text(encoding="utf-8"))

    manifest_path = packet / "SHA256SUMS.txt"
    if not manifest_path.is_file():
        fail("SHA256SUMS.txt is missing")
    listed: dict[str, str] = {}
    for line_number, line in enumerate(manifest_path.read_text(encoding="utf-8-sig").splitlines(), 1):
        if not line.strip():
            continue
        try:
            digest, name = line.split("  ", 1)
        except ValueError:
            fail(f"malformed manifest line {line_number}")
        relative = PurePosixPath(name)
        if relative.is_absolute() or ".." in relative.parts:
            fail(f"unsafe manifest path: {name}")
        if name in listed:
            fail(f"duplicate manifest path: {name}")
        listed[name] = digest.lower()

    actual = {
        path.relative_to(packet).as_posix()
        for path in packet.rglob("*")
        if path.is_file() and path != manifest_path
    }
    if actual != set(listed):
        fail(f"manifest membership differs; unlisted={sorted(actual - set(listed))}, missing={sorted(set(listed) - actual)}")
    for name, expected in listed.items():
        actual_hash = sha256(packet / Path(*PurePosixPath(name).parts))
        if actual_hash != expected:
            fail(f"SHA-256 mismatch: {name}")

    candidate = provenance["candidate"]
    commit = candidate["commit"]
    if git(repository, "rev-parse", commit) != commit:
        fail("candidate commit is unavailable")
    if git(repository, "rev-parse", f"{commit}^{{tree}}") != candidate["tree"]:
        fail("candidate tree mismatch")
    for source_path, expected_blob in provenance["source_blobs"].items():
        if git(repository, "rev-parse", f"{commit}:{source_path}") != expected_blob:
            fail(f"candidate source blob mismatch: {source_path}")

    report = ET.parse(packet / provenance["host_test"]["report"]).getroot()
    expected_host = provenance["host_test"]
    for attribute, key in (("tests", "tests"), ("failures", "failures"), ("errors", "errors"), ("skipped", "skipped")):
        if int(report.attrib.get(attribute, "-1")) != expected_host[key]:
            fail(f"host JUnit {attribute} mismatch")
    device_output = (packet / provenance["device_test"]["instrumentation_output"]).read_text(encoding="utf-8-sig")
    if "OK (1 test)" not in device_output or "INSTRUMENTATION_CODE: -1" not in device_output:
        fail("instrumentation output does not show a successful single-test run")
    preflight = (packet / provenance["device_test"]["preflight"]).read_text(encoding="utf-8-sig")
    for marker in ("sdk=35", "abi=x86_64", "serial=emulator-5556", "adbServerPort=5038"):
        if marker not in preflight:
            fail(f"device preflight missing {marker}")
    if "Success" not in (packet / "results/package-cleanup.txt").read_text(encoding="utf-8-sig"):
        fail("test package cleanup receipt missing")

    print(f"PASS: {len(listed)} packet files; candidate/tree/source blobs; host 2/2; API 35 device 1/1; cleanup verified")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except subprocess.CalledProcessError as error:
        print(error.stderr or error.stdout, file=sys.stderr)
        raise SystemExit(error.returncode or 1)
