"""Negative tests for candidate-bound coverage packet validation."""

from __future__ import annotations

import importlib.util
import copy
import json
import pathlib
import unittest


PACKET = pathlib.Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "t168_packet_verifier", PACKET / "verify-review-packet.py"
)
assert SPEC and SPEC.loader
VERIFIER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VERIFIER)


def records() -> tuple[dict, dict, dict, dict, str]:
    suites = [
        {"tests": 6, "skipped": 0, "failures": 0, "errors": 0, "required": True}
        for _ in range(302)
    ]
    suites.append({"tests": 124, "skipped": 0, "failures": 0, "errors": 0, "required": True})
    suites[-1] = {"tests": 5, "skipped": 4, "failures": 0, "errors": 0, "required": False}
    suites[-2] = {"tests": 125, "skipped": 0, "failures": 0, "errors": 0, "required": True}
    capture = {
        "run_id": VERIFIER.RUN_ID,
        "purpose": "Candidate",
        "git": {
            "source_commit": VERIFIER.CANDIDATE,
            "source_tree": VERIFIER.TREE,
            "target_commit": VERIFIER.TARGET_COMMIT,
        },
        "decisions": {"collection": "Complete", "tests": "Passed"},
        "suites": suites,
    }
    decision = {
        "decision_type": "TransformedTargetComparisonOnly",
        "run_id": VERIFIER.RUN_ID,
        "manifest_digest": "manifest-digest",
        "decisions": {
            "collection": "Complete",
            "tests": "Passed",
            "floors": "Passed",
            "comparison_compatibility": "Compatible",
            "regression": "Passed",
            "integration": "Unverified",
            "publication": "Pending",
        },
        "comparison_result": "Passed",
        "comparison_only": True,
        "promotion_eligible": False,
        "overall_passed": False,
        "repository": {"InstructionPercent": "68.288", "Passed": True},
    }
    resolution = {
        "run_id": VERIFIER.BASELINE_RUN_ID,
        "target_commit": VERIFIER.TARGET_COMMIT,
        "bundle_digest": VERIFIER.BASELINE_DIGEST,
        "provenance": "TransformedTargetComparison",
        "comparison_only": True,
    }
    removal_proof = {
        "candidate_commit": VERIFIER.CANDIDATE,
        "candidate_tree": VERIFIER.TREE,
        "target_original_commit": VERIFIER.TARGET_COMMIT,
        "target_original_tree": VERIFIER.BASELINE_TARGET_TREE,
        "target_tested_commit": VERIFIER.BASELINE_TESTED_COMMIT,
        "target_tested_tree": VERIFIER.BASELINE_TESTED_TREE,
        "target_inventory_digest": VERIFIER.TARGET_INVENTORY_DIGEST,
        "target_counters_digest": VERIFIER.TARGET_COUNTERS_DIGEST,
        "removed_modules": [
            {"module_path": ":core:bluetooth", "disposition": "RemovedFromCandidate"}
        ],
    }
    return capture, decision, resolution, removal_proof, "manifest-digest"


