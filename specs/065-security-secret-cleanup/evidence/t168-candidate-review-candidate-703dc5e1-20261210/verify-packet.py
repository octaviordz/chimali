import argparse
import csv
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET


ROOT = pathlib.Path(__file__).resolve().parent
FOCUSED_REPORT_REFERENCES = {
    "U-VAULT-ITEM-MUTABLE-OWNER-001": {
        "reports/tests/feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml": "025925df13aa361c58c90c66af254a252ba8076a1be260ce68943cf2a8e66086",
        "reports/tests/feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.xml": "99b40544721dde0bbc82a3e69c064ab784515b86ed675cd518c6bda08e43027d",
    },
    "U-VAULT-REPOSITORY-READ-OWNER-001": {
        "reports/tests/feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.xml": "99b40544721dde0bbc82a3e69c064ab784515b86ed675cd518c6bda08e43027d",
    },
    "U-FIDO-HMAC-PROCESSOR-OWNER-001": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CredentialBoundHmacDeriverZeroingTest.xml": "cf399ce36657935ac285c962de1b3024f3a2b6ac6f988629cdbb1e04ee309d48",
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionSignedAuthenticatorDataTest.xml": "d50ec53493dc568631a0a42ba9e6a365df6bec83d964f4475f10e1876eee622c",
    },
    "U-FIDO-ASSERTION-OBJECT-001": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionSignedAuthenticatorDataTest.xml": "d50ec53493dc568631a0a42ba9e6a365df6bec83d964f4475f10e1876eee622c",
    },
    "U-FIDO-BT-ADAPTER-WAITER-001": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidCallbackCoordinatorTest.xml": "59aea5f047f04c9bf2c0fd5af16555278eafd705101f37130ee05e219c5154c3",
    },
    "U-FIDO-BT-LOG-001": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidCallbackCoordinatorTest.xml": "59aea5f047f04c9bf2c0fd5af16555278eafd705101f37130ee05e219c5154c3",
    },
    "U-FIDO-BT-LOG-002": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapperIncomingReportTest.xml": "423c7860ac1da976508bb8adb179c4524aef1138231817a2ed873009144f1f03",
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapperPermissionFailureTest.xml": "49a732f3816dc8a1b195ad0a84014da91684a8ce1cff48ab410cb19a4ed52665",
    },
    "U-FIDO-BT-REPORT-SENDER-LOG-001": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidReportSenderPrivacyTest.xml": "66a5720029a84a3288124029c98125d379796ba756e428aa8e8d3d13383a2a21",
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.HidReportSenderTest.xml": "672b8cfd01395d8e36dad396b35a0361e31ce5496a4daa1841b2e56d661e257f",
    },
    "U-FIDO-BT-TRANSPORT-LOG-001": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.BluetoothHidTransportLifecycleTest.xml": "97da04c630e262c56ada97f929dd667f9708c013081e947d093bc8b6c8c2b073",
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.BluetoothHidTransportRequestLifecycleTest.xml": "f225ebd1d3b3a4749b43808e7b1ee74150b2b9500b5e01ec9ac070abdb0a5fd1",
    },
    "U-FIDO-BT-WRAPPER-INVALID-ADDRESS-LOG-001": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapperIncomingReportTest.xml": "423c7860ac1da976508bb8adb179c4524aef1138231817a2ed873009144f1f03",
    },
}
FOCUSED_REPORT_CASES = {
    "reports/tests/feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml": (20, ("successful delete erases and removes listed item when reload fails",)),
    "reports/tests/feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.xml": (11, ("deleteItemClearsReturnedAggregateStateWhenProjectionDeleteFails", "deleteItemClearsReturnedAggregateStateAndPropagatesCancellation")),
    "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CredentialBoundHmacDeriverZeroingTest.xml": (4, ("derive erases its owned root copy()", "derive erases result when session owner cancels during result handoff()")),
    "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionSignedAuthenticatorDataTest.xml": (3, ("unsupported hmac-secret request signs an assertion without extension output()",)),
    "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidCallbackCoordinatorTest.xml": (43, ("adapter state waiter omits platform exception details()", "incoming report diagnostics omit callback supplied identifiers()")),
    "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapperIncomingReportTest.xml": (32, ("connect diagnostics omit host address and platform exception message()", "invalid address diagnostics omit platform exception content()", "unregister diagnostics omit platform exception content()")),
    "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapperPermissionFailureTest.xml": (4, ("profile proxy permission failure drops platform cause and message()", "register permission denial is returned without platform cause or message()")),
    "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidReportSenderPrivacyTest.xml": (1, ("send failure diagnostics omit platform exception content()",)),
    "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.HidReportSenderTest.xml": (3, ("driver exception diagnostic omits platform exception details()",)),
    "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.BluetoothHidTransportLifecycleTest.xml": (21, ("connection failure state uses a fixed message instead of provider details()", "wallet-fenced cancellation diagnostic omits exception details()", "availability warm-up cancellation is not logged as an ordinary failure()")),
    "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.BluetoothHidTransportRequestLifecycleTest.xml": (53, ("handler failure still erases its admitted request payload()",)),
}
BOUND_BLUETOOTH_SOURCE_HASHES = {
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidCallbackCoordinator.kt": "0c72c0e9e6c8648daf5fece98d85208435c83664cce6e6e9544945a70bda91fc",
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt": "9de69cc7d7c3f6a9cd35b127bae0697a57419449c074109e3a0b343d8f5f7bbe",
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt": "ca80fd7ed6499831a90c44a4c9f50209766db7746fe533bdcfe77784a445e488",
}


