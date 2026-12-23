from __future__ import annotations

import hashlib
import unittest

from verify_preservation import check_before_invocation


class PreservationGateTests(unittest.TestCase):
    def test_matching_pins_allow_original_verifier_invocation(self) -> None:
        verifier = b"reviewed verifier"
        manifest = b"reviewed manifest"
        invoked = []
        check_before_invocation(
            verifier,
            manifest,
            expected_verifier=hashlib.sha256(verifier).hexdigest(),
            expected_manifest=hashlib.sha256(manifest).hexdigest(),
            invoke_original=lambda: invoked.append(True),
        )
        self.assertEqual([True], invoked)

    def test_modified_verifier_is_rejected_before_invocation(self) -> None:
        invoked = []
        with self.assertRaisesRegex(ValueError, "original verifier digest mismatch"):
            check_before_invocation(
                b"modified verifier",
                b"expected manifest",
                expected_verifier=hashlib.sha256(b"original verifier").hexdigest(),
                expected_manifest=hashlib.sha256(b"expected manifest").hexdigest(),
                invoke_original=lambda: invoked.append(True),
            )
        self.assertEqual([], invoked)

    def test_modified_manifest_is_rejected_before_invocation(self) -> None:
        invoked = []
        verifier = b"reviewed verifier"
        with self.assertRaisesRegex(ValueError, "original manifest digest mismatch"):
            check_before_invocation(
                verifier,
                b"modified manifest",
                expected_verifier=hashlib.sha256(verifier).hexdigest(),
                expected_manifest=hashlib.sha256(b"original manifest").hexdigest(),
                invoke_original=lambda: invoked.append(True),
            )
        self.assertEqual([], invoked)

    def test_observed_current_verifier_differs_from_reviewer_pinned_original(self) -> None:
        with self.assertRaisesRegex(ValueError, "original verifier digest mismatch"):
            check_before_invocation(
                b"current modified verifier",
                b"current manifest",
                expected_verifier="18b641fd1c7f669c9ce124a42c1a34ee6caeaa80ec907f1b0a4dd76d05e1f576",
                expected_manifest=hashlib.sha256(b"current manifest").hexdigest(),
            )


if __name__ == "__main__":
    unittest.main()
