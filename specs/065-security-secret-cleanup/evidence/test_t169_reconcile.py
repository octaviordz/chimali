import importlib.util
import pathlib
import unittest
from collections import Counter

MODULE_PATH = pathlib.Path(__file__).with_name('t169-reconcile.py')
spec = importlib.util.spec_from_file_location('t169_reconcile', MODULE_PATH)
reconcile = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reconcile)


class C90OwnerReconciliationTests(unittest.TestCase):
    def setUp(self):
        self.baseline = []
        self.rows = []
        self.blobs = {}
        for i in range(348):
            uid = f'U-{i:03d}'
            path = f'source/{i:03d}.kt'
            digest = f'candidate-hash-{i}'
            baseline = {
                'usage_id': uid, 'source_path': path,
                'candidate_source_sha256': digest,
                'effective_disposition': 'Unresolved',
                'evidence_link': 'baseline.csv', 'applicability': 'retained limits',
            }
            row = {
                'usage_id': uid, 'source_path': path,
                'candidate_commit': reconcile.CANDIDATE_COMMIT,
                'candidate_tree': reconcile.CANDIDATE_TREE,
                'candidate_source_sha256': digest,
                'baseline_source_sha256': digest,
                'prior_disposition': 'Unresolved',
                'effective_disposition': 'Unresolved',
                'source_status': 'unchanged', 'decision_required': 'true',
            }
            self.baseline.append(baseline)
            self.rows.append(row)
            self.blobs[path] = digest

    def test_valid_348_owner_register(self):
        reconcile.validate_owner_rows(self.rows, self.baseline, self.blobs)

    def test_rejects_omitted_owner(self):
        with self.assertRaisesRegex(ValueError, 'exactly the 348'):
            reconcile.validate_owner_rows(self.rows[:-1], self.baseline, self.blobs)

    def test_rejects_duplicate_owner(self):
        broken = self.rows[:-1] + [dict(self.rows[0])]
        with self.assertRaisesRegex(ValueError, 'empty or duplicate usage_id'):
            reconcile.validate_owner_rows(broken, self.baseline, self.blobs)

    def test_rejects_stale_candidate_hash(self):
        self.rows[0]['candidate_source_sha256'] = 'stale'
        with self.assertRaisesRegex(ValueError, 'source path/hash mismatch'):
            reconcile.validate_owner_rows(self.rows, self.baseline, self.blobs)

    def test_rejects_automatic_disposition_upgrade(self):
        self.rows[0]['effective_disposition'] = 'Accepted with limitations'
        with self.assertRaisesRegex(ValueError, 'automatic disposition upgrade'):
            reconcile.validate_owner_rows(self.rows, self.baseline, self.blobs)

    def test_changed_source_requires_pending_reassessment(self):
        self.rows[0]['candidate_source_sha256'] = 'new-hash'
        self.blobs['source/000.kt'] = 'new-hash'
        self.rows[0]['source_status'] = 'changed'
        self.rows[0]['effective_disposition'] = 'Pending source reassessment'
        reconcile.validate_owner_rows(self.rows, self.baseline, self.blobs)
        self.rows[0]['effective_disposition'] = 'Unresolved'
        with self.assertRaisesRegex(ValueError, 'changed source was not kept pending'):
            reconcile.validate_owner_rows(self.rows, self.baseline, self.blobs)

    def test_removed_source_requires_decision(self):
        self.baseline[0]['candidate_source_sha256'] = ''
        self.rows[0]['baseline_source_sha256'] = ''
        self.rows[0]['candidate_source_sha256'] = ''
        self.rows[0]['source_status'] = 'still removed'
        self.rows[0]['effective_disposition'] = 'Pending source reassessment'
        self.rows[0]['decision_required'] = 'true'
        self.blobs['source/000.kt'] = ''
        reconcile.validate_owner_rows(self.rows, self.baseline, self.blobs)
        self.rows[0]['decision_required'] = 'false'
        with self.assertRaisesRegex(ValueError, 'decision worklist classification mismatch'):
            reconcile.validate_owner_rows(self.rows, self.baseline, self.blobs)

    def test_rejects_unexpected_inventory_record_count(self):
        baseline = [{'record_type': 'addition', 'record_id': str(i), 'candidate_sha256': f'h{i}'} for i in range(25)] + [
            {'record_type': 'removal', 'record_id': str(i), 'candidate_sha256': f'r{i}'} for i in range(6)]
        rows = []
        hashes = {}
        for i, prior in enumerate(baseline):
            path = f'p{i}'
            hashes[path] = f'current{i}'
            rows.append({'record_type': prior['record_type'], 'record_id': prior['record_id'],
                         'source_path': path, 'baseline_source_sha256': prior['candidate_sha256'],
                         'candidate_source_sha256': hashes[path], 'candidate_commit': reconcile.CANDIDATE_COMMIT,
                         'candidate_tree': reconcile.CANDIDATE_TREE})
        reconcile.validate_inventory(rows, baseline, Counter({'addition': 25, 'removal': 6}), hashes)
        with self.assertRaisesRegex(ValueError, 'six removals and 25 additions'):
            reconcile.validate_inventory(rows[:-1], baseline, Counter({'addition': 25, 'removal': 6}), hashes)

    def test_rejects_duplicate_inventory_records(self):
        baseline = [{'record_type': 'addition', 'record_id': str(i), 'candidate_sha256': f'h{i}'} for i in range(25)] + [
            {'record_type': 'removal', 'record_id': str(i), 'candidate_sha256': f'r{i}'} for i in range(6)]
        rows = []
        hashes = {}
        for i, prior in enumerate(baseline):
            path = f'p{i}'
            hashes[path] = f'current{i}'
            rows.append({'record_type': prior['record_type'], 'record_id': prior['record_id'],
                         'source_path': path, 'baseline_source_sha256': prior['candidate_sha256'],
                         'candidate_source_sha256': hashes[path], 'candidate_commit': reconcile.CANDIDATE_COMMIT,
                         'candidate_tree': reconcile.CANDIDATE_TREE})
        duplicate = rows[:-1] + [dict(rows[0])]
        with self.assertRaisesRegex(ValueError, 'duplicate inventory'):
            reconcile.validate_inventory(duplicate, baseline, Counter({'addition': 25, 'removal': 6}), hashes)

    def test_rejects_omitted_changed_source(self):
        with self.assertRaisesRegex(ValueError, 'exactly nine'):
            reconcile.validate_changed_files([{'path': f'p{i}'} for i in range(8)])

    def test_rejects_incomplete_mapping_discrepancies(self):
        with self.assertRaisesRegex(ValueError, 'incomplete'):
            reconcile.validate_mappings([{'usage_id': next(iter(reconcile.MAPPING_DISCREPANCIES))}])

    def test_rejects_altered_historical_mapping(self):
        rows = [{'usage_id': uid, 'expected_candidate_path': paths[0], 'canonical_historical_path': paths[1]}
                for uid, paths in reconcile.MAPPING_DISCREPANCIES.items()]
        rows[0]['canonical_historical_path'] = 'unexpected/path'
        with self.assertRaisesRegex(ValueError, 'path changed'):
            reconcile.validate_mappings(rows)


if __name__ == '__main__':
    unittest.main()
