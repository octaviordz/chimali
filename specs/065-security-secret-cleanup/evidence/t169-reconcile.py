"""Build and verify a candidate-specific owner reconciliation without decisions."""
from __future__ import annotations

import csv
import hashlib
import json
import pathlib
import subprocess
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[3]
EVIDENCE = pathlib.Path(__file__).resolve().parent
OUT = EVIDENCE / 't169-c90dcff6-20261212'
BASELINE = OUT / 'baseline-8183b9d'
OWNER_INPUT = BASELINE / 't168-owner-reconciliation.csv'
INVENTORY_INPUT = BASELINE / 't168-inventory-reconciliation.csv'
BASELINE_COMMIT = '8183b9d82ccbdf10c6b9038c3122b7ab11a9538c'
BASELINE_TREE = '67efb19350ce8e2a4756e737172fd591515b3507'
CANDIDATE_COMMIT = 'c90dcff66996510ae0f74a2b2fbf94654fe0fc55'
CANDIDATE_TREE = 'fac6ddcd75d9f2b6b84023a50e7e010af0a956e2'
INVENTORY_PATH = 'specs/065-security-secret-cleanup/source-inventory.json'
OWNER_OUTPUT = OUT / 't168-owner-reconciliation-c90dcff6.csv'
INVENTORY_OUTPUT = OUT / 't168-inventory-reconciliation-c90dcff6.csv'
CHANGED_OUTPUT = OUT / 't169-c90-changed-source-assessment.csv'
MAPPING_OUTPUT = OUT / 't169-c90-historical-mapping-discrepancies.csv'
WORKLIST_OUTPUT = OUT / 't169-c90-owner-decision-worklist.csv'
SUMMARY_OUTPUT = OUT / 't169-c90-reconciliation-summary.json'
OUTPUT_MANIFEST = OUT / 'SHA256SUMS.txt'

MAPPING_DISCREPANCIES = {
    'U-APP-DIAGNOSTIC-VAULT-R8-001': ('app/proguard-rules-diagnostic-vault.pro', ''),
    'U-CLIP-OBSERVER-TEST-MANIFEST-001': (
        'app/src/androidTestClipboardAudit/AndroidManifest.xml',
        'app/src/clipboardAuditAndroidTest/AndroidManifest.xml'),
    'U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001': (
        'macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt',
        'feature/fido2/src/macrobenchmark/kotlin/com/chimali/fido2/performance/CredentialListScrollBenchmark.kt'),
    'U-FIDO-HMAC-PROCESSOR-OWNER-001': (
        'feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/CredentialBoundHmacDeriver.kt',
        'feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessor.kt'),
}