class CoverageRecordValidationTests(unittest.TestCase):
    def test_accepts_exact_comparison_only_candidate_records(self) -> None:
        self.assertEqual(VERIFIER.validate_coverage_records(*records()), [])

    def test_rejects_candidate_tree_mismatch(self) -> None:
        capture, decision, resolution, proof, digest = records()
        capture["git"]["source_tree"] = "0" * 40
        self.assertIn(
            "candidate coverage source identity mismatch",
            VERIFIER.validate_coverage_records(capture, decision, resolution, proof, digest),
        )

    def test_rejects_skipped_required_suite(self) -> None:
        capture, decision, resolution, proof, digest = records()
        capture["suites"][0]["skipped"] = 1
        self.assertIn(
            "a required candidate coverage suite contains skipped tests",
            VERIFIER.validate_coverage_records(capture, decision, resolution, proof, digest),
        )

    def test_rejects_failed_floor_or_regression_decision(self) -> None:
        capture, decision, resolution, proof, digest = records()
        decision["decisions"]["floors"] = "Failed"
        self.assertIn(
            "canonical decision state mismatch: floors",
            VERIFIER.validate_coverage_records(capture, decision, resolution, proof, digest),
        )

    def test_rejects_promotion_from_comparison_only_evidence(self) -> None:
        capture, decision, resolution, proof, digest = records()
        decision["promotion_eligible"] = True
        self.assertIn(
            "comparison-only decision incorrectly permits promotion or overall acceptance",
            VERIFIER.validate_coverage_records(capture, decision, resolution, proof, digest),
        )

    def test_rejects_altered_or_missing_module_removal_proof(self) -> None:
        capture, decision, resolution, proof, digest = records()
        proof["removed_modules"][0]["module_path"] = ":core:database"
        self.assertIn(
            "removed-module proof disposition mismatch",
            VERIFIER.validate_coverage_records(capture, decision, resolution, proof, digest),
        )

    def test_rejects_baseline_provenance_or_digest_mismatch(self) -> None:
        capture, decision, resolution, proof, digest = records()
        resolution["provenance"] = "ArchivedAcceptedRun"
        self.assertIn(
            "accepted baseline is not marked transformed-target comparison-only",
            VERIFIER.validate_coverage_records(capture, decision, resolution, proof, digest),
        )


def removed_module_records() -> tuple[dict, dict, dict, str, str]:
    _, _, _, proof, _ = records()
    baseline_index = {
        "provenance": "TransformedTargetComparison",
        "run_id": VERIFIER.BASELINE_RUN_ID,
        "bundle_digest": VERIFIER.BASELINE_DIGEST,
        "target_commit": VERIFIER.TARGET_COMMIT,
        "target_tree": VERIFIER.BASELINE_TARGET_TREE,
        "tested_commit": VERIFIER.BASELINE_TESTED_COMMIT,
        "tested_tree": VERIFIER.BASELINE_TESTED_TREE,
    }
    baseline_manifest = {
        "run_id": VERIFIER.BASELINE_RUN_ID,
        "purpose": "Comparison",
        "toolchain": {"android_gradle_plugin": "9.5.1"},
        "git": {
            "original_target_commit": VERIFIER.TARGET_COMMIT,
            "original_target_tree": VERIFIER.BASELINE_TARGET_TREE,
            "source_commit": VERIFIER.BASELINE_TESTED_COMMIT,
            "source_tree": VERIFIER.BASELINE_TESTED_TREE,
            "target_transform": {
                "tested_commit": VERIFIER.BASELINE_TESTED_COMMIT,
                "tested_tree": VERIFIER.BASELINE_TESTED_TREE,
            },
        },
    }
    return (
        proof,
        baseline_index,
        baseline_manifest,
        VERIFIER.TARGET_INVENTORY_DIGEST,
        VERIFIER.TARGET_COUNTERS_DIGEST,
    )


class RemovedModuleBindingTests(unittest.TestCase):
    def test_accepts_proof_bound_to_published_target_and_candidate(self) -> None:
        self.assertEqual(VERIFIER.validate_removed_module_binding(*removed_module_records()), [])

    def test_rejects_altered_tested_tree(self) -> None:
        proof, index, manifest, inventory, counters = removed_module_records()
        proof["target_tested_tree"] = "0" * 40
        self.assertIn(
            "removed-module proof is not bound to the published target artifacts",
            VERIFIER.validate_removed_module_binding(proof, index, manifest, inventory, counters),
        )

    def test_rejects_altered_published_inventory(self) -> None:
        proof, index, manifest, inventory, counters = removed_module_records()
        inventory = "0" * 64
        self.assertIn(
            "published target inventory or counters digest mismatch",
            VERIFIER.validate_removed_module_binding(proof, index, manifest, inventory, counters),
        )

    def test_rejects_incomplete_counter_binding(self) -> None:
        proof, index, manifest, inventory, counters = removed_module_records()
        proof["target_counters_digest"] = ""
        self.assertIn(
            "removed-module proof is not bound to the published target artifacts",
            VERIFIER.validate_removed_module_binding(proof, index, manifest, inventory, counters),
        )

    def test_rejects_wrong_original_target_in_index(self) -> None:
        proof, index, manifest, inventory, counters = removed_module_records()
        index["target_commit"] = "0" * 40
        self.assertIn(
            "published transformed-target index identity mismatch",
            VERIFIER.validate_removed_module_binding(proof, index, manifest, inventory, counters),
        )


