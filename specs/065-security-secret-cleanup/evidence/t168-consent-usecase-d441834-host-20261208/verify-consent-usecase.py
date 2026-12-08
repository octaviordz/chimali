#!/usr/bin/env python3
"""Verify the exact-candidate d441834 consent-use-case host supplement."""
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
PRODUCTION_SOURCE = "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/GetUserConsentUseCase.kt"
TEST_SOURCE = "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/usecase/GetUserConsentUseCaseTest.kt"
EXPECTED_SUITES = {
    "ConsentRetrievalTests": 6,
    "ConsentStatisticsTests": 5,
    "EdgeCases": 3,
    "OperationTypeTests": 2,
    "RecentConsentCheckTests": 5,
    "SuccessfulConsentRecordingTests": 5,
    "UserVerificationFailureTests": 3,
    "ValidationFailureTests": 4,
}
EXPECTED_CLEANUP_CASES = {
    "should erase accepted consent owner when downstream collector fails",
    "should erase the current owner when statistics collection rejects admission",
    "should erase already collected owners when statistics flow fails",
    "should erase each consent owner when checking recent consent",
    "should erase collected consent owners when recent check flow fails",
    "should fail when consent storage fails",
    "should erase consent owner when repository call is cancelled",
}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_bytes(*args: str) -> bytes:
    proc = subprocess.run(["git", *args], cwd=REPO, capture_output=True, check=True)
    return proc.stdout


def main() -> int:
    if git_bytes("rev-parse", COMMIT).decode().strip() != COMMIT:
        raise ValueError("candidate commit is unavailable")
    if git_bytes("rev-parse", "--verify", f"{COMMIT}^{{tree}}").decode().strip() != TREE:
        raise ValueError("candidate tree mismatch")

    packet = json.loads((PACKET / "review-packet-summary.json").read_text(encoding="utf-8"))
    if (packet.get("candidate_commit"), packet.get("candidate_tree"), packet.get("capture_run_id")) != (COMMIT, TREE, RUN):
        raise ValueError("candidate packet/run identity mismatch")

    source_sha = sha(git_bytes("show", f"{COMMIT}:{PRODUCTION_SOURCE}"))
    test_sha = sha(git_bytes("show", f"{COMMIT}:{TEST_SOURCE}"))
    if source_sha != "1686f06acd037fbe3a3eeb29c8832b77aa800c485f6347b5eec73e4a80d1005f":
        raise ValueError("candidate production-source digest mismatch")
    if test_sha != "60d47940c75b6587d22c60b381a6896a6a912dc22783d5dfa4c6d4fdf34392a4":
        raise ValueError("candidate test-source digest mismatch")

    with (RESPONSE / "t168-independent-review-response-completed.csv").open(
        newline="", encoding="utf-8-sig"
    ) as stream:
        rows = {row["usage_id"]: row for row in csv.DictReader(stream)}
    row = rows.get("U-CONSENT-USECASE-001")
    if row is None or row["reviewer_disposition"] != "Unresolved" or row["matching_suite_count"] != "0":
        raise ValueError("reviewer-owned row state changed; reassess before applying this verifier")
    if row["candidate_source_sha256"] != source_sha:
        raise ValueError("review row does not bind the exact candidate production source")

    report_dir = HERE / "junit"
    files = sorted(report_dir.glob("TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest*.xml"))
    if len(files) != len(EXPECTED_SUITES):
        raise ValueError(f"expected {len(EXPECTED_SUITES)} JUnit reports, found {len(files)}")
    observed_cases: set[str] = set()
    observed_suites: dict[str, int] = {}
    total = 0
    for path in files:
        root = ET.parse(path).getroot()
        suite_name = root.get("name", "").split("$")[-1]
        count = int(root.get("tests", "0"))
        if suite_name in observed_suites:
            raise ValueError(f"duplicate JUnit suite: {suite_name}")
        if int(root.get("failures", "0")) or int(root.get("errors", "0")) or int(root.get("skipped", "0")):
            raise ValueError(f"non-passing JUnit suite: {suite_name}")
        cases = root.findall("testcase")
        if len(cases) != count:
            raise ValueError(f"JUnit testcase count mismatch: {suite_name}")
        for case in cases:
            observed_cases.add(case.get("name", ""))
            if any(case.find(tag) is not None for tag in ("failure", "error", "skipped")):
                raise ValueError(f"non-passing testcase in {suite_name}")
        observed_suites[suite_name] = count
        total += count

    if observed_suites != EXPECTED_SUITES or total != 33:
        raise ValueError(f"unexpected JUnit totals: {observed_suites} / total={total}")
    missing = [name for name in EXPECTED_CLEANUP_CASES if not any(name in actual for actual in observed_cases)]
    if missing:
        raise ValueError(f"cleanup regression cases missing: {missing}")
    gradle_output = (HERE / "gradle-output.txt").read_text(encoding="utf-8", errors="replace")
    if "BUILD SUCCESSFUL" not in gradle_output or "testAndroidHostTest" not in gradle_output:
        raise ValueError("captured Gradle output does not show a successful focused host-test run")

    print(
        f"Verified candidate {COMMIT[:8]} / tree {TREE[:8]} / capture {RUN}: "
        f"{total} host tests passed across {len(observed_suites)} reports; "
        "7 consent-owner failure/cancellation/flow-cleanup cases are present."
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:  # noqa: BLE001 - concise verifier failure for review tooling
        print(f"consent supplement verification failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
