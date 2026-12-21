#!/usr/bin/env python3
"""Read-only T206 verification of the T.A. T260 follow-up response."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import subprocess
import zipfile
from pathlib import Path


EXPECTED_REVIEW_ZIP = "2d17c709d76a983cf4d7377562eacfe1874322f2013f8d6e53e8a233ee69f00c"
EXPECTED_REVIEW_MANIFEST = "efe8977cb21eeef55c21530c12951325ebf7a3381b694a6c2d5b4b9757e46915"
EXPECTED_SUPPLEMENT_ZIP = "e1a61c5200e3a09a1ab09b954b301604b8d6b373d6ae40fc3cf6cb325c006d55"
EXPECTED_ORIGINAL_ZIP = "ba75ca7335c8c13ae4b338a38fdcdfc84a18c0566eb8b9938628f0a37aab4c7a"
EXPECTED_MAPPING = "7473107b33980b51f98dba04219bdf364edb31850a1c35ad1eb0108151ffb193"
CANDIDATE = "6bc58586fa92ef65ca798495268f2421deab24a5"
TREE = "eee83212ac76b1727cfa003a169216c8b679cfe0"
SOURCE_BLOBS = {
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt":
        "987f0cdcc0863c0f9cfdd3a028886d8131b6311b",
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/Fido2Initializer.kt":
        "7f9e28fc1df5cc335c1dc16f28a68e46ffc54c8f",
    "core/common/src/androidMain/kotlin/com/chimali/core/common/BuildVariant.kt":
        "431e6d892002809f83e3c3e9f27dc20b5b283338",
}
EXPECTED_SCOPES = {
    "Custom parser",
    "All-DEX reconciliation",
    "Provider/service subset",
    "Telemetry attribution and payload",
    "Controlled verification proposal",
}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify_manifest(archive: zipfile.ZipFile, manifest_name: str) -> int:
    raw = archive.read(manifest_name)
    entries = 0
    for line in raw.decode("utf-8-sig").splitlines():
        if not line.strip():
            continue
        expected, name = line.split("  ", 1)
        if digest(archive.read(name)) != expected.lower():
            raise ValueError(f"manifest hash mismatch: {name}")
        entries += 1
    return entries


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def main() -> None:
    evidence = Path(__file__).resolve().parents[0]
    root = Path(__file__).resolve().parents[4]
    response_path = evidence / "reviewer-response.zip"
    response_bytes = response_path.read_bytes()
    if digest(response_bytes) != EXPECTED_REVIEW_ZIP:
        raise ValueError("reviewer response ZIP digest mismatch")
    with zipfile.ZipFile(response_path) as response:
        if response.testzip() is not None:
            raise ValueError("reviewer response ZIP CRC failure")
        if digest(response.read("SHA256SUMS.txt")) != EXPECTED_REVIEW_MANIFEST:
            raise ValueError("reviewer response manifest digest mismatch")
        if verify_manifest(response, "SHA256SUMS.txt") != 2:
            raise ValueError("unexpected reviewer response manifest entry count")
        csv_text = response.read("decisions.csv").decode("utf-8-sig")
        rows = list(csv.DictReader(io.StringIO(csv_text)))
        if len(rows) != 5 or {row["scope"] for row in rows} != EXPECTED_SCOPES:
            raise ValueError("review scope IDs do not match the five requested decisions")
        for row in rows:
            if row["candidate_commit"] != CANDIDATE or row["candidate_tree"] != TREE:
                raise ValueError(f"candidate binding mismatch in {row['scope']}")
            if row["reviewer"] != "T. A." or row["review_date"] != "2026-12-19":
                raise ValueError(f"reviewer/date mismatch in {row['scope']}")

    if git(root, "rev-parse", f"{CANDIDATE}^{{tree}}") != TREE:
        raise ValueError("candidate tree mismatch")
    for path, expected in SOURCE_BLOBS.items():
        if git(root, "rev-parse", f"{CANDIDATE}:{path}") != expected:
            raise ValueError(f"candidate source blob mismatch: {path}")

    mapping = root / "app/build/intermediates/mapping/release/minifyReleaseWithR8/mapping.txt"
    if digest(mapping.read_bytes()) != EXPECTED_MAPPING:
        raise ValueError("full R8 mapping digest mismatch")

    supplement = root / "specs/065-security-secret-cleanup/evidence/t260-dex-offline-verification-followup-20261219.zip"
    if digest(supplement.read_bytes()) != EXPECTED_SUPPLEMENT_ZIP:
        raise ValueError("supplement ZIP digest mismatch")
    with zipfile.ZipFile(supplement) as packet:
        if packet.testzip() is not None or verify_manifest(packet, "SHA256SUMS.txt") != 10:
            raise ValueError("supplement ZIP CRC/manifest failure")
        scan = json.loads(packet.read("offline-verification-report.json"))

    original = root / "specs/065-security-secret-cleanup/evidence/t181-production-r8-evidence-6bc58586-r2-20261219.zip"
    if digest(original.read_bytes()) != EXPECTED_ORIGINAL_ZIP:
        raise ValueError("original R8 packet digest mismatch")
    with zipfile.ZipFile(original) as packet:
        if packet.testzip() is not None or verify_manifest(packet, "SHA256SUMS.txt") != 15:
            raise ValueError("original R8 packet CRC/manifest failure")
        for dex in scan["dex_files"]:
            if digest(packet.read(dex["member"])) != dex["sha256"]:
                raise ValueError(f"DEX hash mismatch: {dex['member']}")

    print("PASS reviewer ZIP SHA-256, CRC, 2-entry payload manifest, 5 scoped decisions")
    print("PASS exact candidate/tree, reviewer/date fields and 3 cited source Git blobs")
    print("PASS full R8 mapping SHA-256")
    print("PASS supplemental ZIP/CRC/10-entry manifest and original R8 ZIP/CRC/15-entry manifest")
    print("PASS three original DEX hashes against supplemental report")
    print("NOTE source response folder did not include the claimed separate .zip.sha256 sidecar")
    print("NOTE reviewer did not execute parser, tests, DEX verifier or controlled verification")


if __name__ == "__main__":
    main()
