from __future__ import annotations

import copy
import csv
import hashlib
import importlib.util
import io
import json
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
SPEC = importlib.util.spec_from_file_location(
    "inventory_path_reconciliation",
    HERE / "verify-inventory-path-reconciliation.py",
)
assert SPEC and SPEC.loader
VERIFIER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VERIFIER)

MANIFEST_BYTES = (HERE / "inventory-path-reconciliation.json").read_bytes()
MANIFEST = json.loads(MANIFEST_BYTES)
INVENTORY_BYTES = (REPO / MANIFEST["candidate"]["inventory_path"]).read_bytes()
REVIEW_BYTES = (REPO / MANIFEST["review"]["response_path"]).read_bytes()


class InventoryPathReconciliationTest(unittest.TestCase):
    def verify(self, manifest=None, inventory=None, review=None):
        return VERIFIER.verify_payload(
            REPO,
            copy.deepcopy(MANIFEST if manifest is None else manifest),
            INVENTORY_BYTES if inventory is None else inventory,
            REVIEW_BYTES if review is None else review,
        )

    def test_exact_candidate_crosswalk_passes(self):
        self.assertEqual([], self.verify())

    def test_altered_candidate_commit_is_rejected(self):
        manifest = copy.deepcopy(MANIFEST)
        manifest["candidate"]["commit"] = "0" * 40
        self.assertTrue(any("candidate commit" in e for e in self.verify(manifest)))

    def test_altered_candidate_tree_is_rejected(self):
        manifest = copy.deepcopy(MANIFEST)
        manifest["candidate"]["tree"] = "0" * 40
        self.assertTrue(any("candidate tree" in e for e in self.verify(manifest)))

    def test_inventory_byte_change_is_rejected(self):
        self.assertTrue(any("inventory digest" in e for e in self.verify(inventory=INVENTORY_BYTES + b" ")))

    def test_altered_current_path_is_rejected(self):
        manifest = copy.deepcopy(MANIFEST)
        manifest["mappings"][0]["candidate_path"] = "missing/CredentialBoundHmacDeriverZeroingTest.kt"
        self.assertTrue(any("candidate_path differs" in e for e in self.verify(manifest)))

    def test_altered_source_digest_is_rejected(self):
        inventory = json.loads(INVENTORY_BYTES)
        target = next(
            file
            for file in inventory["files"]
            if file["path"] == MANIFEST["mappings"][1]["candidate_path"]
        )
        target["sha256"] = "0" * 64
        inventory_bytes = json.dumps(inventory, separators=(",", ":")).encode()
        manifest = copy.deepcopy(MANIFEST)
        manifest["candidate"]["inventory_sha256"] = hashlib.sha256(inventory_bytes).hexdigest()
        errors = self.verify(manifest, inventory=inventory_bytes)
        self.assertTrue(any("candidate inventory path/hash mismatch" in e for e in errors))

    def test_missing_mapping_is_rejected(self):
        manifest = copy.deepcopy(MANIFEST)
        manifest["mappings"].pop()
        self.assertTrue(any("each pinned usage exactly once" in e for e in self.verify(manifest)))

    def test_reviewer_disposition_cannot_be_added_to_author_crosswalk(self):
        manifest = copy.deepcopy(MANIFEST)
        manifest["mappings"][0]["reviewer_disposition"] = "Accepted with limitations"
        self.assertTrue(any("must not add reviewer outcomes" in e for e in self.verify(manifest)))

    def test_legacy_inventory_description_is_bound_and_reported(self):
        manifest = copy.deepcopy(MANIFEST)
        manifest["mappings"][1]["observed_inventory_symbol"] = "CredentialBoundHmacDeriver"
        self.assertTrue(any("observed_inventory_symbol differs" in e for e in self.verify(manifest)))

    def test_reviewer_csv_row_must_keep_its_historical_path(self):
        rows = list(csv.DictReader(io.StringIO(REVIEW_BYTES.decode("utf-8-sig"))))
        for row in rows:
            if row["usage_id"] == "U-FIDO-HMAC-PROCESSOR-OWNER-001":
                row["candidate_source_path"] = MANIFEST["mappings"][1]["candidate_path"]
        output = io.StringIO(newline="")
        writer = csv.DictWriter(output, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        data = output.getvalue().encode()
        manifest = copy.deepcopy(MANIFEST)
        manifest["review"]["response_sha256"] = hashlib.sha256(data).hexdigest()
        self.assertTrue(any("historical path/disposition assertion mismatch" in e for e in self.verify(manifest, review=data)))

    def test_missing_reviewed_usage_row_is_rejected(self):
        rows = list(csv.DictReader(io.StringIO(REVIEW_BYTES.decode("utf-8-sig"))))
        rows = [row for row in rows if row["usage_id"] != "U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001"]
        output = io.StringIO(newline="")
        writer = csv.DictWriter(output, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        data = output.getvalue().encode()
        manifest = copy.deepcopy(MANIFEST)
        manifest["review"]["response_sha256"] = hashlib.sha256(data).hexdigest()
        self.assertTrue(any("reviewer CSV row must exist exactly once" in e for e in self.verify(manifest, review=data)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