CHANGE_ASSESSMENTS = {
    'app/src/androidTest/java/com/chimali/security/ClipboardObserverActivity.java': (
        'Adds observer controls for missing/false EXTRA_IS_SENSITIVE and records metadata-key presence; synthetic observer only.',
        'U-CLIP-OBSERVER-ACTIVITY-001', 'Reassess changed observer owner; does not prove app cleanup or platform history.'),
    'app/src/androidTest/kotlin/com/chimali/security/ClipboardObserverIsolationTest.kt': (
        'Adds missing/false-sensitive negative controls and validates presence/type of observer metadata fields.',
        'U-CLIP-OBSERVER-ISOLATION-TEST-001', 'Reassess changed observer test owner; test controls are not product-runtime acceptance.'),
    'app/src/main/kotlin/com/chimali/navigation/AppNavGraph.kt': (
        'Delegates route-flow creation and selected-route persistence to helpers extracted into AppRoutingState.kt.',
        'U-APP-NAV-PREFERENCES-001', 'Changed production owner; review exact helper delegation and retain storage/runtime limits.'),
    'app/src/main/kotlin/com/chimali/navigation/AppRoutingState.kt': (
        'Adds DataStore routing projection with corruption fallback and a copied selected-route update helper.',
        'U-APP-ROUTING-PROJECTION-001', 'Changed production owner; row-specific review required for projection, error and buffer ownership.'),
    'app/src/test/kotlin/com/chimali/navigation/AppRoutingTest.kt': (
        'Adds synthetic payload non-retention, corruption fallback, read failure/cancellation, and copied-update failure tests.',
        'U-APP-ROUTING-PROJECTION-001', 'Supporting host tests only; does not independently accept the changed production owner.'),
    'core/common/src/androidDeviceTest/kotlin/com/chimali/core/common/datastore/EncryptionWrapperTest.kt': (
        'Uses a unique isolated AndroidKeyStore alias and synthetic marker; verifies key deletion and clears test buffers.',
        'U-KEY-DATASTORE-WRAPPER-DEVICE-TEST-001', 'Changed device-test owner; device evidence and alias cleanup require row-specific review.'),
    'core/common/src/commonTest/kotlin/com/chimali/core/common/datastore/UserPreferencesDataStoreTest.kt': (
        'Adds failure/cancellation coverage for route updates and verifies previously committed synthetic payload is preserved.',
        'U-PREF-DATASTORE-001', 'Supporting common test; no direct canonical test-file row, so retain as related evidence only.'),
    'core/security/src/androidHostTest/kotlin/com/chimali/core/security/api/HdkTypesOwnershipTest.kt': (
        'New host suite checks private scalar/factor erasure, redacted toString, and preservation of public-point bytes.',
        'U-SEC-HDK-TYPES-API-001', 'New test source; source-inventory mapping is absent and must not be auto-added or accepted.'),
    'feature/vault/src/androidTest/java/com/chimali/feature/vault/ui/VaultListScreenTest.kt': (
        'Adds clipboard publication timing/status and synthetic correlation metadata for scheduled cleanup observation.',
        'U-VAULT-LIST-RENDERING-TEST-001', 'Changed test owner; test instrumentation does not replace independent clipboard lifecycle review.'),
}


def read_csv(path: pathlib.Path) -> list[dict[str, str]]:
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))


