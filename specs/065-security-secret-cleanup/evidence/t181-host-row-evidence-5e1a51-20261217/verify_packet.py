#!/usr/bin/env python3
"""Verify exact-candidate source/build/report bindings for the T181 host packet."""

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
    "U-FIDO-CAPTURED-DIAGNOSTICS-HELPER-001",
    "U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001",
    "U-FIDO-PAIRED-HOST-MODEL-001",
    "U-FIDO-SEARCH-CREDENTIALS-USECASE-OWNER-001",
    "U-FIDO-LEGACY-SERVICE-IMPL-OWNER-001",
    "U-FIDO-MAKE-CREDENTIAL-RESULT-OWNER-001",
    "U-FIDO-USER-CONSENT-REPOSITORY-API-001",
    "U-FIDO-RESET-HANDLER-OWNER-001",
}
EXPECTED_REPORTS = {
    "TEST-com.chimali.fido2.ctap2.Ctap2ResetAuthenticatorHandlerTest.xml",
    "TEST-com.chimali.fido2.data.repository.UserConsentRepositoryImplTest.xml",
    "TEST-com.chimali.fido2.domain.model.MakeCredentialResultOwnershipTest.xml",
    "TEST-com.chimali.fido2.domain.model.PairedDeviceModelPrivacyTest.xml",
    "TEST-com.chimali.fido2.domain.service.impl.Fido2ServiceImplCredentialFlowOwnershipTest.xml",
    "TEST-com.chimali.fido2.domain.usecase.SearchCredentialsUseCaseOwnershipTest.xml",
    "TEST-com.chimali.fido2.testing.CapturedDiagnosticsOwnershipTest.xml",
    "TEST-com.chimali.fido2.util.crypto.BouncyCastleLoaderDiagnosticsTest.xml",
}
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
    result = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True, check=False
    )
    if result.returncode:
        fail(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def verify_manifest(packet: Path) -> int:
    manifest = packet / "SHA256SUMS.txt"
    if not manifest.is_file():
        fail("SHA256SUMS.txt is missing")
    seen: set[str] = set()
    for raw in manifest.read_text(encoding="utf-8").splitlines():
        parts = raw.split(maxsplit=1)
        if len(parts) != 2 or len(parts[0]) != 64:
            fail(f"malformed manifest line: {raw!r}")
        expected, name = parts[0].lower(), parts[1].strip()
        if name in seen or name == "SHA256SUMS.txt":
            fail(f"duplicate or self-referential manifest path: {name}")
        seen.add(name)
        path = (packet / name).resolve()
        if packet.resolve() not in path.parents or not path.is_file():
            fail(f"manifest path missing or outside packet: {name}")
        if sha256(path) != expected:
            fail(f"SHA-256 mismatch: {name}")
    actual = {
        p.relative_to(packet).as_posix()
        for p in packet.rglob("*")
        if p.is_file() and p.name != "SHA256SUMS.txt"
    }
    if actual != seen:
        fail(f"manifest membership mismatch: missing={sorted(actual-seen)}, extra={sorted(seen-actual)}")
    return len(seen)


def verify_git_bound_file(repo: Path, commit: str, item: dict[str, str], snapshot_root: str) -> None:
    rel = item["repo_path"]
    committed_blob = git(repo, "rev-parse", f"{commit}:{rel}")
    worktree_blob = git(repo, "hash-object", str(repo / rel))
    if committed_blob != item["git_blob"] or worktree_blob != item["worktree_blob"]:
        fail(f"Git blob identity mismatch for {rel}")
    if worktree_blob != committed_blob or item.get("worktree_matches_candidate_commit", True) not in (True, "true"):
        fail(f"worktree file differs from candidate for {rel}")
    snapshot = Path(__file__).resolve().parent / snapshot_root / rel
    if not snapshot.is_file() or sha256(snapshot) != item["sha256"]:
        fail(f"snapshot SHA mismatch for {rel}")
    if sha256(repo / rel) != item["sha256"] or snapshot.read_bytes() != (repo / rel).read_bytes():
        fail(f"snapshot does not match checked-out candidate file: {rel}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", type=Path, required=True)
    args = parser.parse_args()
    repo = args.repository.resolve()
    packet = Path(__file__).resolve().parent

    manifest_count = verify_manifest(packet)
    head = git(repo, "rev-parse", "HEAD")
    tree = git(repo, "rev-parse", "HEAD^{tree}")
    if head != COMMIT or tree != TREE:
        fail(f"repository identity mismatch: {head} / {tree}")

    candidate = json.loads((packet / "candidate-binding.json").read_text(encoding="utf-8"))
    if candidate.get("candidate_commit") != COMMIT or candidate.get("candidate_tree") != TREE:
        fail("candidate-binding.json identity mismatch")
    if candidate.get("relevant_source_and_build_inputs_match_candidate_commit") is not True:
        fail("candidate binding does not assert source/build identity")
    if candidate.get("host_tests_total") != 18 or any(candidate.get(k) != 0 for k in ("failures", "errors", "skipped")):
        fail("candidate binding test totals are not 18/0/0/0")
    if candidate.get("device_run") is not False:
        fail("packet must remain explicitly host-only")

    sources = json.loads((packet / "source-bindings.json").read_text(encoding="utf-8"))
    ids = {entry["review_item_id"] for entry in sources}
    if ids != EXPECTED_IDS:
        fail(f"source row ID mismatch: {sorted(ids)}")
    if len(sources) != 17:
        fail(f"expected 17 source/test/implementation bindings, found {len(sources)}")
    source_by_id: dict[str, set[str]] = {}
    for entry in sources:
        verify_git_bound_file(repo, COMMIT, entry, "source")
        source_by_id.setdefault(entry["review_item_id"], set()).add(entry["repo_path"])

    inputs = json.loads((packet / "build-input-bindings.json").read_text(encoding="utf-8"))
    if {entry["repo_path"] for entry in inputs} != EXPECTED_BUILD_INPUTS:
        fail("build input path set mismatch")
    for entry in inputs:
        verify_git_bound_file(repo, COMMIT, entry, "build-inputs")

    crosswalk: list[dict[str, str]] = []
    with (packet / "row-report-crosswalk.csv").open(encoding="utf-8-sig", newline="") as stream:
        crosswalk = list(csv.DictReader(stream))
    if len(crosswalk) != 8 or {row["review_item_id"] for row in crosswalk} != EXPECTED_IDS:
        fail("crosswalk must contain exactly one row for each of the eight review IDs")
    report_names: set[str] = set()
    total = failures = errors = skipped = 0
    for row in crosswalk:
        mapped_sources = source_by_id.get(row["review_item_id"], set())
        if row["owner_source"] not in mapped_sources or row["test_source"] not in mapped_sources:
            fail(f"crosswalk source paths do not match source binding: {row['review_item_id']}")
        name = row["report"]
        if name in report_names:
            fail(f"duplicate report mapping: {name}")
        report_names.add(name)
        if row["report_candidate_commit"] != COMMIT:
            fail(f"report not bound to candidate {COMMIT}: {name}")
        report = packet / "reports" / name
        if not report.is_file() or sha256(report) != row["report_sha256"]:
            fail(f"report missing or hash mismatch: {name}")
        root = ET.parse(report).getroot()
        counts = {key: int(root.attrib.get(key, "0")) for key in ("tests", "failures", "errors", "skipped")}
        if any(counts[key] != int(row[key]) for key in counts):
            fail(f"crosswalk counts do not match report: {name}")
        total += counts["tests"]
        failures += counts["failures"]
        errors += counts["errors"]
        skipped += counts["skipped"]
    if report_names != EXPECTED_REPORTS or (total, failures, errors, skipped) != (18, 0, 0, 0):
        fail(f"unexpected report set/totals: {sorted(report_names)}, {(total, failures, errors, skipped)}")
    print(
        f"PASS: {manifest_count} payload hashes; candidate {head[:7]}/{tree[:8]}; "
        f"8 row bindings, 17 source/build blobs, 8 JUnit reports ({total} passed, 0 failed/errors/skips); host-only scope"
    )


if __name__ == "__main__":
    main()
