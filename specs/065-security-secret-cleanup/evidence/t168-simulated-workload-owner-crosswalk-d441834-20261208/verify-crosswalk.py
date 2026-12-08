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
USAGE = "U-FIDO-SIMULATED-WORKLOAD-METADATA-001"
OWNER_SOURCE = "feature/fido2/src/androidSharedTest/kotlin/com/chimali/fido2/performance/SimulatedWorkload.kt"
OWNER_SHA256 = "39969734806980fcb53a9a12e8af61c0177d825b24f486365eba43026d01aed2"
REPORTS = {
    "MeasurementReportTest": {
        "source": "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/performance/MeasurementReportTest.kt",
        "source_sha256": "e60f25770eac07d84ab246810853a902c75faadcf5657effcb0b9494559b9f83",
        "report": "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.performance.MeasurementReportTest.xml",
        "report_sha256": "ad02b33194f700b6b6f7b1445d68c4efc9fb9b7e39ad097a08a2577296a16381",
        "suite_name": "com.chimali.fido2.performance.MeasurementReportTest",
        "counts": {"tests": 12, "executed": 12, "successful": 12, "failed": 0, "failures": 0, "errors": 0, "skipped": 0},
        "cases": ["evidence records have no fields for secrets or real identity data()"],
    },
    "SimulatedLatencyAssessmentTest": {
        "source": "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/performance/SimulatedLatencyAssessmentTest.kt",
        "source_sha256": "ef92f3be61f080ef45c668f1036cd30dec1265c3489eea8c35a256aa22f07247",
        "report": "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.performance.SimulatedLatencyAssessmentTest.xml",
        "report_sha256": "e32187306bca13d5a05d8cb4a22592953a55b9e992373baebf78d5a517174ed8",
        "suite_name": "com.chimali.fido2.performance.SimulatedLatencyAssessmentTest",
        "counts": {"tests": 1, "executed": 1, "successful": 1, "failed": 0, "failures": 0, "errors": 0, "skipped": 0},
        "cases": ["runDeclaredAssessment()"],
    },
}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_show(path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(ROOT), "show", f"{COMMIT}:{path}"])


def main() -> None:
    tree = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", f"{COMMIT}^{{tree}}"]).decode().strip()
    assert tree == TREE, f"candidate tree mismatch: {tree}"
    assert sha256(git_show(OWNER_SOURCE)) == OWNER_SHA256, "owner source digest mismatch"

    manifest = json.loads((CANDIDATE / "candidate-run/manifest.json").read_text(encoding="utf-8"))
    assert manifest["run_id"] == RUN, "capture run mismatch"
    sums = (CANDIDATE / "SHA256SUMS.txt").read_text(encoding="utf-8")

    for label, expected in REPORTS.items():
        assert sha256(git_show(expected["source"])) == expected["source_sha256"], f"{label} candidate source mismatch"
        assert "SimulatedWorkload(" in git_show(expected["source"]).decode("utf-8"), f"{label} does not construct the owner model"

        suites = [suite for suite in manifest["suites"] if suite["suite_name"] == expected["suite_name"]]
        assert len(suites) == 1, f"{label} suite missing or duplicated in manifest"
        actual_counts = {key: suites[0][key] for key in expected["counts"]}
        assert actual_counts == expected["counts"], f"{label} manifest counters mismatch: {actual_counts}"

        report_path = CANDIDATE / "candidate-run" / expected["report"]
        report_bytes = report_path.read_bytes()
        assert sha256(report_bytes) == expected["report_sha256"], f"{label} report digest mismatch"
        report = ET.fromstring(report_bytes)
        assert report.attrib.get("tests") == str(expected["counts"]["tests"])
        assert report.attrib.get("failures") == "0" and report.attrib.get("errors") == "0" and report.attrib.get("skipped") == "0"
        names = {test.attrib.get("name", "") for test in report.findall("testcase")}
        assert all(case in names for case in expected["cases"]), f"{label} required test case missing"

        artifacts = [artifact for artifact in manifest["artifacts"] if artifact["path"] == expected["report"]]
        assert len(artifacts) == 1 and artifacts[0]["sha256"] == expected["report_sha256"], f"{label} report not bound in run manifest"
        assert f"{expected['report_sha256']}  candidate-run/{expected['report']}" in sums, f"{label} report missing from sealed checksum index"

    with (RESPONSE / "t168-independent-review-response-completed.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    row = next((item for item in rows if item.get("usage_id") == USAGE), None)
    assert row is not None, "review row missing"
    assert row["candidate_source_path"] == OWNER_SOURCE and row["candidate_source_sha256"] == OWNER_SHA256
    assert row["reviewer_disposition"] == "Unresolved", "reviewer disposition changed"

    print("PASS: exact candidate source/tree/run and both metadata report bindings verified")
    print("PASS: `MeasurementReportTest` metadata secret-name assertion and synthetic assessment case passed")
    print("PASS: reviewer row remains Unresolved; no disposition was inferred")


if __name__ == "__main__":
    main()