def write_csv(path: pathlib.Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        raise ValueError(f'refusing to write empty CSV: {path.name}')
    with path.open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def unique(rows: list[dict], field: str) -> set[str]:
    values = [row.get(field, '') for row in rows]
    if any(not value for value in values) or len(values) != len(set(values)):
        raise ValueError(f'empty or duplicate {field}')
    return set(values)


def git_bytes(revision: str, path: str) -> bytes | None:
    result = subprocess.run(['git', 'show', f'{revision}:{path}'], cwd=ROOT,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout if result.returncode == 0 else None


def sha(data: bytes | None) -> str:
    return hashlib.sha256(data).hexdigest() if data is not None else ''


def git_tree(revision: str) -> str:
    return subprocess.check_output(['git', 'rev-parse', f'{revision}^{{tree}}'], cwd=ROOT, text=True).strip()


def manifest_rows(directory: pathlib.Path) -> dict[str, str]:
    result: dict[str, str] = {}
    for path in sorted(directory.rglob('*')):
        if not path.is_file() or path.name == 'SHA256SUMS.txt':
            continue
        rel = path.relative_to(directory).as_posix()
        result[rel] = sha(path.read_bytes())
    return result


def write_or_verify_manifest(path: pathlib.Path, expected: dict[str, str], verify: bool) -> None:
    content = ''.join(f'{digest} *{name}\n' for name, digest in sorted(expected.items()))
    if verify:
        if not path.exists() or path.read_text(encoding='utf-8') != content:
            raise ValueError(f'manifest missing or stale: {path}')
    else:
        path.write_text(content, encoding='utf-8', newline='')


def verify_manifest(directory: pathlib.Path, manifest: pathlib.Path) -> None:
    expected = manifest_rows(directory)
    actual: dict[str, str] = {}
    for line in manifest.read_text(encoding='utf-8').splitlines():
        digest, marked_name = line.split(maxsplit=1)
        name = marked_name.lstrip('*')
        rel = pathlib.PurePosixPath(name)
        if rel.is_absolute() or '..' in rel.parts or name in actual:
            raise ValueError('unsafe or duplicate baseline manifest entry')
        actual[name] = digest.lower()
    if actual != expected:
        raise ValueError('preserved 8183b9d baseline manifest mismatch')


def validate_owner_rows(rows: list[dict], baseline_rows: list[dict], blobs: dict[str, str]) -> None:
    if len(rows) != 348 or unique(rows, 'usage_id') != unique(baseline_rows, 'usage_id'):
        raise ValueError('c90 owner register must preserve exactly the 348 baseline IDs')
    baseline_by_id = {row['usage_id']: row for row in baseline_rows}
    for row in rows:
        prior = baseline_by_id[row['usage_id']]
        if row['candidate_commit'] != CANDIDATE_COMMIT or row['candidate_tree'] != CANDIDATE_TREE:
            raise ValueError('candidate identity mismatch')
        if row['source_path'] != prior['source_path'] or row['candidate_source_sha256'] != blobs[row['source_path']]:
            raise ValueError(f'source path/hash mismatch: {row["usage_id"]}')
        if row['prior_disposition'] != prior['effective_disposition']:
            raise ValueError(f'prior disposition altered: {row["usage_id"]}')
        if row['effective_disposition'] not in (row['prior_disposition'], 'Pending source reassessment'):
            raise ValueError(f'automatic disposition upgrade or unsupported change: {row["usage_id"]}')
        if row['decision_required'] not in ('true', 'false'):
            raise ValueError(f'invalid decision_required: {row["usage_id"]}')
        expected_status = ('unchanged' if row['candidate_source_sha256'] and
                           row['candidate_source_sha256'] == row['baseline_source_sha256'] else
                           'reintroduced' if row['candidate_source_sha256'] and not row['baseline_source_sha256'] else
                           'changed' if row['candidate_source_sha256'] else
                           'still removed' if not row['baseline_source_sha256'] else 'missing')
        if row['source_status'] != expected_status:
            raise ValueError(f'source status mismatch: {row["usage_id"]}')
        if expected_status in ('changed', 'missing', 'reintroduced', 'still removed') and row['effective_disposition'] != 'Pending source reassessment':
            raise ValueError(f'changed source was not kept pending: {row["usage_id"]}')
        required = (prior['effective_disposition'] in ('Unresolved', 'Pending source reassessment') or
                    expected_status in ('changed', 'missing', 'reintroduced', 'still removed') or
                    row['usage_id'] in MAPPING_DISCREPANCIES)
        if row['decision_required'] != str(required).lower():
            raise ValueError(f'decision worklist classification mismatch: {row["usage_id"]}')


def validate_inventory(rows: list[dict], baseline_rows: list[dict], expected_types: Counter,
                       candidate_hashes: dict[str, str]) -> None:
    if len(rows) != 31:
        raise ValueError('inventory register must contain six removals and 25 additions')
    keys = [(row['record_type'], row['record_id']) for row in rows]
    if len(keys) != len(set(keys)):
        raise ValueError('duplicate inventory reconciliation record')
    if Counter(row['record_type'] for row in rows) != expected_types:
        raise ValueError('inventory additions/removals were omitted or added')
    baseline_keys = {(row['record_type'], row['record_id']) for row in baseline_rows}
    if set(keys) != baseline_keys:
        raise ValueError('inventory register differs from preserved 8183b9d records')
    baseline_by_key = {(row['record_type'], row['record_id']): row for row in baseline_rows}
    for row in rows:
        prior = baseline_by_key[(row['record_type'], row['record_id'])]
        if (row['candidate_source_sha256'] != candidate_hashes[row['source_path']] or
                row['baseline_source_sha256'] != prior['candidate_sha256'] or
                row['candidate_commit'] != CANDIDATE_COMMIT or row['candidate_tree'] != CANDIDATE_TREE):
            raise ValueError(f'inventory source hash or candidate identity mismatch: {row["record_id"]}')


def validate_changed_files(rows: list[dict]) -> None:
    if len(rows) != 9 or len({row['path'] for row in rows}) != 9:
        raise ValueError('expected exactly nine changed source files')


def validate_mappings(rows: list[dict]) -> None:
    if {row['usage_id'] for row in rows} != set(MAPPING_DISCREPANCIES):
        raise ValueError('historical mapping discrepancy register is incomplete or unexpected')
    for row in rows:
        expected_candidate, expected_canonical = MAPPING_DISCREPANCIES[row['usage_id']]
        if row['expected_candidate_path'] != expected_candidate or row['canonical_historical_path'] != expected_canonical:
            raise ValueError(f'historical mapping path changed: {row["usage_id"]}')


def generate() -> dict:
    verify_manifest(BASELINE, BASELINE / 'SHA256SUMS.txt')
    if git_tree(BASELINE_COMMIT) != BASELINE_TREE or git_tree(CANDIDATE_COMMIT) != CANDIDATE_TREE:
        raise ValueError('candidate or baseline Git tree identity mismatch')
    originals = read_csv(OWNER_INPUT)
    if len(originals) != 348 or unique(originals, 'usage_id') != unique(read_csv(OWNER_INPUT), 'usage_id'):
        raise ValueError('8183b9d source register is not 348 unique owner rows')
    baseline_inventory_rows = read_csv(INVENTORY_INPUT)
    if len(baseline_inventory_rows) != 31:
        raise ValueError('8183b9d source inventory record count is not 31')

    inventory_raw = git_bytes(CANDIDATE_COMMIT, INVENTORY_PATH)
    if inventory_raw is None or inventory_raw != (BASELINE / 'source-inventory.json').read_bytes():
        raise ValueError('candidate source-inventory.json differs from the preserved baseline input')
    inventory = json.loads(inventory_raw.decode('utf-8'))
    if inventory.get('commit') != 'e4c64e947bc9d06740c30068d764570d536a2a39':
        raise ValueError('historical canonical inventory identity changed')
    canonical_by_id = {row['usage_id']: row for row in inventory['usages']}
    canonical_by_path = {row['path']: row for row in inventory['files']}
    if len(canonical_by_id) != len(inventory['usages']) or len(canonical_by_path) != len(inventory['files']):
        raise ValueError('duplicate usage ID or source path in canonical inventory')

    source_paths = {row['source_path'] for row in originals}
    blobs = {path: sha(git_bytes(CANDIDATE_COMMIT, path)) for path in source_paths}
    baseline_hashes = {path: sha(git_bytes(BASELINE_COMMIT, path)) for path in source_paths}
    if any(row['candidate_source_sha256'] != baseline_hashes[row['source_path']] for row in originals):
        raise ValueError('preserved 8183b9d owner source hash is stale')

    owner_rows: list[dict] = []
    for prior in originals:
        path, uid = prior['source_path'], prior['usage_id']
        digest, old_digest = blobs[path], baseline_hashes[path]
        status = ('unchanged' if digest and digest == old_digest else
                  'reintroduced' if digest and not old_digest else
                  'changed' if digest else 'still removed' if not old_digest else 'missing')
        canonical = canonical_by_id.get(uid)
        mapping_expected = uid in MAPPING_DISCREPANCIES
        mapping_match = canonical is not None and canonical.get('inventory_file', '') == path
        if mapping_expected:
            expected_candidate_path, expected_canonical_path = MAPPING_DISCREPANCIES[uid]
            if path != expected_candidate_path or (canonical.get('inventory_file', '') if canonical else '') != expected_canonical_path:
                raise ValueError(f'historical path discrepancy changed: {uid}')
        decision_required = (prior['effective_disposition'] in ('Unresolved', 'Pending source reassessment') or
                             status in ('changed', 'missing', 'reintroduced', 'still removed') or mapping_expected)
        effective = prior['effective_disposition'] if status == 'unchanged' else 'Pending source reassessment'
        owner_rows.append({
            'usage_id': uid,
            'source_path': path,
            'candidate_commit': CANDIDATE_COMMIT,
            'candidate_tree': CANDIDATE_TREE,
            'baseline_commit': BASELINE_COMMIT,
            'baseline_source_sha256': old_digest,
            'candidate_source_sha256': digest,
            'source_status': status,
            'prior_disposition': prior['effective_disposition'],
            'effective_disposition': effective,
            'decision_required': str(decision_required).lower(),
            'decision_reason': '; '.join(filter(None, [
                'prior disposition unresolved' if prior['effective_disposition'] == 'Unresolved' else '',
                'prior source reassessment pending' if prior['effective_disposition'] == 'Pending source reassessment' else '',
                'source changed since 8183b9d' if status in ('changed', 'missing', 'reintroduced') else '',
                'source remains removed' if status == 'still removed' else '',
                'historical canonical mapping discrepancy' if mapping_expected else ''])),
            'canonical_inventory_commit': inventory['commit'],
            'canonical_source_path': canonical.get('inventory_file', '') if canonical else '',
            'canonical_mapping_status': 'unmapped' if not canonical else 'same path' if mapping_match else 'different path',
            'canonical_owner': canonical.get('application_owner', '') if canonical else '',
            'canonical_borrowers': json.dumps(canonical.get('borrowers', []), ensure_ascii=False) if canonical else '[]',
            'prior_review_evidence': prior['evidence_link'],
            'prior_scope_and_limits': prior['applicability'],
            'next_action': ('Obtain row-specific source reassessment' if decision_required else 'Carry prior row disposition and limits'),
        })
    validate_owner_rows(owner_rows, originals, blobs)

    old_inventory_by_key = {(row['record_type'], row['record_id']): row for row in baseline_inventory_rows}
    inventory_rows: list[dict] = []
    for old in baseline_inventory_rows:
        path = old['source_path']
        digest = sha(git_bytes(CANDIDATE_COMMIT, path))
        old_digest = old['candidate_sha256']
        status = ('unchanged' if digest and digest == old_digest else
                  'reintroduced' if digest and not old_digest else
                  'changed' if digest else 'still removed' if old['record_type'] == 'removal' else 'missing')
        canonical_file = canonical_by_path.get(path)
        inventory_rows.append({
            'record_type': old['record_type'], 'record_id': old['record_id'], 'source_path': path,
            'candidate_commit': CANDIDATE_COMMIT, 'candidate_tree': CANDIDATE_TREE,
            'baseline_source_sha256': old_digest, 'candidate_source_sha256': digest,
            'candidate_source_status': status, 'canonical_inventory_commit': inventory['commit'],
            'canonical_file_present': str(canonical_file is not None).lower(),
            'canonical_source_path': path if canonical_file else '',
            'canonical_usage_ids': ';'.join(canonical_file.get('usage_ids', [])) if canonical_file else '',
            'mapped_usage_ids': old['mapped_usage_ids'], 'reviewer_decision': old['reviewer_decision'],
            'reviewer_rationale': old['reviewer_rationale'], 'decision_inherited': 'true',
            'next_action': 'Keep prior review decision unchanged; assess candidate delta separately' if status == 'unchanged' else 'Reassess changed or absent source; no inherited upgrade',
        })
    inventory_hashes = {row['source_path']: sha(git_bytes(CANDIDATE_COMMIT, row['source_path']))
                        for row in inventory_rows}
    validate_inventory(inventory_rows, baseline_inventory_rows,
                       Counter({'addition': 25, 'removal': 6}), inventory_hashes)

    diff = subprocess.check_output(['git', 'diff', '--name-status', '--no-renames',
                                    BASELINE_COMMIT, CANDIDATE_COMMIT, '--', 'app', 'core', 'feature', 'macrobenchmark'],
                                   cwd=ROOT, text=True)
    changed_rows: list[dict] = []
    owner_by_path: dict[str, list[str]] = {}
    for owner in owner_rows:
        owner_by_path.setdefault(owner['source_path'], []).append(owner['usage_id'])
    for line in diff.splitlines():
        status, path = line.split('\t', 1)
        if path not in CHANGE_ASSESSMENTS:
            raise ValueError(f'changed source has no explicit assessment: {path}')
        prior = git_bytes(BASELINE_COMMIT, path)
        current = git_bytes(CANDIDATE_COMMIT, path)
        canonical_file = canonical_by_path.get(path)
        change_summary, related_usage_ids, disposition_effect = CHANGE_ASSESSMENTS[path]
        changed_rows.append({
            'path': path, 'git_change': status,
            'baseline_source_sha256': sha(prior), 'candidate_source_sha256': sha(current),
            'candidate_git_blob': subprocess.check_output(['git', 'rev-parse', f'{CANDIDATE_COMMIT}:{path}'], cwd=ROOT, text=True).strip() if current is not None else '',
            'owner_usage_ids': ';'.join(owner_by_path.get(path, [])),
            'related_usage_ids': related_usage_ids,
            'canonical_usage_ids': ';'.join(canonical_file.get('usage_ids', [])) if canonical_file else '',
            'canonical_file_present': str(canonical_file is not None).lower(),
            'change_summary': change_summary,
            'assessment': disposition_effect,
        })
    validate_changed_files(changed_rows)

    discrepancy_rows = []
    for uid, (candidate_path, canonical_path) in MAPPING_DISCREPANCIES.items():
        owner = next(row for row in owner_rows if row['usage_id'] == uid)
        discrepancy_rows.append({
            'usage_id': uid, 'candidate_source_path': owner['source_path'],
            'expected_candidate_path': candidate_path, 'canonical_historical_path': canonical_path,
            'canonical_mapping_status': owner['canonical_mapping_status'],
            'candidate_path_exists': str(bool(blobs[owner['source_path']])).lower(),
            'candidate_path_sha256': blobs[owner['source_path']],
            'disposition': 'Mapping discrepancy retained; requires row-specific decision; no equivalence inferred',
        })
    validate_mappings(discrepancy_rows)
    if {row['path'] for row in changed_rows if row['git_change'] == 'A'} != {
            'core/security/src/androidHostTest/kotlin/com/chimali/core/security/api/HdkTypesOwnershipTest.kt'}:
        raise ValueError('expected added ownership source missing or changed')

    worklist = [row for row in owner_rows if row['decision_required'] == 'true']
    summary = {
        'candidate_commit': CANDIDATE_COMMIT, 'candidate_tree': CANDIDATE_TREE,
        'baseline_commit': BASELINE_COMMIT, 'baseline_tree': BASELINE_TREE,
        'canonical_inventory_commit': inventory['commit'], 'canonical_inventory_tree': inventory['tree'],
        'owner_rows': len(owner_rows), 'owner_ids_unique': True,
        'source_status': dict(sorted(Counter(row['source_status'] for row in owner_rows).items())),
        'prior_dispositions': dict(sorted(Counter(row['prior_disposition'] for row in owner_rows).items())),
        'effective_dispositions': dict(sorted(Counter(row['effective_disposition'] for row in owner_rows).items())),
        'owners_requiring_decision': len(worklist),
        'decision_owner_ids': [row['usage_id'] for row in worklist],
        'changed_source_files': len(changed_rows),
        'added_source_files': sum(row['git_change'] == 'A' for row in changed_rows),
        'changed_source_paths': [row['path'] for row in changed_rows],
        'historical_mapping_discrepancies': len(discrepancy_rows),
        'inventory_review_records': dict(sorted(Counter(row['record_type'] for row in inventory_rows).items())),
        'inventory_candidate_status': dict(sorted(Counter(f"{row['record_type']}:{row['candidate_source_status']}" for row in inventory_rows).items())),
        'automatic_disposition_upgrades': 0,
        'baseline_preserved_as_read_only_input': True,
        'counts_note': 'Owner, source change, addition and removal records are distinct scopes. Counts are reconciliation states, not new independent security decisions or release approval.',
    }

    generated = {
        OWNER_OUTPUT: owner_rows,
        INVENTORY_OUTPUT: inventory_rows,
        CHANGED_OUTPUT: changed_rows,
        MAPPING_OUTPUT: discrepancy_rows,
        WORKLIST_OUTPUT: worklist,
    }
    verify = '--verify' in sys.argv
    if verify:
        for path, rows in generated.items():
            if not path.exists() or read_csv(path) != [{k: str(v) for k, v in row.items()} for row in rows]:
                raise ValueError(f'reconciliation output differs from regeneration: {path.name}')
        if not SUMMARY_OUTPUT.exists() or json.loads(SUMMARY_OUTPUT.read_text(encoding='utf-8')) != summary:
            raise ValueError('summary differs from regeneration')
        output_hashes = {path.name: sha(path.read_bytes()) for path in list(generated) + [SUMMARY_OUTPUT, OUT / 'README.md']}
        write_or_verify_manifest(OUTPUT_MANIFEST, output_hashes, True)
    else:
        for path, rows in generated.items():
            write_csv(path, rows)
        SUMMARY_OUTPUT.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        output_hashes = {path.name: sha(path.read_bytes()) for path in list(generated) + [SUMMARY_OUTPUT, OUT / 'README.md']}
        write_or_verify_manifest(OUTPUT_MANIFEST, output_hashes, False)
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return summary


if __name__ == '__main__':
    generate()
