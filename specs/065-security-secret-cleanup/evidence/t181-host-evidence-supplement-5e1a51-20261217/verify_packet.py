#!/usr/bin/env python3
"""Verify candidate, source, build-input and JUnit bindings in this T181 supplement."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

COMMIT = "5e1a51dcc3f596cfb893f6177d5b914079ed129f"
TREE = "74bd66f8195204095968b0484127be29b6643e24"
EXPECTED_IDS = {
    "U-FIDO-CTAP-RESPONSE-BUILDER-OWNER-001",
    "U-FIDO-TEST-CREDENTIAL-ID-BUFFER-CLEANUP-001",
    "U-FIDO-LOG-DIRECTORY-CONTRACT-OWNER-001",
    "U-FIDO-MLDSA-CROSS-ENGINE-RESOURCE-001",
}
EXPECTED_REPORTS = {
    "TEST-com.chimali.fido2.ctap2.Ctap2ProtocolTest.xml",
    "TEST-com.chimali.fido2.testing.TestCredentialIdsOwnershipTest.xml",
    "TEST-com.chimali.fido2.data.crypto.PostQuantumCryptoTest.xml",
    "TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T012WriteContract.xml",
    "TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T013LogBurstAndRotation.xml",
}
EXCLUDED_REPORT = "TEST-com.chimali.fido2.data.database.CredentialAuditSchemaTest.xml"
EXPECTED_BUILD_INPUTS = {
    "settings.gradle.kts",
    "build.gradle.kts",
    "feature/fido2/build.gradle.kts",
    "gradle/gradle-daemon-jvm.properties",
    "gradle/wrapper/gradle-wrapper.properties",
    "gradle/libs.versions.toml",
}


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if result.returncode:
        fail(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_manifest(packet: Path) -> int:
    manifest = packet / "SHA256SUMS.txt"
    seen: set[str] = set()
    for line in manifest.read_text(encoding="utf-8").splitlines():
        fields = line.split(maxsplit=1)
        if len(fields) != 2 or len(fields[0]) != 64:
            fail(f"malformed manifest line: {line!r}")
        expected, name = fields[0].lower(), fields[1].strip()
        if name == "SHA256SUMS.txt" or name in seen:
            fail(f"duplicate/self-referential manifest path: {name}")
        path = (packet / name).resolve()
        if packet.resolve() not in path.parents or not path.is_file() or digest(path) != expected:
            fail(f"missing/outside/hash-mismatched file: {name}")
        seen.add(name)
    actual = {p.relative_to(packet).as_posix() for p in packet.rglob("*") if p.is_file() and p.name != "SHA256SUMS.txt"}
    if actual != seen:
        fail(f"manifest membership mismatch: missing={sorted(actual-seen)} extra={sorted(seen-actual)}")
    return len(seen)


def verify_bound_file(repo: Path, packet: Path, item: dict[str, str], snapshot_root: str) -> None:
    rel = item["repo_path"]
    committed = git(repo, "rev-parse", f"{COMMIT}:{rel}")
    current = git(repo, "hash-object", str(repo / rel))
    if committed != item["git_blob"] or current != committed:
        fail(f"candidate/worktree Git blob mismatch: {rel}")
    snap = packet / snapshot_root / rel
    if not snap.is_file() or digest(snap) != item["sha256"] or snap.read_bytes() != (repo / rel).read_bytes():
        fail(f"snapshot mismatch: {rel}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True, type=Path)
    args = parser.parse_args()
    repo, packet = args.repository.resolve(), Path(__file__).resolve().parent
    manifest_count = verify_manifest(packet)
    if git(repo, "rev-parse", "HEAD") != COMMIT or git(repo, "rev-parse", "HEAD^{tree}") != TREE:
        fail("checkout does not match exact candidate commit/tree")
    binding = json.loads((packet / "candidate-binding.json").read_text(encoding="utf-8"))
    if (binding.get("candidate_commit"), binding.get("candidate_tree")) != (COMMIT, TREE):
        fail("candidate-binding.json mismatch")
    if binding.get("device_run") is not False or binding.get("captured_tests_total") != 45:
        fail("incorrect host-only run scope or captured test total")
    if (binding.get("included_review_tests"), binding.get("excluded_test_count")) != (44, 1):
        fail("included/excluded report accounting mismatch")
    if any(binding.get(k) != 0 for k in ("failures", "errors", "skipped")):
        fail("candidate binding reports nonzero failures/errors/skips")

    sources = json.loads((packet / "source-bindings.json").read_text(encoding="utf-8"))
    if {s["review_item_id"] for s in sources} != EXPECTED_IDS or len(sources) != 9:
        fail("expected four row IDs and nine source/test/implementation bindings")
    source_by_id: dict[str, set[str]] = {}
    for item in sources:
        verify_bound_file(repo, packet, item, "source")
        source_by_id.setdefault(item["review_item_id"], set()).add(item["repo_path"])

    inputs = json.loads((packet / "build-input-bindings.json").read_text(encoding="utf-8"))
    if {x["repo_path"] for x in inputs} != EXPECTED_BUILD_INPUTS:
        fail("unexpected build-input path set")
    for item in inputs:
        verify_bound_file(repo, packet, item, "build-inputs")

    rows = list(csv.DictReader((packet / "t181-row-context-r4.csv").open(encoding="utf-8-sig", newline="")))
    if {r["usage_id"] for r in rows} != EXPECTED_IDS:
        fail("row-context ID set mismatch")

    with (packet / "row-report-crosswalk.csv").open(encoding="utf-8-sig", newline="") as stream:
        crosswalk = list(csv.DictReader(stream))
    if len(crosswalk) != 5 or {r["review_item_id"] for r in crosswalk} != EXPECTED_IDS:
        fail("crosswalk must contain five reports for the four expected rows")
    names: set[str] = set()
    total = failures = errors = skipped = 0
    for row in crosswalk:
        if row["owner_source"] not in source_by_id[row["review_item_id"]] or row["test_source"] not in source_by_id[row["review_item_id"]]:
            fail(f"crosswalk source mismatch: {row['review_item_id']}")
        name = row["report"]
        if name in names or row["report_candidate_commit"] != COMMIT:
            fail(f"duplicate or incorrectly bound report: {name}")
        names.add(name)
        report = packet / "reports" / name
        if not report.is_file() or digest(report) != row["report_sha256"]:
            fail(f"missing/report hash mismatch: {name}")
        root = ET.parse(report).getroot()
        counts = {k: int(root.attrib.get(k, "0")) for k in ("tests", "failures", "errors", "skipped")}
        if any(counts[k] != int(row[k]) for k in counts):
            fail(f"crosswalk counts mismatch: {name}")
        total += counts["tests"]
        failures += counts["failures"]
        errors += counts["errors"]
        skipped += counts["skipped"]
    if names != EXPECTED_REPORTS or (total, failures, errors, skipped) != (44, 0, 0, 0):
        fail(f"report set/totals mismatch: {sorted(names)} {(total, failures, errors, skipped)}")
    with (packet / "excluded-reports.csv").open(encoding="utf-8-sig", newline="") as stream:
        excluded = list(csv.DictReader(stream))
    if len(excluded) != 1 or excluded[0]["report"] != EXCLUDED_REPORT:
        fail("expected one explicitly excluded unrelated report")
    excluded_file = packet / "reports-excluded" / EXCLUDED_REPORT
    if not excluded_file.is_file() or digest(excluded_file) != excluded[0]["sha256"]:
        fail("excluded report missing or hash mismatch")
    excluded_root = ET.parse(excluded_file).getroot()
    if tuple(int(excluded_root.attrib.get(k, "0")) for k in ("tests", "failures", "errors", "skipped")) != (1, 0, 0, 0):
        fail("excluded report has unexpected result counts")
    print(f"PASS: {manifest_count} hashes; exact candidate/tree; 4 T181 row IDs; 9 source and 6 build-input blobs; 44 mapped tests passed; 1 unrelated schema test explicitly excluded; no failures/errors/skips; host-only")


if __name__ == "__main__":
    main()