def heap_manifest() -> dict:
    path = PACKET / "heap-api29-api35-20261203" / "heap-evidence-manifest.json"
    return json.loads(path.read_text(encoding="utf-8"))


class HeapEvidenceValidationTests(unittest.TestCase):
    def test_accepts_exact_candidate_heap_supplement(self) -> None:
        manifest = heap_manifest()
        self.assertEqual(
            VERIFIER.validate_heap_manifest(manifest, PACKET / "heap-api29-api35-20261203"),
            [],
        )

    def test_rejects_heap_candidate_identity_mismatch(self) -> None:
        manifest = copy.deepcopy(heap_manifest())
        manifest["candidate"]["tree"] = "0" * 40
        self.assertIn(
            "heap evidence candidate identity mismatch",
            VERIFIER.validate_heap_manifest(manifest, PACKET / "heap-api29-api35-20261203"),
        )

    def test_rejects_incomplete_checkpoint_set(self) -> None:
        manifest = copy.deepcopy(heap_manifest())
        manifest["runs"][0]["checkpoints"].pop()
        errors = VERIFIER.validate_heap_manifest(manifest, PACKET / "heap-api29-api35-20261203")
        self.assertTrue(any("run or checkpoint count mismatch" in error for error in errors))

    def test_rejects_altered_sanitized_report_digest(self) -> None:
        manifest = copy.deepcopy(heap_manifest())
        manifest["runs"][0]["checkpoints"][0]["inspectorOutputSha256"] = "0" * 64
        self.assertTrue(
            any(
                "sanitized heap output digest mismatch" in error
                for error in VERIFIER.validate_heap_manifest(
                    manifest, PACKET / "heap-api29-api35-20261203"
                )
            )
        )

    def test_rejects_unverified_device_cleanup(self) -> None:
        manifest = copy.deepcopy(heap_manifest())
        manifest["postCaptureCleanup"]["devices"][0]["absenceVerified"] = False
        self.assertIn(
            "isolated heap audit package cleanup is not verified on both devices",
            VERIFIER.validate_heap_manifest(manifest, PACKET / "heap-api29-api35-20261203"),
        )

    def test_accepts_exact_candidate_author_row_map(self) -> None:
        manifest = heap_manifest()
        with (PACKET / "heap-api29-api35-20261203" / "heap-evidence-row-map.csv").open(
            encoding="utf-8-sig", newline=""
        ) as stream:
            map_rows = list(VERIFIER.csv.DictReader(stream))
        with (PACKET / "t168-independent-review-response-template.csv").open(
            encoding="utf-8-sig", newline=""
        ) as stream:
            review_rows = list(VERIFIER.csv.DictReader(stream))
        self.assertEqual(VERIFIER.validate_heap_row_map(map_rows, review_rows, manifest), [])

    def test_rejects_row_map_source_mismatch(self) -> None:
        manifest = heap_manifest()
        with (PACKET / "heap-api29-api35-20261203" / "heap-evidence-row-map.csv").open(
            encoding="utf-8-sig", newline=""
        ) as stream:
            map_rows = list(VERIFIER.csv.DictReader(stream))
        with (PACKET / "t168-independent-review-response-template.csv").open(
            encoding="utf-8-sig", newline=""
        ) as stream:
            review_rows = list(VERIFIER.csv.DictReader(stream))
        map_rows[0]["candidate_source_sha256"] = "0" * 64
        self.assertIn(
            "heap author row map source binding mismatch: " + map_rows[0]["usage_id"],
            VERIFIER.validate_heap_row_map(map_rows, review_rows, manifest),
        )

    def test_rejects_row_map_run_not_in_manifest(self) -> None:
        manifest = heap_manifest()
        with (PACKET / "heap-api29-api35-20261203" / "heap-evidence-row-map.csv").open(
            encoding="utf-8-sig", newline=""
        ) as stream:
            map_rows = list(VERIFIER.csv.DictReader(stream))
        with (PACKET / "t168-independent-review-response-template.csv").open(
            encoding="utf-8-sig", newline=""
        ) as stream:
            review_rows = list(VERIFIER.csv.DictReader(stream))
        map_rows[0]["candidate_heap_run_ids"] = "missing-run"
        self.assertIn(
            "heap author row map run binding mismatch: " + map_rows[0]["usage_id"],
            VERIFIER.validate_heap_row_map(map_rows, review_rows, manifest),
        )

    def test_rejects_reviewer_disposition_in_author_row_map(self) -> None:
        manifest = heap_manifest()
        with (PACKET / "heap-api29-api35-20261203" / "heap-evidence-row-map.csv").open(
            encoding="utf-8-sig", newline=""
        ) as stream:
            map_rows = list(VERIFIER.csv.DictReader(stream))
        with (PACKET / "t168-independent-review-response-template.csv").open(
            encoding="utf-8-sig", newline=""
        ) as stream:
            review_rows = list(VERIFIER.csv.DictReader(stream))
        map_rows[0]["reviewer_disposition"] = "Accept"
        self.assertIn(
            "heap author row map contains a reviewer disposition: " + map_rows[0]["usage_id"],
            VERIFIER.validate_heap_row_map(map_rows, review_rows, manifest),
        )

    def test_accepts_manifest_bound_author_row_map(self) -> None:
        manifest = heap_manifest()
        path = PACKET / "heap-api29-api35-20261203" / "heap-evidence-row-map.csv"
        data = path.read_bytes()
        self.assertEqual(
            VERIFIER.validate_heap_row_map_binding(
                manifest["authorNavigationAid"], path.name, data, 15
            ),
            [],
        )

    def test_rejects_altered_author_row_map_digest(self) -> None:
        manifest = heap_manifest()
        path = PACKET / "heap-api29-api35-20261203" / "heap-evidence-row-map.csv"
        binding = copy.deepcopy(manifest["authorNavigationAid"])
        binding["sha256"] = "0" * 64
        self.assertIn(
            "heap author row map manifest binding mismatch",
            VERIFIER.validate_heap_row_map_binding(binding, path.name, path.read_bytes(), 15),
        )


