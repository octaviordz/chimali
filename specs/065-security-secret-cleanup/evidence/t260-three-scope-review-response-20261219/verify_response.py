#!/usr/bin/env python3
"""Verify T. A.'s three-scope T260 response and its candidate bindings."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import pathlib
import subprocess
import zipfile


RESPONSE_ZIP_SHA256 = "74b9cb6f94aabe07486c20f007786eaf1169d195aa78f06ccace4d83ee061154"
RESPONSE_MANIFEST_SHA256 = "a4192bd2b433740a8602c144ab84c09b6f9abe550721c8757518707e16375029"
EXPECTED_MANIFEST = {
    "review-note.md": "1ec07797fc483b7f844e6dfc6df9e30f475ea63d5a71263efb512174bb41ec1f",
    "review-response.csv": "2f24506b10a9b9bf05c12685065911b9bbf21c2db5ba6049b39b8901873172ae",
}
PACKETS = {
    "A": (
        "t260-provider-state-isolation-followup-47361726-20261219-r2.zip",
        "b2c7300eb8d279b897840e443168334f8a00719625d80d71eace1475863d7866",
        "e4f8fa415fae4eebca111aed59193e80d42e635d0949ebfd8dcf4e3e12d7b00e",
        14,
    ),
    "B": (
        "t260-provider-state-runtime-47361726-20261219-review.zip",
        "3921c1ad9ee014816ab323cb7a9bfb7d6dd6effd17255186555537fdab476f99",
        "7c1ba49b0ddcb10405e5180ffb526ddd21d2dc4d46989b69920e2a7b4acf695d",
        19,
    ),
    "C": (
        "t260-dex-offline-verification-followup-20261219.zip",
        "e1a61c5200e3a09a1ab09b954b301604b8d6b373d6ae40fc3cf6cb325c006d55",
        "4fcf1e7afc08dbbdb8aeeb4fa6479c7eacffc52bb188b3167648ccf35df1dbc3",
        10,
    ),
}
EXPECTED_ROWS = {
    "A source, isolation and compile": (
        "47361726af5c5f3a8b5e62345230e51420bfe098",
        "57ba68760cbef5b95a8e397f9f53db5f11d2ff02",
        "Accepted with limitations",
    ),
    "B local-key release runtime": (
        "47361726af5c5f3a8b5e62345230e51420bfe098",
        "57ba68760cbef5b95a8e397f9f53db5f11d2ff02",
        "Accepted with limitations",
    ),
    "C DEX discrepancy and telemetry": (
        "6bc58586fa92ef65ca798495268f2421deab24a5",
        "eee83212ac76b1727cfa003a169216c8b679cfe0",
        "Unresolved",
    ),
}
EXPECTED_HEADERS = [
    "scope", "candidate_commit", "candidate_tree", "reviewer", "role", "date",
    "independence", "disposition", "rationale", "limitations", "evidence", "followup",
]


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def verify_archive_manifest(path: pathlib.Path, expected_sha: str, expected_count: int) -> None:
    require(path.is_file(), f"missing packet {path}")
    content = path.read_bytes()
    require(sha256(content) == expected_sha, f"outer packet SHA-256 mismatch: {path.name}")
    with zipfile.ZipFile(path) as archive:
        require(archive.testzip() is None, f"ZIP CRC failure: {path.name}")
        manifests = [n for n in archive.namelist() if pathlib.PurePosixPath(n).name.lower() == "sha256sums.txt"]
        require(len(manifests) == 1, f"expected one embedded manifest in {path.name}")
        seen = 0
        for line in archive.read(manifests[0]).decode("utf-8-sig").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            digest, member = line.split(None, 1)
            member = member.strip().lstrip("* ").replace("\\", "/")
            if member not in archive.namelist():
                member = str(pathlib.PurePosixPath(manifests[0]).parent / member)
            require(member in archive.namelist(), f"manifest member missing: {member}")
            require(sha256(archive.read(member)).lower() == digest.lower(), f"manifest digest mismatch: {member}")
            seen += 1
        require(seen == expected_count, f"expected {expected_count} manifest entries in {path.name}, got {seen}")


def verify_nested_archive(data: bytes, label: str) -> None:
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        require(archive.testzip() is None, f"nested ZIP CRC failure: {label}")
        manifests = [n for n in archive.namelist() if pathlib.PurePosixPath(n).name.lower() == "sha256sums.txt"]
        require(len(manifests) == 1, f"nested manifest missing/ambiguous: {label}")
        for line in archive.read(manifests[0]).decode("utf-8-sig").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            digest, member = line.split(None, 1)
            member = member.strip().lstrip("* ").replace("\\", "/")
            if member not in archive.namelist():
                member = str(pathlib.PurePosixPath(manifests[0]).parent / member)
            require(member in archive.namelist(), f"nested manifest member missing: {label}/{member}")
            require(sha256(archive.read(member)).lower() == digest.lower(), f"nested manifest digest mismatch: {label}/{member}")


def git(repo: pathlib.Path, *args: str) -> str:
    result = subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True)
    return result.stdout.strip()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True, type=pathlib.Path)
    parser.add_argument("--candidate-repository", type=pathlib.Path)
    args = parser.parse_args()
    repo = args.repository.resolve()
    candidate_repo = (args.candidate_repository or args.repository).resolve()
    here = pathlib.Path(__file__).resolve().parent

    response_zip = here / "incoming-TA-response.zip"
    require(sha256(response_zip.read_bytes()) == RESPONSE_ZIP_SHA256, "response ZIP SHA-256 mismatch")
    manifest_path = here / "incoming-SHA256SUMS.txt"
    manifest_bytes = manifest_path.read_bytes()
    require(sha256(manifest_bytes) == RESPONSE_MANIFEST_SHA256, "reviewer manifest SHA-256 mismatch")
    manifest_rows = {}
    for line in manifest_bytes.decode("utf-8-sig").splitlines():
        digest, name = line.split(None, 1)
        manifest_rows[name.strip().lstrip("* ")] = digest.lower()
    require(manifest_rows == EXPECTED_MANIFEST, "reviewer manifest entries differ from the supplied response")
    with zipfile.ZipFile(response_zip) as archive:
        require(archive.testzip() is None, "response ZIP CRC failure")
        require(set(archive.namelist()) == {"review-note.md", "review-response.csv", "SHA256SUMS.txt"}, "unexpected response ZIP members")
        require(archive.read("SHA256SUMS.txt") == manifest_bytes, "manifest differs from archived copy")
        for name, digest in EXPECTED_MANIFEST.items():
            data = (here / name).read_bytes()
            require(sha256(data) == digest, f"response payload hash mismatch: {name}")
            require(archive.read(name) == data, f"extracted payload differs from archived copy: {name}")

    with (here / "review-response.csv").open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        require(reader.fieldnames == EXPECTED_HEADERS, "response CSV column order/schema mismatch")
        rows = list(reader)
    require(len(rows) == len(EXPECTED_ROWS), "response row count mismatch")
    require({row["scope"] for row in rows} == set(EXPECTED_ROWS), "response scopes missing/extra")
    for row in rows:
        commit, tree, disposition = EXPECTED_ROWS[row["scope"]]
        require((row["candidate_commit"], row["candidate_tree"], row["disposition"]) == (commit, tree, disposition), f"candidate/disposition mismatch: {row['scope']}")
        require(row["reviewer"] == "T. A." and row["role"] == "AI security reviewer", f"reviewer identity mismatch: {row['scope']}")
        require("did not author" in row["independence"].lower() and "owner" in row["independence"].lower(), f"independence/conflicts disclosure absent: {row['scope']}")

    for label, (filename, packet_sha, manifest_sha, entries) in PACKETS.items():
        packet = repo / "specs" / "065-security-secret-cleanup" / "evidence" / filename
        verify_archive_manifest(packet, packet_sha, entries)
        require(sha256(packet.read_bytes()) == packet_sha, f"packet hash mismatch: {label}")
        if label == "A":
            with zipfile.ZipFile(packet) as archive:
                for nested_name in ("prior-runtime-cdddfe92.zip", "superseded-r1-packet.zip"):
                    verify_nested_archive(archive.read(nested_name), nested_name)

    candidate_a = EXPECTED_ROWS["A source, isolation and compile"][0]
    candidate_c = EXPECTED_ROWS["C DEX discrepancy and telemetry"][0]
    require(git(candidate_repo, "show", "-s", "--format=%T", candidate_a) == EXPECTED_ROWS["A source, isolation and compile"][1], "candidate A/B tree mismatch")
    require(git(candidate_repo, "show", "-s", "--format=%P", candidate_a) == "cdddfe926577fe0027f9d8242f6049f04d7947cb", "candidate A/B parent mismatch")
    test_blob = git(candidate_repo, "rev-parse", f"{candidate_a}:app/src/androidTest/kotlin/com/chimali/ProductionProviderRegistrationTest.kt")
    require(test_blob == "3e091f89c1146db1f7d517bf872f66067294280e", "candidate A/B test source blob mismatch")
    require(git(candidate_repo, "show", "-s", "--format=%T", candidate_c) == EXPECTED_ROWS["C DEX discrepancy and telemetry"][1], "candidate C tree mismatch")
    c_parent = git(candidate_repo, "show", "-s", "--format=%P", candidate_c)

    dex_packet = repo / "specs" / "065-security-secret-cleanup" / "evidence" / "t260-dex-offline-verification-followup-20261219.zip"
    original_dex_packet = repo / "specs" / "065-security-secret-cleanup" / "evidence" / "t181-production-r8-evidence-6bc58586-r2-20261219.zip"
    with zipfile.ZipFile(dex_packet) as supplement, zipfile.ZipFile(original_dex_packet) as original:
        report = json.loads(supplement.read("offline-verification-report.json"))
        require(report["archive_sha256"] == sha256(original_dex_packet.read_bytes()), "DEX report names different original R8 packet")
        for entry in report["dex_files"]:
            member = entry["member"]
            require(member in original.namelist(), f"original DEX member missing: {member}")
            require(sha256(original.read(member)) == entry["sha256"], f"supplement DEX hash differs from original: {member}")
        require(report["all_dex_direct_android_log_invocation_count"] == 26, "supplemented all-DEX count changed")
        require(report["configured_provider_direct_android_log_invocation_count"] == 0, "configured-provider subset count changed")
        require(sum(entry["target_provider_class_count"] for entry in report["dex_files"]) == 17, "configured provider/service descriptor count changed")

    runtime_packet = repo / "specs" / "065-security-secret-cleanup" / "evidence" / PACKETS["B"][0]
    with zipfile.ZipFile(runtime_packet) as archive:
        runtime = json.loads(archive.read("runtime-results.json"))
        candidate = runtime["candidate"]
        require(candidate["commit"] == candidate_a and candidate["tree"] == EXPECTED_ROWS["A source, isolation and compile"][1], "runtime JSON candidate binding mismatch")
        require(candidate["parent"] == "cdddfe926577fe0027f9d8242f6049f04d7947cb" and candidate["instrumentation_source_blob"] == test_blob, "runtime JSON parent/source binding mismatch")
        execution = runtime["execution"]
        require((execution["host_exit_code"], execution["passed"], execution["failed"], execution["skipped"]) == (0, 4, 0, 0), "runtime JSON test tally mismatch")
        require(runtime["provider_marker"]["branch"] == "synthetic-sentinel:target-provider-preinstalled", "runtime provider branch mismatch")
        require(runtime["build"]["signer"]["publisher_identity"] is False and runtime["build"]["r8_task_observation"] == "minifyReleaseWithR8 reported UP-TO-DATE", "runtime signing/R8 boundary mismatch")
        runner = archive.read("am-instrument-output-r2.txt").decode("utf-8-sig", errors="replace")
        require("OK (4 tests)" in runner and "HOST_EXIT_CODE=0" in runner, "raw runner success summary missing")
        for name in ("productionLoaderReplacesExistingProviderAndSupportsNameBasedMlDsa", "incompleteSnapshotDoesNotMutateRegistryAndReleasesItsLock", "restorationFailureRemainsVisibleAndReleasesItsLock", "unknownSnapshotCleanupDoesNotChangeRegistryAndReleasesItsLock"):
            require(f"INSTRUMENTATION_STATUS: test={name}" in runner and runner.count(f"INSTRUMENTATION_STATUS: test={name}") >= 2, f"raw runner case incomplete: {name}")

    apk_hashes = {
        "app/build/outputs/apk/release/app-release.apk": "26add8d76a571964e04036585aabec8df6093446d0f554c4af946ffb62f8ee64",
        "app/build/outputs/apk/androidTest/release/app-release-androidTest.apk": "0d0cbeb47148d8c2232dd926ae574d97226daf4d88ce6230cff351db739d3f31",
    }
    for relative, expected in apk_hashes.items():
        apk = candidate_repo / relative
        require(apk.is_file() and sha256(apk.read_bytes()) == expected, f"local build APK missing/hash mismatch: {relative}")

    print(f"PASS: response ZIP/CRC, response manifest/payloads, 3 exact review rows, reviewer declarations, all packet manifests/CRCs and nested archives, candidate identities (C parent {c_parent}), DEX input hashes/counts, raw 4/4 runner result, runtime limits and local APK hashes")


if __name__ == "__main__":
    main()
