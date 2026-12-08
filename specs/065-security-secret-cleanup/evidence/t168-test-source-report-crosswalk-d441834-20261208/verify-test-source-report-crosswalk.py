#!/usr/bin/env python3
"""Verify source/test-report attribution for exact T168 candidate d441834."""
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
REPO = EVIDENCE.parents[2]
PACKET = EVIDENCE / "t168-candidate-d441834-20261208"
RESPONSE = EVIDENCE / "t168-independent-review-response-d441834-20261208"
COMMIT = "d44183459dc63d8c4cd18a3cccf344f592f0bcea"
TREE = "0b677241f27a84057192422cd27ea73495840807"
RUN = "d2175280-e3fd-4a37-af7d-72d67084169b"
FIDO2_REPORT = pathlib.Path(
    "candidate-run/reports/tests/feature/fido2/build/outputs/androidTest-results/connected/"
    "androidMain/TEST-t168_api35_4e902fa(AVD) - 15.xml"
)
APP_REPORT = pathlib.Path(
    "candidate-run/reports/tests/app/build/outputs/androidTest-results/connected/"
    "shrunkDebug/TEST-t168_api35_4e902fa(AVD) - 15.xml"
)
ROWS = {
    "U-FIDO-LOCAL-PROFILE-DB-TEST-001": (
        "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/LocalProfileLifecycleTest.kt",
        "com.chimali.fido2.data.crypto.LocalProfileLifecycleTest",
        FIDO2_REPORT,
        {
            "foregroundOwnerCanEndWhileAuthenticatorOwnerKeepsWalletSessionAlive",
            "replacingEncryptedWalletFencesAdmittedAndroidProviderOwner",
            "androidProvidersGenerateAndVerifyAllSupportedCredentialSignatures",
            "encryptedProjectionReplacementRollsBackEarlierDeletionWhenInsertFails",
            "severeMemoryTrimLevelsFenceWalletOwnersAndPermitEncryptedReconstruction",
            "emptyEncryptedRecoveryStoreInitializesAndReconstructsTheSameWalletAndDatabase",
            "generationFenceDiscardsSynchronousP256DerivationResult",
        },
    ),
    "U-SEC065-FIDO-013-PAIRED-LIFECYCLE-TEST": (
        "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/presentation/ui/PairedDevicesSectionLifecycleTest.kt",
        "com.chimali.fido2.presentation.ui.PairedDevicesSectionLifecycleTest",
        FIDO2_REPORT,
        {"stoppingScreenCancelsRemovalSnackbarAndRestoresDevice"},
    ),
    "U-SEC065-FIDO-013-STATE-LIFECYCLE-TEST": (
        "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/presentation/ui/LifecycleClearedStateTest.kt",
        "com.chimali.fido2.presentation.ui.LifecycleClearedStateTest",
        FIDO2_REPORT,
        {"stopsDisplayingAndReleasesLastStateValueWhenLifecycleStops"},
    ),
    "U-SEC065-FIDO-015-LIFECYCLE-STATE-TEST": (
        "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/presentation/ui/LifecycleClearedStateTest.kt",
        "com.chimali.fido2.presentation.ui.LifecycleClearedStateTest",
        FIDO2_REPORT,
        {"stopsDisplayingAndReleasesLastStateValueWhenLifecycleStops"},
    ),
    "U-SEC065-FIDO-024-EDIT-SCREEN-TEST": (
        "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/presentation/ui/EditPairedDeviceScreenLifecycleTest.kt",
        "com.chimali.fido2.presentation.ui.EditPairedDeviceScreenLifecycleTest",
        FIDO2_REPORT,
        {"clearsUnsubmittedAliasDraftWhenStoppedAndRestoresPersistedAliasOnResume"},
    ),
    "U-APP-SHELL-OVERLAY-TEST-001": (
        "app/src/androidTest/kotlin/com/chimali/navigation/AppShellWithOverlayTest.kt",
        "com.chimali.navigation.AppShellWithOverlayTest",
        APP_REPORT,
        {
            "ceremonyRequestDismissesSettingsWithoutDisposingMainShell",
            "systemBackClosesSettingsAndRestoresPendingCeremonyPrompt",
        },
    ),
    "U-FIDO-AUTH-PROMPT-TEST-OWNER-001": (
        "feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/ui/AuthenticationPromptScreenTest.kt",
        "com.chimali.fido2.presentation.ui.AuthenticationPromptScreenTest",
        FIDO2_REPORT,
        {
            "awaitingBiometric_showsVerifyingIdentity",
            "awaitingUserConsent_displaysRpIdAndConfirmButton",
            "processingState_showsProgressIndicator",
            "awaitingUserConsent_showsMultiplePasskeysHint",
            "successState_showsSignedInMessage",
            "errorState_showsErrorMessageAndRetryButton",
            "nonRetryableError_hidesRetryButton",
        },
    ),
}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(*args: str) -> str:
    proc = subprocess.run(["git", *args], cwd=REPO, capture_output=True, check=True)
    return proc.stdout.decode().strip()


