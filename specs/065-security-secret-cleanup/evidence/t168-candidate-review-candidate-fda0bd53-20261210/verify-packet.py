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
FA707_COMMIT = "fa7073bcfef3d70b720731574c7ea66fe7136f89"
FA707_TREE = "1d9117eb965771fea0ee58748531e1aa35fb3f4f"
FA707_RESPONSE_HASHES = {
    "reassessment-completed.csv": "e889eead56d22ad3dae9e56291454dd99847fd4dce8eb54ccc75097531e8cb27",
    "carry-forward-main-completed.csv": "53da905056e76e41a756c8184881b01e552f7226ad721b62203f70d471477906",
    "carry-forward-removals-completed.csv": "b606df56a80773cd085d5f2d65975ebbce223c01f5ff4ade0154ca8a6aa76315",
    "t168-independent-review-disposition.md": "1b7f1620fba2e89a69a01b5b95f17ce92f642bf6bb3f5933b20e2acd2d66b0d2",
    "t168-independent-security-review-findings.md": "affbf24b90ac20a4833312c1a663754e09e3d08bb4038d8a31ec75ef99445a40",
}
FOCUSED_REPORT_REFERENCES = {
    "U-VAULT-ITEM-MUTABLE-OWNER-001": {
        "reports/tests/feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml": "ef15fbe185108e894f8799be45ca1fbffbd601de9eb374f1b754d3a704724032",
        "reports/tests/feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.xml": "2529f093f6078c8503cc762c8ccf6a611748d8df082d60c840e00147aa8aa8e2",
    },
    "U-VAULT-REPOSITORY-READ-OWNER-001": {
        "reports/tests/feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.xml": "2529f093f6078c8503cc762c8ccf6a611748d8df082d60c840e00147aa8aa8e2",
    },
    "U-VAULT-PASSWORD-DETAIL-COPY-001": {
        "reports/tests/feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml": "ef15fbe185108e894f8799be45ca1fbffbd601de9eb374f1b754d3a704724032",
    },
    "U-FIDO-HMAC-PROCESSOR-OWNER-001": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CredentialBoundHmacDeriverZeroingTest.xml": "e79ea0dbe7e44589731f5592080de182f6e846976b0598b7bd6d0fd9959444bc",
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionSignedAuthenticatorDataTest.xml": "95157401da153ef3f020086089ed43f3fa42a80ef644b6eacf812b710e5204f1",
    },
    "U-FIDO-ASSERTION-OBJECT-001": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.GetAssertionSignedAuthenticatorDataTest.xml": "95157401da153ef3f020086089ed43f3fa42a80ef644b6eacf812b710e5204f1",
    },
    "U-FIDO-BT-ADAPTER-WAITER-001": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidCallbackCoordinatorTest.xml": "8baf90952c8598dabeed6c0d46bdfea3ec0fb5e77c2bffeb15073ee2cc8cd3fa",
    },
    "U-FIDO-BT-LOG-001": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidCallbackCoordinatorTest.xml": "8baf90952c8598dabeed6c0d46bdfea3ec0fb5e77c2bffeb15073ee2cc8cd3fa",
    },
    "U-FIDO-BT-LOG-002": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapperIncomingReportTest.xml": "095cc476df7f0ea713422026f4c5038f4c90ce5f32c6fe300975d22a01d42055",
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapperPermissionFailureTest.xml": "953415bdd358981c15bb0801ea29aa1a550d29c0bf243c308c1ce4689b4ed9a5",
    },
    "U-FIDO-BT-REPORT-SENDER-LOG-001": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidReportSenderPrivacyTest.xml": "c2e40e7e879ea670b816a8a2ed447ae072ab78a21379c7b90af9f19681a21957",
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.HidReportSenderTest.xml": "ef17d44c3b588e4cf7897f0dc6eeb9ef532b3c31268920ff41b3edac48572cb0",
    },
    "U-FIDO-BT-TRANSPORT-LOG-001": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.BluetoothHidTransportLifecycleTest.xml": "1af9f6580926e68f1125deddf85230e1c2a82bd6976e6ce225c6cb5472ac289d",
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.transport.BluetoothHidTransportRequestLifecycleTest.xml": "71a12ece748bd4796d9abd9ddfeab8f651db4174e0cf6adb62abd9037f4c829d",
    },
    "U-FIDO-BT-WRAPPER-INVALID-ADDRESS-LOG-001": {
        "reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapperIncomingReportTest.xml": "095cc476df7f0ea713422026f4c5038f4c90ce5f32c6fe300975d22a01d42055",
    },
}
FOCUSED_REPORT_CASES = {
    "reports/tests/feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml": (20, ("successful delete erases and removes listed item when reload fails", "automatic and manual cleanup outcomes never claim clipboard removal")),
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
    additional_review = binding.get("additional_reviewed_ancestor")
    if not isinstance(additional_review, dict):
        fail("additional fa7073bc reviewed-ancestor binding is missing")
    if additional_review.get("candidate_commit") != FA707_COMMIT or additional_review.get("candidate_tree") != FA707_TREE:
        fail("additional reviewed-ancestor identity mismatch")
    if additional_review.get("relative_path") != "prior-review-fa7073bc" or additional_review.get("source_delta") != "candidate-source-delta-fa707.patch":
        fail("additional reviewed-ancestor paths mismatch")
    if subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", FA707_COMMIT, commit], check=False).returncode:
        fail("fa7073bc is not an ancestor of the exact candidate")
    actual_fa707_tree = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{FA707_COMMIT}^{{tree}}"], text=True).strip()
    if actual_fa707_tree != FA707_TREE:
        fail("fa7073bc Git tree mismatch")
    fa707_dir = ROOT / "prior-review-fa7073bc"
    for name, expected_hash in FA707_RESPONSE_HASHES.items():
        artifact = fa707_dir / name
        if not artifact.is_file() or sha(artifact) != expected_hash:
            fail(f"fa7073bc reviewer response artifact mismatch: {name}")
    fa707_manifest = {}
    for line in (fa707_dir / "t168-independent-review-final-SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        digest, name = line.split(" *", 1)
        fa707_manifest[name] = digest
    if fa707_manifest != FA707_RESPONSE_HASHES:
        fail("fa7073bc reviewer response checksum manifest mismatch")
    disposition_text = (fa707_dir / "t168-independent-review-disposition.md").read_text(encoding="utf-8")
    if FA707_COMMIT not in disposition_text or FA707_TREE not in disposition_text or "Pending" not in disposition_text:
        fail("fa7073bc reviewer disposition identity or pending status mismatch")
    fa707_reassess = list(csv.DictReader((fa707_dir / "reassessment-completed.csv").open(newline="", encoding="utf-8-sig")))
    fa707_carry = list(csv.DictReader((fa707_dir / "carry-forward-main-completed.csv").open(newline="", encoding="utf-8-sig")))
    fa707_removed = list(csv.DictReader((fa707_dir / "carry-forward-removals-completed.csv").open(newline="", encoding="utf-8-sig")))
    if len(fa707_reassess) != 6 or len(fa707_carry) != 342 or len(fa707_removed) != 6:
        fail("fa7073bc reviewer response row counts mismatch")
    if any(not row.get("reviewer_disposition") or not row.get("reviewer_rationale") for row in fa707_reassess):
        fail("fa7073bc reassessment response has blank reviewer fields")
    if any(row.get("reviewer_disposition") != "Accepted with limitations" for row in fa707_reassess):
        fail("fa7073bc reassessment disposition tally mismatch")
    if any(row.get("reviewer_carry_forward_decision") != "Accept carry-forward" or not row.get("reviewer_rationale") for row in fa707_carry + fa707_removed):
        fail("fa7073bc carry-forward response has incomplete reviewer fields")
    prior_counts = {row["prior_43aa_disposition"]: sum(r["prior_43aa_disposition"] == row["prior_43aa_disposition"] for r in fa707_carry) for row in fa707_carry}
    if prior_counts != {"Accepted with limitations": 236, "Unresolved": 106}:
        fail("fa7073bc carry-forward outcome tally mismatch")
    fa707_main_ids = {row["usage_id"] for row in fa707_reassess + fa707_carry}
    fa707_removed_ids = {row["usage_id"] for row in fa707_removed}
    if len(fa707_main_ids) != 348 or len(fa707_removed_ids) != 6:
        fail("fa7073bc reviewer response contains duplicate usage IDs")
    with (ROOT / "review-response-template.csv").open(newline="", encoding="utf-8-sig") as stream:
        current_main_ids = {row["usage_id"] for row in csv.DictReader(stream)}
    with (ROOT / "removed-row-response-template.csv").open(newline="", encoding="utf-8-sig") as stream:
        current_removed_ids = {row["usage_id"] for row in csv.DictReader(stream)}
    if fa707_main_ids != current_main_ids or fa707_removed_ids != current_removed_ids:
        fail("fa7073bc reviewer rows do not map exactly to current candidate templates")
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

    predecessor_commit = "703dc5e15aa780c0badae3d9ca947f819b348b07"
    expected_delta = subprocess.check_output(
        ["git", "-C", str(repo), "diff", "--no-ext-diff", "--binary", f"{predecessor_commit}..{commit}", "--", "app", "core", "feature"],
        stderr=subprocess.STDOUT,
    )
    if (ROOT / "candidate-source-delta-703dc5e1.patch").read_bytes() != expected_delta:
        fail("candidate source delta from 703dc5e1 does not match exact Git diff")

    clipboard_root = ROOT / "clipboard-process-termination"
    clipboard_binding = json.loads((clipboard_root / "candidate-binding.json").read_text(encoding="utf-8-sig"))
    clipboard_manifest = clipboard_root / "evidence-manifest.json"
    predecessor_clip = binding.get("clipboard_process_termination_candidate", {})
    if clipboard_binding.get("candidate_commit") != predecessor_commit or predecessor_clip.get("commit") != predecessor_commit:
        fail("clipboard supplement is not labeled as predecessor-only evidence")
    if clipboard_binding.get("candidate_tree") != "d0b8bf74853fafe0738914872dfbd56e637161af" or predecessor_clip.get("tree") != clipboard_binding.get("candidate_tree"):
        fail("clipboard predecessor tree identity mismatch")
    if clipboard_binding.get("candidate_capture_run_id") != "72820c5a-475c-4810-9cb7-56cc9161613a" or predecessor_clip.get("run_id") != clipboard_binding.get("candidate_capture_run_id"):
        fail("clipboard predecessor capture identity mismatch")
    if sha(clipboard_manifest) != binding.get("clipboard_process_termination_evidence_manifest_sha256"):
        fail("clipboard predecessor evidence manifest digest mismatch")
    predecessor_manifest_path = ROOT / "prior-candidate-703-capture" / "manifest.json"
    predecessor_manifest = json.loads(predecessor_manifest_path.read_text(encoding="utf-8-sig"))
    if sha(predecessor_manifest_path) != clipboard_binding.get("candidate_capture_manifest_sha256"):
        fail("clipboard predecessor capture manifest digest mismatch")
    if predecessor_manifest.get("run_id") != clipboard_binding.get("candidate_capture_run_id") or predecessor_manifest.get("git", {}).get("source_commit") != predecessor_commit or predecessor_manifest.get("git", {}).get("source_tree") != clipboard_binding.get("candidate_tree"):
        fail("clipboard predecessor capture manifest identity mismatch")
    supplement_manifest = json.loads(clipboard_manifest.read_text(encoding="utf-8-sig"))
    for relative, expected_hash in supplement_manifest.get("files", {}).items():
        artifact = clipboard_root / pathlib.PurePosixPath(relative)
        if not artifact.is_file() or sha(artifact) != expected_hash:
            fail(f"clipboard predecessor artifact manifest mismatch: {relative}")
    supplement_sums = clipboard_root / "SHA256SUMS.txt"
    for line in supplement_sums.read_text(encoding="utf-8").splitlines():
        expected_hash, relative = line.split("  ", 1)
        artifact = (clipboard_root / pathlib.PurePosixPath(relative)).resolve()
        if not artifact.is_file() or sha(artifact) != expected_hash:
            fail(f"clipboard predecessor checksum mismatch: {relative}")
    source_digests = json.loads((clipboard_root / "source-digests.json").read_text(encoding="utf-8-sig"))
    if len(source_digests) != 9:
        fail("clipboard predecessor source-equivalence set size mismatch")
    for source_path, details in source_digests.items():
        try:
            source = subprocess.check_output(["git", "-C", str(repo), "show", f"{commit}:{source_path}"], stderr=subprocess.DEVNULL)
        except subprocess.CalledProcessError:
            fail(f"clipboard predecessor source path missing in candidate: {source_path}")
        if hashlib.sha256(source).hexdigest() != details["sha256"]:
            fail(f"clipboard predecessor source is not equivalent in candidate: {source_path}")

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
            if name == "review-response-template.csv":
                capture_refs = re.findall(r"candidate-run/ \(capture ([0-9a-fA-F-]+)\)", row.get("exact_candidate_evidence_paths", ""))
                if not capture_refs or any(run_id != binding["capture_run_id"] for run_id in capture_refs):
                    fail(f"exact-candidate evidence path is not labeled with the bound capture run: {row.get('usage_id')}")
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
