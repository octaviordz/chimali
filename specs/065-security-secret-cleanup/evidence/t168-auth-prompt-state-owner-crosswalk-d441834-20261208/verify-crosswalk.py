from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
EVIDENCE = ROOT / "specs/065-security-secret-cleanup/evidence"
HERE = Path(__file__).resolve().parent
CANDIDATE = EVIDENCE / "t168-candidate-d441834-20261208"
RESPONSE = EVIDENCE / "t168-independent-review-response-d441834-20261208"
COMMIT = "d44183459dc63d8c4cd18a3cccf344f592f0bcea"
TREE = "0b677241f27a84057192422cd27ea73495840807"
RUN = "d2175280-e3fd-4a37-af7d-72d67084169b"
USAGE = "U-FIDO-AUTH-PROMPT-STATE-OWNER-001"
PRODUCTION_SOURCE = "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/AuthenticationPromptViewModel.kt"
PRODUCTION_SHA256 = "caca42b81dbf662cc570095d24d9e4622af7e7cff54eac5842d39bbc5f7d3d7a"
TEST_SOURCE = "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/integration/AuthenticationConsentStateOwnershipTest.kt"
TEST_SHA256 = "5d78a41767bb0643cf8853186e33ed46c68ed31c6079126621f4033e68c40490"
REPORT_REL = "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.integration.AuthenticationConsentStateOwnershipTest.xml"
REPORT_SHA256 = "f06014b5a1b30526588c143b4e3148cf632cc5ae0b3f731f4a97e59b94902f7c"
CASE = "selectingCredentialStateErasesItsCredentialOwners()"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_show(path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(ROOT), "show", f"{COMMIT}:{path}"])


def main() -> None:
    tree = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", f"{COMMIT}^{{tree}}"]).decode().strip()
    assert tree == TREE, f"candidate tree mismatch: {tree}"
    assert sha256(git_show(PRODUCTION_SOURCE)) == PRODUCTION_SHA256, "candidate production source digest mismatch"
    assert sha256(git_show(TEST_SOURCE)) == TEST_SHA256, "candidate test source digest mismatch"

    run_manifest = json.loads((CANDIDATE / "candidate-run/manifest.json").read_text(encoding="utf-8"))
    assert run_manifest["run_id"] == RUN, "capture run mismatch"
    suite = [s for s in run_manifest["suites"] if s["suite_name"] == "com.chimali.fido2.integration.AuthenticationConsentStateOwnershipTest"]
    assert len(suite) == 1, "expected one manifest suite"
    assert {k: suite[0][k] for k in ("tests", "executed", "successful", "failed", "failures", "errors", "skipped")} == {
        "tests": 5, "executed": 5, "successful": 5, "failed": 0, "failures": 0, "errors": 0, "skipped": 0
    }, f"unexpected suite counters: {suite[0]}"

    report = CANDIDATE / "candidate-run" / REPORT_REL
    report_bytes = report.read_bytes()
    assert sha256(report_bytes) == REPORT_SHA256, "JUnit report digest mismatch"
    root = ET.fromstring(report_bytes)
    assert root.attrib.get("tests") == "5" and root.attrib.get("failures") == "0"
    assert root.attrib.get("errors") == "0" and root.attrib.get("skipped") == "0"
    assert any(case.attrib.get("name") == CASE for case in root.findall("testcase")), "expected state-erasure case missing"

    artifact = [a for a in run_manifest["artifacts"] if a["path"] == REPORT_REL]
    assert len(artifact) == 1 and artifact[0]["sha256"] == REPORT_SHA256, "report not bound in run manifest"
    sums = (CANDIDATE / "SHA256SUMS.txt").read_text(encoding="utf-8")
    assert f"{REPORT_SHA256}  candidate-run/{REPORT_REL}" in sums, "report not bound in candidate checksum index"

    with (RESPONSE / "t168-independent-review-response-completed.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    row = next((r for r in rows if r.get("usage_id") == USAGE), None)
    assert row is not None, "review row missing"
    assert row["candidate_source_path"] == PRODUCTION_SOURCE
    assert row["candidate_source_sha256"] == PRODUCTION_SHA256
    assert row["reviewer_disposition"] == "Unresolved", "reviewer disposition changed"

    print("PASS: exact candidate source/tree/run, 5/5 suite, state-erasure case and sealed report bindings verified")
    print("PASS: reviewer row remains Unresolved and unchanged; no disposition was inferred")


if __name__ == "__main__":
    main()