def clipboard_manifest() -> dict:
    path = PACKET / VERIFIER.CLIPBOARD_DIR / "clipboard-evidence-manifest.json"
    return json.loads(path.read_text(encoding="utf-8"))


class ClipboardEvidenceValidationTests(unittest.TestCase):
    def test_accepts_exact_candidate_clipboard_receipts(self) -> None:
        manifest = clipboard_manifest()
        sources = {
            path: VERIFIER.git("show", f"{VERIFIER.CANDIDATE}:{path}")
            for path in VERIFIER.CLIPBOARD_SOURCE_HASHES
        }
        self.assertEqual(
            VERIFIER.validate_clipboard_manifest(
                manifest, PACKET / VERIFIER.CLIPBOARD_DIR, sources
            ),
            [],
        )

    def test_rejects_clipboard_candidate_tree_mismatch(self) -> None:
        manifest = clipboard_manifest()
        manifest["candidate"]["tree"] = "0" * 40
        self.assertIn(
            "clipboard evidence candidate identity mismatch",
            VERIFIER.validate_clipboard_manifest(manifest, PACKET / VERIFIER.CLIPBOARD_DIR),
        )

    def test_rejects_clipboard_source_not_from_frozen_candidate(self) -> None:
        manifest = clipboard_manifest()
        manifest["capture"]["sourceBindings"][0]["sha256"] = "0" * 64
        self.assertIn(
            "clipboard evidence source binding mismatch",
            VERIFIER.validate_clipboard_manifest(manifest, PACKET / VERIFIER.CLIPBOARD_DIR),
        )

    def test_rejects_changed_or_promoted_process_termination_outcome(self) -> None:
        manifest = clipboard_manifest()
        process_run = next(
            run for run in manifest["capture"]["runs"]
            if run["case"] == "process-termination"
        )
        process_run["expectedStatus"] = "Passed"
        self.assertIn(
            f"clipboard receipt outcome mismatch: {process_run['runId']}",
            VERIFIER.validate_clipboard_manifest(manifest, PACKET / VERIFIER.CLIPBOARD_DIR),
        )

    def test_rejects_missing_device_package_cleanup(self) -> None:
        manifest = clipboard_manifest()
        manifest["capture"]["postCaptureCleanup"]["allPackageAbsenceChecksPassed"] = False
        self.assertIn(
            "clipboard audit package cleanup is not verified on both devices",
            VERIFIER.validate_clipboard_manifest(manifest, PACKET / VERIFIER.CLIPBOARD_DIR),
        )


