#!/usr/bin/env python3
"""Verify additional exact-candidate d441834 source/report crosswalk rows."""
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
FIDO2_REPORT = pathlib.Path(
    "candidate-run/reports/tests/feature/fido2/build/outputs/androidTest-results/connected/"
    "androidMain/TEST-t168_api35_4e902fa(AVD) - 15.xml"
)
APP_REPORT = pathlib.Path(
    "candidate-run/reports/tests/app/build/outputs/androidTest-results/connected/"
    "shrunkDebug/TEST-t168_api35_4e902fa(AVD) - 15.xml"
)
ROWS = {
    "U-APP-SHELL-OVERLAY-001": (
        "app/src/main/kotlin/com/chimali/navigation/AppShellWithOverlay.kt",
        "a424e32af2bfac9a6e68cce7649a21bd68a5cddd6c866e209144933f4eb1de4d",
        "app/src/androidTest/kotlin/com/chimali/navigation/AppShellWithOverlayTest.kt",
        "02ff13057c6b689e477d4e7c7cb4512af6d76a965b78905072e8874172e5d3b6",
        "com.chimali.navigation.AppShellWithOverlayTest",
        APP_REPORT,
        {
            "ceremonyRequestDismissesSettingsWithoutDisposingMainShell",
            "systemBackClosesSettingsAndRestoresPendingCeremonyPrompt",
        },
    ),
    "U-FIDO-REGISTRATION-PROMPT-SCREEN-UI-OWNER-001": (
        "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/RegistrationPromptScreen.kt",
        "cc139d31ea58f825645b4998c42f3bf787b857c1ecf6aaba42a7e0e3253ce5f7",
        "feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/ui/RegistrationPromptScreenTest.kt",
        "1dc9c7ee5f985aeed1fe104e8b2ff46316372c80a796d96d56c13542c9e3d532",
        "com.chimali.fido2.presentation.ui.RegistrationPromptScreenTest",
        FIDO2_REPORT,
        {
            "showsRpNameAndUserNameInConsentState",
            "showsErrorMessageInErrorState",
            "showsCreatePasskeyButtonAndCancelButtonInConsentState",
            "rpAndUserCardsHaveMergedDescendantsForTalkBack",
            "hidesRetryButtonForNonRetryableErrors",
            "cancelButtonClickTriggersOnCancelCallback",
            "confirmButtonClickTriggersOnConfirmCallback",
            "showsProgressIndicatorInProcessingState",
        },
    ),
    "U-FIDO-UV-SERVICE-CONTRACT-001": (
        "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/service/UserVerificationService.kt",
        "eff219377f2e53ab40bbeb6a2a1b934127b31e50dbc3576f1c8f2f103bc5aa1f",
        "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/domain/service/impl/UserVerificationServiceDeviceTest.kt",
        "8f72d2f3128b9a7acb317e133dbc9b3432f7343375471b4fd76347e63be1857d",
        "com.chimali.fido2.domain.service.impl.UserVerificationServiceDeviceTest",
        FIDO2_REPORT,
        {
            "fidoPromptConfigurationBuildsForThisAndroidVersion",
            "deviceCredentialAvailabilityMatchesAndroidPlatformSupport",
        },
    ),
    "U-SEC065-FIDO-013-LIFECYCLE-HELPER": (
        "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/LifecycleClearedState.kt",
        "8b57a71a9d30361f1113f83ae517f321a9bfb5bd85327ac21e668e9cdf68cafb",
        "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/presentation/ui/LifecycleClearedStateTest.kt",
        "d00e8540be3f54e4ce3320cfe87f18d6a1b54a826473d493d5c11cf58e32633e",
        "com.chimali.fido2.presentation.ui.LifecycleClearedStateTest",
        FIDO2_REPORT,
        {"stopsDisplayingAndReleasesLastStateValueWhenLifecycleStops"},
    ),
}
REPORTS = {
    FIDO2_REPORT: ("50409131f10a9691569d346db1c7c9ff7044860af7c850ec08a3f5d8e812b9e7", ("89", "0", "0", "0")),
    APP_REPORT: ("1b0d05c38c5f43bb5201c23777564befd04d758818c09fa1f73242408cae142f", ("25", "0", "0", "5")),
}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=EVIDENCE.parents[2], capture_output=True, check=True).stdout.decode().strip()


