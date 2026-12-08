#!/usr/bin/env python3
"""Verify exact-candidate physical API 29 local-profile instrumentation evidence."""
from __future__ import annotations

import csv
import hashlib
import json
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
EVIDENCE = HERE.parent
PACKET = EVIDENCE / "t168-candidate-d441834-20261208"
RESPONSE = EVIDENCE / "t168-independent-review-response-d441834-20261208"
COMMIT = "d44183459dc63d8c4cd18a3cccf344f592f0bcea"
TREE = "0b677241f27a84057192422cd27ea73495840807"
RUN = "d2175280-e3fd-4a37-af7d-72d67084169b"
SUITE = "com.chimali.fido2.data.crypto.LocalProfileLifecycleTest"
SOURCE = "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProvider.kt"
TEST_SOURCE = "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/LocalProfileLifecycleTest.kt"
METHODS = {
    "foregroundOwnerCanEndWhileAuthenticatorOwnerKeepsWalletSessionAlive",
    "replacingEncryptedWalletFencesAdmittedAndroidProviderOwner",
    "androidProvidersGenerateAndVerifyAllSupportedCredentialSignatures",
    "encryptedProjectionReplacementRollsBackEarlierDeletionWhenInsertFails",
    "severeMemoryTrimLevelsFenceWalletOwnersAndPermitEncryptedReconstruction",
    "emptyEncryptedRecoveryStoreInitializesAndReconstructsTheSameWalletAndDatabase",
    "generationFenceDiscardsSynchronousP256DerivationResult",
}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=EVIDENCE.parents[2], capture_output=True, check=True).stdout.decode().strip()


def main() -> int:
    sum_path = HERE / "SHA256SUMS.txt"
    entries = {}
    for line in sum_path.read_text(encoding="utf-8").splitlines():
        if len(line) < 67 or line[64:66] != "  ":
            raise ValueError("malformed supplement checksum entry")
        entries[line[66:]] = line[:64]
    required = {"device.txt", "gradle-output.txt", "README.md", "TEST-Mi-A2-10.xml", "verify-local-profile.py"}
    if set(entries) != required:
        raise ValueError("supplement checksum inventory differs from expected files")
    for rel, expected in entries.items():
        file = (HERE / rel).resolve()
        if HERE.resolve() not in file.parents or sha(file.read_bytes()) != expected:
            raise ValueError(f"supplement checksum mismatch: {rel}")

    if git("rev-parse", COMMIT) != COMMIT or git("rev-parse", "--verify", f"{COMMIT}^{{tree}}") != TREE:
        raise ValueError("candidate commit/tree mismatch")
    packet = json.loads((PACKET / "review-packet-summary.json").read_text(encoding="utf-8"))
    if (packet.get("candidate_commit"), packet.get("candidate_tree"), packet.get("capture_run_id")) != (COMMIT, TREE, RUN):
        raise ValueError("candidate packet/capture identity mismatch")
    row = next(
        (item for item in csv.DictReader((RESPONSE / "t168-independent-review-response-completed.csv").open(newline="", encoding="utf-8-sig"))
         if item["usage_id"] == "U-FIDO-LOCAL-PROFILE-DB-TEST-001"),
        None,
    )
    if row is None or row["reviewer_disposition"] != "Unresolved" or row["matching_suite_count"] != "0":
        raise ValueError("reviewer-owned row changed; reassess before recording this supplement")
    if row["candidate_source_path"].replace("\\", "/") != TEST_SOURCE:
        raise ValueError("reviewer source path mismatch")
    for path, expected in (
        (SOURCE, "987ee0baa4ff9d2ade6285dd6e4152507bae1835ee55e0e3221fd72d4434f57e"),
        (TEST_SOURCE, "ac1f24a30d948f914323f8675dfa7e77ad14f9b249ec7cfcfa6e96f6f0e10e8b"),
    ):
        blob = subprocess.run(["git", "show", f"{COMMIT}:{path}"], cwd=EVIDENCE.parents[2], capture_output=True, check=True).stdout
        if sha(blob) != expected:
            raise ValueError(f"candidate source hash mismatch: {path}")
    if row["candidate_source_sha256"] != "ac1f24a30d948f914323f8675dfa7e77ad14f9b249ec7cfcfa6e96f6f0e10e8b":
        raise ValueError("review row does not bind the exact test source")

    device = (HERE / "device.txt").read_text(encoding="utf-8-sig")
    for marker in ("Xiaomi Mi A2", "Android release: 10", "API level: 29", "jasmine_sprout", "2ac6876"):
        if marker not in device:
            raise ValueError(f"device identity marker missing: {marker}")
    xml = ET.parse(HERE / "TEST-Mi-A2-10.xml").getroot()
    if tuple(xml.get(key) for key in ("tests", "failures", "errors", "skipped")) != ("7", "0", "0", "0"):
        raise ValueError("JUnit aggregate is not 7/0/0/0")
    suites = xml.findall("testsuite")
    if len(suites) != 1 or suites[0].get("name") != SUITE:
        raise ValueError("unexpected JUnit suite")
    cases = suites[0].findall("testcase")
    names = {case.get("name") for case in cases}
    if len(cases) != 7 or names != METHODS:
        raise ValueError("JUnit testcase set differs from expected seven cases")
    if any(case.find(tag) is not None for case in cases for tag in ("failure", "error", "skipped")):
        raise ValueError("JUnit includes a non-passing testcase")
    output = (HERE / "gradle-output.txt").read_text(encoding="utf-8-sig", errors="replace")
    if "Running tests on devices: Mi A2 - 10" not in output or "BUILD SUCCESSFUL" not in output:
        raise ValueError("captured Gradle output does not bind successful Mi A2 run")
    print(f"Verified d441834 physical API 29 supplement: {SUITE}, 7 tests passed on Xiaomi Mi A2; candidate response remains unchanged.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:  # noqa: BLE001
        print(f"local-profile verifier failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