def independent_review_data() -> tuple[list[dict], list[dict], str, str, str]:
    with (PACKET / "t168-independent-review-response-template.csv").open(
        encoding="utf-8-sig", newline=""
    ) as stream:
        packet_rows = list(VERIFIER.csv.DictReader(stream))
    with (PACKET / VERIFIER.REVIEW_RESPONSE).open(encoding="utf-8-sig", newline="") as stream:
        review_rows = list(VERIFIER.csv.DictReader(stream))
    disposition = (PACKET / VERIFIER.REVIEW_DISPOSITION).read_text(encoding="utf-8")
    findings = (PACKET / VERIFIER.REVIEW_FINDINGS).read_text(encoding="utf-8")
    packet_digest = VERIFIER.hashlib.sha256((PACKET / "independent-review-packet.md").read_bytes()).hexdigest()
    return review_rows, packet_rows, disposition, findings, packet_digest


class IndependentReviewValidationTests(unittest.TestCase):
    def test_accepts_separate_candidate_bound_independent_review(self) -> None:
        self.assertEqual(VERIFIER.validate_independent_review_rows(*independent_review_data()), [])

    def test_accepts_review_artifact_manifest(self) -> None:
        self.assertEqual(VERIFIER.validate_independent_review_manifest(PACKET), [])

    def test_rejects_reviewer_edits_to_packet_owned_row_data(self) -> None:
        review, packet, disposition, findings, digest = independent_review_data()
        review[0]["candidate_source_sha256"] = "0" * 64
        self.assertIn(
            "independent reviewer changed packet-owned row data: " + packet[0]["usage_id"],
            VERIFIER.validate_independent_review_rows(review, packet, disposition, findings, digest),
        )

    def test_rejects_blank_reviewer_field(self) -> None:
        review, packet, disposition, findings, digest = independent_review_data()
        review[0]["reviewer_rationale"] = " "
        self.assertIn(
            "independent review response contains blank field: reviewer_rationale",
            VERIFIER.validate_independent_review_rows(review, packet, disposition, findings, digest),
        )

    def test_rejects_mismatched_disposition_tally(self) -> None:
        review, packet, disposition, findings, digest = independent_review_data()
        review[0]["reviewer_disposition"] = "Unresolved"
        self.assertIn(
            "independent review disposition tally mismatch",
            VERIFIER.validate_independent_review_rows(review, packet, disposition, findings, digest),
        )

    def test_rejects_review_bound_to_a_different_packet_hash(self) -> None:
        review, packet, disposition, findings, _ = independent_review_data()
        self.assertIn(
            "independent review disposition is not bound to candidate and reviewed packet",
            VERIFIER.validate_independent_review_rows(review, packet, disposition, findings, "0" * 64),
        )


if __name__ == "__main__":
    unittest.main()