def main() -> int:
    if git("rev-parse", COMMIT) != COMMIT or git("rev-parse", "--verify", f"{COMMIT}^{{tree}}") != TREE:
        raise ValueError("candidate commit/tree mismatch")
    packet = json.loads((PACKET / "review-packet-summary.json").read_text(encoding="utf-8"))
    if (packet.get("candidate_commit"), packet.get("candidate_tree"), packet.get("capture_run_id")) != (COMMIT, TREE, RUN):
        raise ValueError("packet candidate/capture identity mismatch")
    manifest = json.loads((PACKET / "candidate-run/manifest.json").read_text(encoding="utf-8"))
    suite_names = {entry.get("suite_name") for entry in manifest.get("suites", [])}
    sealed_sums = {}
    for line in (PACKET / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        if len(line) >= 66 and line[64:66] == "  ":
            sealed_sums[line[66:]] = line[:64]
    report_roots = {}
    for rel, (expected, counts) in REPORTS.items():
        report = PACKET / rel
        observed = sha(report.read_bytes())
        if observed != expected or sealed_sums.get(rel.as_posix()) != observed:
            raise ValueError(f"sealed report hash mismatch: {rel}")
        root = ET.parse(report).getroot()
        if tuple(root.get(k) for k in ("tests", "failures", "errors", "skipped")) != counts:
            raise ValueError(f"report counters changed: {rel}")
        report_roots[rel] = {s.get("name"): s for s in root.findall("testsuite")}
    response = {
        row["usage_id"]: row
        for row in csv.DictReader((RESPONSE / "t168-independent-review-response-completed.csv").open(newline="", encoding="utf-8-sig"))
    }
    verified = 0
    for usage_id, spec in ROWS.items():
        source, source_sha, test_source, test_sha, suite_name, report_rel, methods = spec
        row = response.get(usage_id)
        if row is None or row["reviewer_disposition"] != "Unresolved" or row["matching_suite_count"] != "0":
            raise ValueError(f"reviewer row absent or changed; reassess before continuing: {usage_id}")
        if row["candidate_source_path"].replace("\\", "/") != source:
            raise ValueError(f"candidate source path mismatch: {usage_id}")
        source_blob = subprocess.run(["git", "show", f"{COMMIT}:{source}"], cwd=EVIDENCE.parents[2], capture_output=True, check=True).stdout
        test_blob = subprocess.run(["git", "show", f"{COMMIT}:{test_source}"], cwd=EVIDENCE.parents[2], capture_output=True, check=True).stdout
        if sha(source_blob) != source_sha or row["candidate_source_sha256"] != source_sha:
            raise ValueError(f"candidate production source mismatch: {usage_id}")
        if sha(test_blob) != test_sha:
            raise ValueError(f"candidate test source mismatch: {usage_id}")
        if suite_name not in suite_names or suite_name not in report_roots[report_rel]:
            raise ValueError(f"suite missing from exact capture/report: {suite_name}")
        suite = report_roots[report_rel][suite_name]
        observed_methods = {case.get("name") for case in suite.findall("testcase")}
        if not methods.issubset(observed_methods):
            raise ValueError(f"expected testcase absent: {usage_id}")
        if any(case.find(tag) is not None for case in suite.findall("testcase") for tag in ("failure", "error", "skipped")):
            raise ValueError(f"mapped suite has a non-passing case: {usage_id}")
        verified += 1
    print(f"Verified {verified} supplemental mappings for candidate {COMMIT[:8]} / capture {RUN}; both sealed JUnit reports retain their expected counters.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:  # noqa: BLE001
        print(f"crosswalk verification failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
