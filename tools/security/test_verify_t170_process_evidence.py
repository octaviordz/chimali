import hashlib
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from verify_t170_process_evidence import HARNESS_FILES, VerificationError, verify_bundle


class T170ProcessEvidenceVerifierTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.repo = Path(self.temp.name)
        self.evidence = self.repo / "evidence"
        self.evidence.mkdir()
        self._git("init", "-q")
        self._git("config", "user.email", "t170-test@example.invalid")
        self._git("config", "user.name", "T170 verifier test")
        (self.repo / "src.txt").write_text("candidate source\n", encoding="utf-8")
        for relative in HARNESS_FILES:
            path = self.repo / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("harness\n", encoding="utf-8")
        (self.evidence / "review-response-template.csv").write_text(
            "review_item_id,candidate_commit,candidate_tree,review_question,reviewer_disposition,reviewer_evidence_adequacy,reviewer_limitations,reviewer_rationale\n"
            "T170-PROCESS-INTERRUPTION-C90,c,t,q,,,,\n", encoding="utf-8")
        (self.evidence / "build-gradle.log").write_text("BUILD SUCCESSFUL\n", encoding="utf-8")
        self._git("add", "src.txt")
        self._git("commit", "-q", "-m", "fixture")
        self.commit = self._git("rev-parse", "HEAD")
        self.tree = self._git("rev-parse", "HEAD^{tree}")
        self.target_apk = self.repo / "target.apk"
        self.observer_apk = self.repo / "observer.apk"
        self.target_apk.write_bytes(b"fresh target APK")
        self.observer_apk.write_bytes(b"fresh observer APK")
        self._write_bundle()

    def tearDown(self):
        self.temp.cleanup()

    def _git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, text=True).strip()

    @staticmethod
    def _sha(path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    def _write_bundle(self, *, deadline_observation=31_200, include_build=True, target_digest=None):
        build_path = self.evidence / "build-provenance.json"
        if build_path.exists():
            build_path.unlink()
        target_sha = target_digest or self._sha(self.target_apk)
        build = {
            "schemaVersion": 1,
            "candidateCommit": self.commit,
            "candidateTree": self.tree,
            "candidateProductInputsExact": True,
            "buildExitCode": 0,
            "gradleVersion": "9.6.0",
            "jdkVersion": "25.0.4",
            "buildStartedUtc": "2026-12-12T20:00:00Z",
            "buildFinishedUtc": "2026-12-12T20:02:00Z",
            "inputs": {
                "src.txt": {
                    "sha256": self._sha(self.repo / "src.txt"),
                    "gitBlob": self._git("rev-parse", f"{self.commit}:src.txt"),
                }
            },
            "harnessInputs": {
                relative: self._sha(self.repo / relative) for relative in HARNESS_FILES
            },
            "buildLog": {"path": "build-gradle.log", "sha256": self._sha(self.evidence / "build-gradle.log")},
            "artifacts": {
                "targetApk": {"path": "target.apk", "sha256": target_sha, "bytes": self.target_apk.stat().st_size},
                "observerApk": {"path": "observer.apk", "sha256": self._sha(self.observer_apk), "bytes": self.observer_apk.stat().st_size},
            },
        }
        if include_build:
            build_path.write_text(json.dumps(build), encoding="utf-8")
        build_digest = self._sha(build_path) if include_build else "0" * 64
        self.runs = []
        for case, run_id in (("process-termination", "ordinary-kill"), ("process-death", "force-stop")):
            receipt = {
                "runId": run_id,
                "case": case,
                "candidateCommit": self.commit,
                "candidateTree": self.tree,
                "buildReceiptSha256": build_digest,
                "targetApkSha256": target_sha,
                "observerApkSha256": self._sha(self.observer_apk),
                "device": {"serial": "2ac6876", "model": "Mi A2", "sdk": 29, "physical": True, "fingerprint": "xiaomi/jasmine/jasmine_sprout:10/test"},
                "emptyClipboardPreflight": {"schemaVersion": 2, "runId": run_id, "observerRunId": run_id, "elapsedRealtimeMs": 90, "cleanupOutcome": "not-requested", "capabilityControl": "not-run", "classification": "absent", "windowFocused": True, "deviceLocked": False, "noClipboardMutation": True},
                "runnerReceipt": {
                    "case": case,
                    "waitPastScheduledDeadline": True,
                    "scheduledDeadlineObserved": True,
                    "timingVerification": "Verified",
                    "targetPidBeforeCase": 100 if case == "process-termination" else 101,
                    "targetPidDuringObservation": None,
                    "observerPid": 200 if case == "process-termination" else 201,
                    "targetBackgroundConfirmed": case == "process-termination",
                    "targetProcessKillRequested": case == "process-termination",
                    "targetProcessKilled": case == "process-termination",
                    "targetForceStopped": case == "process-death",
                    "targetTerminationMethod": "AmKillBackgroundProcess" if case == "process-termination" else "ForceStop",
                    "targetReady": {"runId": run_id, "publication": "MetadataConfirmed", "publicationElapsedMs": 100, "scheduledElapsedMs": 30_100},
                    "observation": {"elapsedRealtimeMs": deadline_observation, "classification": "marker-match", "sensitiveFlag": True},
                    "terminalOutcomeStatus": "NoTerminalOutcomeObserved",
                    "attemptOutcomeObserved": False,
                    "syntheticMarkerCleanupStatus": "verified-absent-after-clear-request",
                    "testCleanup": {"cleanupOutcome": "clear-request-submitted", "classification": "absent"},
                    "cleanupSucceeded": True,
                },
            }
            raw_path = self.evidence / f"raw-{run_id}.json"
            raw_receipt = receipt["runnerReceipt"]
            raw_receipt["runId"] = run_id
            raw_path.write_text(json.dumps(raw_receipt), encoding="utf-8")
            console_path = self.evidence / f"console-{run_id}.txt"
            console_path.write_text("run complete\n", encoding="utf-8")
            envelope = {
                "runId": run_id,
                "case": case,
                "candidateCommit": self.commit,
                "candidateTree": self.tree,
                "buildReceiptSha256": build_digest,
                "targetApkSha256": target_sha,
                "observerApkSha256": self._sha(self.observer_apk),
                "device": {"serial": "2ac6876", "model": "Mi A2", "sdk": 29, "physical": True, "fingerprint": "xiaomi/jasmine/jasmine_sprout:10/test"},
                "emptyClipboardPreflight": {"schemaVersion": 2, "runId": run_id, "observerRunId": run_id, "elapsedRealtimeMs": 90, "cleanupOutcome": "not-requested", "capabilityControl": "not-run", "classification": "absent", "windowFocused": True, "deviceLocked": False, "noClipboardMutation": True},
                "harnessInputs": {relative: self._sha(self.repo / relative) for relative in HARNESS_FILES},
                "rawRunnerReceipt": {"path": raw_path.name, "sha256": self._sha(raw_path)},
                "consoleLog": {"path": console_path.name, "sha256": self._sha(console_path)},
                "installedPackages": {
                    "target": {"packageName": "com.chimali.clipboardaudit", "localApkSha256": target_sha, "deviceApkSha256": target_sha},
                    "observer": {"packageName": "com.chimali.clipboardaudit.test", "localApkSha256": self._sha(self.observer_apk), "deviceApkSha256": self._sha(self.observer_apk)},
                },
                "teardown": {"packagesUninstalledAndAbsent": True},
                "runnerReceipt": raw_receipt,
            }
            path = self.evidence / f"run-{run_id}.json"
            path.write_text(json.dumps(envelope), encoding="utf-8")
            self.runs.append(path)

    def test_accepts_exact_build_and_two_post_deadline_observations(self):
        report = verify_bundle(self.repo, self.evidence, expected_commit=self.commit, expected_tree=self.tree, required_inputs={"src.txt"})
        self.assertEqual(report["runCount"], 2)

    def test_rejects_missing_build_receipt(self):
        self._write_bundle(include_build=False)
        with self.assertRaisesRegex(VerificationError, "build-provenance"):
            verify_bundle(self.repo, self.evidence, expected_commit=self.commit, expected_tree=self.tree, required_inputs={"src.txt"})

    def test_rejects_stale_or_mismatched_apk(self):
        self._write_bundle(target_digest="0" * 64)
        with self.assertRaisesRegex(VerificationError, "APK digest"):
            verify_bundle(self.repo, self.evidence, expected_commit=self.commit, expected_tree=self.tree, required_inputs={"src.txt"})

    def test_rejects_pre_deadline_observation(self):
        self._write_bundle(deadline_observation=30_099)
        with self.assertRaisesRegex(VerificationError, "before the scheduled deadline"):
            verify_bundle(self.repo, self.evidence, expected_commit=self.commit, expected_tree=self.tree, required_inputs={"src.txt"})

    def test_rejects_wrong_cleanup_deadline(self):
        self._write_bundle()
        envelope = json.loads(self.runs[0].read_text(encoding="utf-8"))
        envelope["runnerReceipt"]["targetReady"]["scheduledElapsedMs"] += 1
        envelope["runnerReceipt"]["observation"]["elapsedRealtimeMs"] += 1
        raw = self.evidence / envelope["rawRunnerReceipt"]["path"]
        raw.write_text(json.dumps(envelope["runnerReceipt"]), encoding="utf-8")
        envelope["rawRunnerReceipt"]["sha256"] = self._sha(raw)
        self.runs[0].write_text(json.dumps(envelope), encoding="utf-8")
        with self.assertRaisesRegex(VerificationError, "not exactly 30 seconds"):
            verify_bundle(self.repo, self.evidence, expected_commit=self.commit, expected_tree=self.tree, required_inputs={"src.txt"})

    def test_rejects_missing_empty_clipboard_preflight(self):
        self._write_bundle()
        record = json.loads(self.runs[0].read_text(encoding="utf-8"))
        record["emptyClipboardPreflight"]["classification"] = "replaced"
        self.runs[0].write_text(json.dumps(record), encoding="utf-8")
        with self.assertRaisesRegex(VerificationError, "empty-clipboard preflight"):
            verify_bundle(self.repo, self.evidence, expected_commit=self.commit, expected_tree=self.tree, required_inputs={"src.txt"})

    def test_rejects_cross_run_or_mutating_preflight_receipt(self):
        for field, value in (("observerRunId", "another-run"), ("cleanupOutcome", "clear-request-submitted"), ("capabilityControl", "marker-match")):
            with self.subTest(field=field):
                self._write_bundle()
                record = json.loads(self.runs[0].read_text(encoding="utf-8"))
                record["emptyClipboardPreflight"][field] = value
                self.runs[0].write_text(json.dumps(record), encoding="utf-8")
                with self.assertRaisesRegex(VerificationError, "empty-clipboard preflight"):
                    verify_bundle(self.repo, self.evidence, expected_commit=self.commit, expected_tree=self.tree, required_inputs={"src.txt"})

    def test_accepts_legacy_preflight_shape_for_sealed_t176_receipts(self):
        self._write_bundle()
        for path in self.runs:
            record = json.loads(path.read_text(encoding="utf-8"))
            record["emptyClipboardPreflight"] = {
                "classification": "absent", "windowFocused": True,
                "deviceLocked": False, "noClipboardMutation": True,
            }
            path.write_text(json.dumps(record), encoding="utf-8")
        report = verify_bundle(self.repo, self.evidence, expected_commit=self.commit, expected_tree=self.tree, required_inputs={"src.txt"})
        self.assertEqual(report["runCount"], 2)

    def test_rejects_candidate_source_drift(self):
        (self.repo / "src.txt").write_text("changed after build\n", encoding="utf-8")
        with self.assertRaisesRegex(VerificationError, "build input digest mismatch"):
            verify_bundle(self.repo, self.evidence, expected_commit=self.commit, expected_tree=self.tree, required_inputs={"src.txt"})

    def test_rejects_trailing_reviewer_template_field(self):
        template = self.evidence / "review-response-template.csv"
        template.write_text(template.read_text(encoding="utf-8").replace("q,,,,", "q,,,,,"), encoding="utf-8")
        with self.assertRaisesRegex(VerificationError, "malformed row or trailing field"):
            verify_bundle(self.repo, self.evidence, expected_commit=self.commit, expected_tree=self.tree, required_inputs={"src.txt"})


if __name__ == "__main__":
    unittest.main()