def sha(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True)
    args = parser.parse_args()
    repo = pathlib.Path(args.repository).resolve()
    binding = json.loads((ROOT / "candidate-binding.json").read_text(encoding="utf-8"))
    sums = ROOT / "SHA256SUMS.txt"
    checked = 0
    for line in sums.read_text(encoding="utf-8").splitlines():
        digest, rel = line.split("  ", 1)
        path = (ROOT / pathlib.PurePosixPath(rel)).resolve()
        if not path.is_file() or sha(path) != digest:
            fail(f"checksum mismatch or missing file: {rel}")
        checked += 1

    commit = binding["candidate_commit"]
    tree = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{commit}^{{tree}}"], text=True).strip()
    if tree != binding["candidate_tree"]:
        fail("candidate Git tree mismatch")
    for source_path, expected_hash in BOUND_BLUETOOTH_SOURCE_HASHES.items():
        try:
            source = subprocess.check_output(["git", "-C", str(repo), "show", f"{commit}:{source_path}"])
        except subprocess.CalledProcessError:
            fail(f"candidate Bluetooth source is missing: {source_path}")
        if hashlib.sha256(source).hexdigest() != expected_hash:
            fail(f"candidate Bluetooth source hash mismatch: {source_path}")
    manifest = json.loads((ROOT / "candidate-run" / "manifest.json").read_text(encoding="utf-8-sig"))
    if manifest["run_id"] != binding["capture_run_id"] or manifest["git"]["source_commit"] != commit or manifest["git"]["source_tree"] != tree:
        fail("candidate capture identity mismatch")
    if sha(ROOT / "candidate-run" / "manifest.json") != binding["capture_manifest_sha256"]:
        fail("capture manifest digest mismatch")
    capture_artifacts = {item["path"]: item["sha256"] for item in manifest.get("artifacts", [])}
    decision = json.loads((ROOT / "assessment" / "decision.json").read_text(encoding="utf-8-sig"))
    if decision["run_id"] != binding["capture_run_id"] or decision["decision_type"] != "TransformedTargetComparisonOnly":
        fail("assessment identity mismatch")
    if sha(ROOT / "assessment" / "decision.json") != binding["comparison_decision_sha256"]:
        fail("assessment digest mismatch")
    if decision["comparison_result"] != "Passed" or decision["promotion_eligible"] is not False:
        fail("comparison must pass while remaining promotion-ineligible")
    proof = json.loads((ROOT / "candidate-run" / "removed-module-proof.json").read_text(encoding="utf-8-sig"))
    if proof["candidate_commit"] != commit or proof["candidate_tree"] != tree:
        fail("removed-module proof identity mismatch")
    if sha(ROOT / "candidate-run" / "removed-module-proof.json") != binding["removed_module_proof_sha256"]:
        fail("removed-module proof digest mismatch")

    inventory = ROOT / "candidate-source-inventory.json"
    inventory_summary = ROOT / "source-inventory-refresh-summary.json"
    inventory_review_template = ROOT / "source-inventory-review-template.csv"
    if sha(inventory) != binding.get("candidate_source_inventory_sha256"):
        fail("candidate source inventory digest mismatch")
    if sha(inventory_summary) != binding.get("candidate_source_inventory_summary_sha256"):
        fail("candidate source inventory summary digest mismatch")
    if sha(inventory_review_template) != binding.get("source_inventory_review_template_sha256"):
        fail("source inventory review template digest mismatch")
    inventory_counts = json.loads(inventory_summary.read_text(encoding="utf-8"))
    expected_counts = {key: inventory_counts[key] for key in ("candidate_files", "active_usages", "removed_paths", "removed_usage_records", "new_or_unmapped_files", "candidate_addition_rows_with_proposed_owner_mappings", "candidate_addition_rows_with_proposed_no_use_disposition", "candidate_addition_rows_with_direct_capture_reports", "rebound_changed_hashes")}
    if binding.get("candidate_source_inventory_counts") != expected_counts:
        fail("candidate source inventory counts do not match the bound summary")
    inventory_verification = subprocess.run(
        [sys.executable, "-B", str(ROOT / "verify-source-inventory.py"), "--repository", str(repo)],
        check=False,
    )
    if inventory_verification.returncode:
        fail("candidate source inventory verification failed")

    target_root = (ROOT / binding["accepted_target_reference"]).resolve()
    target_index = json.loads((target_root / "baselines" / "current.json").read_text(encoding="utf-8-sig"))
    if target_index["target_commit"] != binding["target_commit"] or target_index["provenance"] != "TransformedTargetComparison":
        fail("accepted target index mismatch")
    for name, count in [("review-response-template.csv", binding["main_rows"]), ("removed-row-response-template.csv", binding["removed_rows"])]:
        with (ROOT / name).open(newline="", encoding="utf-8-sig") as stream:
            rows = list(csv.DictReader(stream))
        if len(rows) != count:
            fail(f"row count mismatch: {name}")
        for row in rows:
            if row.get("candidate_commit") != commit or row.get("candidate_tree") != tree:
                fail(f"row is not bound to current candidate: {name}")
            for field in ("reviewer_assertion_adequacy", "reviewer_runtime_applicability_and_evidence", "reviewer_heap_applicability_and_evidence", "reviewer_disposition", "reviewer_rationale", "reviewer_carry_forward_decision"):
                if row.get(field, ""):
                    fail(f"reviewer field must remain blank before review: {name}/{field}")
            if name == "review-response-template.csv" and row.get("usage_id") in FOCUSED_REPORT_REFERENCES:
                expected_reports = FOCUSED_REPORT_REFERENCES[row["usage_id"]]
                cited_reports = {}
                for match in re.finditer(r"candidate-run/(reports/[^; ]+) \[sha256=([0-9a-f]{64})\]", row.get("exact_candidate_evidence_paths", "")):
                    cited_reports[match.group(1)] = match.group(2)
                if cited_reports != expected_reports:
                    fail(f"focused evidence references differ from expected candidate reports: {row['usage_id']}")
                for report_path, digest in expected_reports.items():
                    report = ROOT / "candidate-run" / pathlib.PurePosixPath(report_path)
                    if not report.is_file() or sha(report) != digest or capture_artifacts.get(report_path) != digest:
                        fail(f"focused report missing or not capture-bound: {row['usage_id']}/{report_path}")
                    expected_count, required_tests = FOCUSED_REPORT_CASES[report_path]
                    suite = ET.parse(report).getroot()
                    tests = list(suite.iter("testcase"))
                    if int(suite.attrib.get("tests", -1)) != expected_count or len(tests) != expected_count:
                        fail(f"focused report test count mismatch: {row['usage_id']}/{report_path}")
                    if any(int(suite.attrib.get(counter, 0)) != 0 for counter in ("failures", "errors", "skipped")):
                        fail(f"focused report is not a clean pass: {row['usage_id']}/{report_path}")
                    test_names = {test.attrib.get("name", "") for test in tests}
                    if not set(required_tests).issubset(test_names):
                        fail(f"focused report does not contain required cases: {row['usage_id']}/{report_path}")
    print(f"PASS: {checked} checksummed files; candidate, run, assessment, target, removal proof, candidate inventory, and blank review templates are bound.")


if __name__ == "__main__":
    main()
