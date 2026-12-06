import hashlib
import importlib.util
import json
import pathlib
import sys
import tempfile
import unittest


VERIFIER_PATH = pathlib.Path(__file__).with_name("verify-packet.py")
SPEC = importlib.util.spec_from_file_location("t168_packet_verifier", VERIFIER_PATH)
VERIFIER = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.dont_write_bytecode = True
SPEC.loader.exec_module(VERIFIER)


class ClipboardManifestVerifierTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.temp.name)
        self.receipt = self.root / "run" / "receipt.json"
        self.receipt.parent.mkdir()
        self.receipt.write_text('{"synthetic":true}\n', encoding="utf-8")
        digest = hashlib.sha256(self.receipt.read_bytes()).hexdigest()
        self.manifest = {
            "candidate": {"commit": VERIFIER.COMMIT, "tree": VERIFIER.TREE},
            "runs": [{
                "receipt": "run/receipt.json",
                "receipt_sha256": digest,
                "controller_sha256": sorted(VERIFIER.CLIPBOARD_CONTROLLER_HASHES)[0],
                "classifier_sha256": sorted(VERIFIER.CLIPBOARD_CLASSIFIER_HASHES)[0],
            }],
        }
        self.manifest_path = self.root / "manifest.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_manifest(self):
        self.manifest_path.write_text(json.dumps(self.manifest), encoding="utf-8")
        return VERIFIER.validate_clipboard_manifest(self.manifest_path)

    def test_accepts_candidate_bound_receipt_and_known_harness(self):
        self.assertEqual([], self.write_manifest())

    def test_rejects_altered_candidate_identity(self):
        self.manifest["candidate"]["tree"] = "0" * 40
        self.assertTrue(any("candidate commit/tree mismatch" in e for e in self.write_manifest()))

    def test_rejects_altered_packet_receipt_digest(self):
        self.manifest["runs"][0]["receipt_sha256"] = "0" * 64
        self.assertTrue(any("packet receipt digest mismatch" in e for e in self.write_manifest()))

    def test_rejects_receipt_path_escape(self):
        self.manifest["runs"][0]["receipt"] = "../outside.json"
        self.assertTrue(any("escapes manifest directory" in e for e in self.write_manifest()))

    def test_rejects_unknown_controller_digest(self):
        self.manifest["runs"][0]["controller_sha256"] = "f" * 64
        self.assertTrue(any("unrecognized controller_sha256" in e for e in self.write_manifest()))


if __name__ == "__main__":
    unittest.main()
