import unittest

from verify_erratum import validate_binding


class SourceBindingValidationTest(unittest.TestCase):
    def test_rejects_blob_identifier_substituted_for_sha256(self):
        source = b"candidate source bytes"
        blob = "5c60dc35a62edc4db22c30ad94e1051ddce0f40a"
        with self.assertRaisesRegex(ValueError, "sha256"):
            validate_binding(blob, blob, source, expected_blob=blob)

    def test_accepts_independent_git_blob_and_sha256_values(self):
        import hashlib

        source = b"candidate source bytes"
        blob = "5c60dc35a62edc4db22c30ad94e1051ddce0f40a"
        validate_binding(blob, hashlib.sha256(source).hexdigest(), source, expected_blob=blob)


if __name__ == "__main__":
    unittest.main()