def main() -> int:
    if git("rev-parse", COMMIT) != COMMIT or git("rev-parse", "--verify", f"{COMMIT}^{{tree}}") != TREE:
        raise ValueError("sealed candidate commit/tree is unavailable or mismatched")

    packet = json.loads((PACKET / "review-packet-summary.json").read_text(encoding="utf-8"))
    if packet.get("candidate_commit") != COMMIT or packet.get("candidate_tree") != TREE:
        raise ValueError("candidate packet identity mismatch")
    if packet.get("capture_run_id") != RUN:
        raise ValueError("candidate capture run mismatch")

    sums = {}
    for line in (PACKET / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        if len(line) >= 67 and line[64:66] == "  ":
            sums[line[66:]] = line[:64]
    manifest = json.loads((PACKET / "candidate-run/manifest.json").read_text(encoding="utf-8"))
    suite_names = {entry.get("suite_name") for entry in manifest.get("suites", [])}

    report_specs = {
        FIDO2_REPORT: ("50409131f10a9691569d346db1c7c9ff7044860af7c850ec08a3f5d8e812b9e7", ("89", "0", "0", "0")),
        APP_REPORT: ("1b0d05c38c5f43bb5201c23777564befd04d758818c09fa1f73242408cae142f", ("25", "0", "0", "5")),
    }
    report_roots = {}
    for rel_path, (expected_sha, expected_counts) in report_specs.items():
        report_path = PACKET / rel_path
        report_sha = digest(report_path.read_bytes())
        if report_sha != expected_sha or sums.get(rel_path.as_posix()) != report_sha:
            raise ValueError(f"JUnit report digest or sealed manifest mismatch: {rel_path}")
        root = ET.parse(report_path).getroot()
        counts = (root.get("tests"), root.get("failures"), root.get("errors"), root.get("skipped"))
        if counts != expected_counts:
            raise ValueError(f"JUnit aggregate changed for {rel_path}: {counts}")
        report_roots[rel_path] = {suite.get("name"): suite for suite in root.findall("testsuite")}

    rows = {
        row["usage_id"]: row
        for row in csv.DictReader(
            (RESPONSE / "t168-independent-review-response-completed.csv").open(
                newline="", encoding="utf-8-sig"
            )
        )
    }
    verified = 0
    for usage_id, (source_rel, suite_name, report_rel, expected_cases) in ROWS.items():
        row = rows.get(usage_id)
        if row is None:
            raise ValueError(f"review row missing: {usage_id}")
        if row["reviewer_disposition"] != "Unresolved" or row["matching_suite_count"] != "0":
            raise ValueError(f"row state changed; reassess mapping: {usage_id}")
        source_blob = subprocess.run(
            ["git", "show", f"{COMMIT}:{source_rel}"],
            cwd=REPO,
            capture_output=True,
            check=True,
        ).stdout
        source_sha = digest(source_blob)
        if row["candidate_source_path"].replace("\\", "/") != source_rel:
            raise ValueError(f"candidate source path mismatch: {usage_id}")
        if row["candidate_source_sha256"] != source_sha:
            raise ValueError(f"candidate source digest mismatch: {usage_id}")
        suites = report_roots[report_rel]
        if suite_name not in suites or suite_name not in suite_names:
            raise ValueError(f"suite missing from JUnit or capture manifest: {suite_name}")
        suite = suites[suite_name]
        actual_cases = {case.get("name") for case in suite.findall("testcase")}
        if not expected_cases.issubset(actual_cases):
            raise ValueError(f"expected test methods missing: {usage_id}")
        if any(case.find("failure") is not None or case.find("error") is not None or case.find("skipped") is not None for case in suite.findall("testcase")):
            raise ValueError(f"suite has a failed, errored, or skipped testcase: {usage_id}")
        verified += 1

    print(f"Crosswalk verified: candidate {COMMIT[:8]} / run {RUN}; {verified} unresolved rows have exact-candidate source/report matches.")
    print("feature:fido2 API 35 report: 89 tests, 0 failures/errors/skips; app shrunkDebug report: 25 tests, 0 failures/errors, 5 skips outside the mapped suites.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:  # noqa: BLE001 - concise verifier failure for review tooling
        print(f"crosswalk verification failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
