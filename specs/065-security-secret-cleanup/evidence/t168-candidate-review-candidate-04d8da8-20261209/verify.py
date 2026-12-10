#!/usr/bin/env python3
"""Verify T168 candidate-review packet integrity and exact candidate bindings."""
import argparse
import csv
import hashlib
import json
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET

root = pathlib.Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--repository', required=True)
args = parser.parse_args()
repo = pathlib.Path(args.repository).resolve()
errors = []

def read_json(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def git_blob(revision, path):
    return subprocess.check_output(['git', '-C', str(repo), 'show', f'{revision}:{path}'], stderr=subprocess.DEVNULL)

checksums = root / 'SHA256SUMS.txt'
expected_files = set()
for line in checksums.read_text(encoding='utf-8-sig').splitlines():
    if not line.strip():
        continue
    expected, rel = line.split('  ', 1)
    rel = rel.replace('\\', '/')
    expected_files.add(rel)
    path = root / rel
    if not path.is_file() or digest(path) != expected:
        errors.append(f'packet checksum mismatch: {rel}')
actual_files = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name != 'SHA256SUMS.txt'}
for missing in sorted(actual_files - expected_files):
    errors.append(f'file missing from packet checksum manifest: {missing}')
for stale in sorted(expected_files - actual_files):
    errors.append(f'checksum entry has no packet file: {stale}')

b = read_json(root / 'candidate-binding.json')
run_dir = root / 'candidate-run'
manifest_path = run_dir / 'manifest.json'
m = read_json(manifest_path)
decision_path = root / 'assessment' / 'decision.json'
d = read_json(decision_path)
proof_path = run_dir / 'removed-module-proof.json'
proof = read_json(proof_path)

if m.get('run_id') != b.get('capture_run_id') or digest(manifest_path) != b.get('capture_manifest_sha256'):
    errors.append('candidate capture manifest/run binding mismatch')
if m.get('purpose') != 'Candidate' or m.get('git', {}).get('source_commit') != b.get('candidate_commit') or m.get('git', {}).get('source_tree') != b.get('candidate_tree'):
    errors.append('candidate source commit/tree mismatch')
if m.get('git', {}).get('target_commit') != b.get('target_commit'):
    errors.append('candidate target commit mismatch')
if d.get('run_id') != b.get('capture_run_id') or digest(decision_path) != b.get('comparison_decision_sha256'):
    errors.append('comparison decision/run binding mismatch')
if d.get('decision_type') != 'TransformedTargetComparisonOnly' or d.get('comparison_result') != 'Passed' or d.get('promotion_eligible') is not False:
    errors.append('comparison decision is not the recorded comparison-only result')
if d.get('decisions', {}).get('publication') != 'Pending' or d.get('decisions', {}).get('integration') != 'Unverified':
    errors.append('publication/integration status is overstated')
if d.get('manifest_digest') != b.get('capture_manifest_sha256'):
    errors.append('decision does not bind the captured manifest digest')
suite_entries = m.get('suites', [])
observed_counts = {
    'suite_entries': len(suite_entries),
    'tests_recorded': sum(int(x.get('tests', 0)) for x in suite_entries),
    'tests_passed': sum(int(x.get('successful', 0)) for x in suite_entries),
    'skipped': sum(int(x.get('skipped', 0)) for x in suite_entries),
    'failures': sum(int(x.get('failures', 0)) for x in suite_entries),
    'errors': sum(int(x.get('errors', 0)) for x in suite_entries),
}
for key, observed in observed_counts.items():
    if int(b.get('capture_counts', {}).get(key, -1)) != observed:
        errors.append(f'candidate capture count mismatch: {key}')

target_root = root / 'accepted-target'
index = read_json(target_root / 'baselines' / 'current.json')
target_run = target_root / 'runs' / b['accepted_target_run']
target_manifest = read_json(target_run / 'manifest.json')
acceptance_path = target_root / 'assessments' / b['accepted_target_run'] / 'target-refresh-acceptance.json'
acceptance = read_json(acceptance_path)
if digest(target_root / 'baselines' / 'current.json') != b.get('accepted_target_index_sha256') or digest(target_run / 'manifest.json') != b.get('accepted_target_manifest_sha256'):
    errors.append('accepted target index/manifest hash mismatch')
if index.get('provenance') != 'TransformedTargetComparison' or index.get('run_id') != b.get('accepted_target_run') or index.get('bundle_digest') != b.get('accepted_target_bundle_digest'):
    errors.append('accepted transformed target index binding mismatch')
if index.get('target_commit') != b.get('target_commit') or index.get('target_tree') != b.get('target_original_tree') or index.get('tested_commit') != b.get('target_tested_commit') or index.get('tested_tree') != b.get('target_tested_tree'):
    errors.append('original and transformed target identities mismatch')
if index.get('transform_record_digest') != b.get('target_transform_record_digest') or index.get('refresh_method') != 'OwnerReviewedAgp951TransformedTargetRefresh':
    errors.append('target transform provenance mismatch')
if target_manifest.get('git', {}).get('source_commit') != b.get('target_tested_commit') or target_manifest.get('git', {}).get('tested_tree') != b.get('target_tested_tree') or target_manifest.get('toolchain', {}).get('android_gradle_plugin') != '9.5.1':
    errors.append('transformed target run manifest mismatch')
if acceptance.get('run_id') != b.get('accepted_target_run') or acceptance.get('target_commit') != b.get('target_commit') or acceptance.get('target_tree') != b.get('target_original_tree') or acceptance.get('tested_tree') != b.get('target_tested_tree') or acceptance.get('transform_record_digest') != b.get('target_transform_record_digest') or digest(acceptance_path) != b.get('target_acceptance_sha256'):
    errors.append('target acceptance receipt mismatch')

if proof.get('candidate_commit') != b.get('candidate_commit') or proof.get('candidate_tree') != b.get('candidate_tree') or proof.get('target_original_commit') != b.get('target_commit') or proof.get('target_original_tree') != b.get('target_original_tree') or proof.get('target_tested_commit') != b.get('target_tested_commit') or proof.get('target_tested_tree') != b.get('target_tested_tree') or digest(proof_path) != b.get('removed_module_proof_sha256'):
    errors.append('removed-module proof identity mismatch')
if [x.get('module_path') for x in proof.get('removed_modules', [])] != [':core:bluetooth']:
    errors.append('removed-module proof does not name only :core:bluetooth')
for filename, proof_field in [('inventory.json', 'target_inventory_digest'), ('counters.json', 'target_counters_digest')]:
    if digest(target_run / filename) != proof.get(proof_field):
        errors.append(f'removed-module proof target {filename} digest mismatch')

# Verify every artifact named by the exact candidate capture manifest.
for artifact in m.get('artifacts', []):
    path = run_dir / artifact['path']
    if not path.is_file() or digest(path) != artifact.get('sha256'):
        errors.append(f'candidate capture artifact mismatch: {artifact.get("path")}')
# Also verify the published target run's manifest-listed evidence.
for artifact in target_manifest.get('artifacts', []):
    path = target_run / artifact['path']
    if not path.is_file() or digest(path) != artifact.get('sha256'):
        errors.append(f'accepted target artifact mismatch: {artifact.get("path")}')

for rel, expected in b.get('changed_source_snapshots', {}).items():
    try:
        blob = git_blob(b['candidate_commit'], rel)
        heap_blob = git_blob(b['heap_evidence_source_commit'], rel)
        snapshot = root / 'source-snapshot' / rel
        if hashlib.sha256(blob).hexdigest() != expected or hashlib.sha256(heap_blob).hexdigest() != expected or not snapshot.is_file() or digest(snapshot) != expected:
            errors.append(f'candidate source snapshot mismatch: {rel}')
    except Exception:
        errors.append(f'candidate source unavailable: {rel}')
for rel, expected in b.get('trusted_harness_file_hashes', {}).items():
    try:
        blob = git_blob(b['trusted_harness_commit'], rel)
        snapshot = root / 'trusted-harness' / rel
        if hashlib.sha256(blob).hexdigest() != expected or not snapshot.is_file() or digest(snapshot) != expected:
            errors.append(f'trusted harness snapshot mismatch: {rel}')
    except Exception:
        errors.append(f'trusted harness source unavailable: {rel}')

template_specs = [
    ('review-response-template.csv', 348),
    ('removed-row-response-template.csv', 6),
]
for filename, expected_count in template_specs:
    with (root / filename).open(newline='', encoding='utf-8-sig') as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != expected_count:
        errors.append(f'{filename} row count mismatch')
    for row in rows:
        if row.get('candidate_commit') != b['candidate_commit'] or row.get('candidate_tree') != b['candidate_tree']:
            errors.append(f'{filename} candidate identity mismatch')
            break
        if row.get('capture_run_id') and row.get('capture_run_id') != b['capture_run_id']:
            errors.append(f'{filename} capture identity mismatch')
            break
        if any(value.strip() for name, value in row.items() if name.startswith('reviewer_')):
            errors.append(f'{filename} contains a prefilled current reviewer field')
            break
        if filename == 'removed-row-response-template.csv' and row.get('candidate_source_status') != 'StillRemoved':
            errors.append('a legacy removed-source path is not still absent')
if set(b.get('focused_reassessment_ids', [])) != {'U-APP-MNEMONIC-LEAK-TEST-001', 'U-FIDO-ASSERTION-OBJECT-001', 'U-PREF-PROTO-SEED-001', 'U-FIDO-AUTH-PROMPT-STATE-OWNER-001', 'U-VAULT-PASSWORD-DETAIL-COPY-001'}:
    errors.append('focused reassessment rows do not match the candidate delta')
if b.get('heap_evidence_source_tree') != '50a6aeec2ba16c0267a7da4f311e927dceae4782' or b.get('main_rows') != 348 or b.get('removed_rows') != 6 or len(b.get('focused_reassessment_ids', [])) != 5:
    errors.append('review row counts or focused reassessment list mismatch')

reachability = root / 'source-snapshot' / 'auth-prompt-selecting-state-reachability.md'
reachability_text = reachability.read_text(encoding='utf-8') if reachability.exists() else ''
if b.get('candidate_commit') not in reachability_text or b.get('candidate_tree') not in reachability_text or 'no production constructor' not in reachability_text:
    errors.append('authentication chooser reachability note is missing or not bound to the exact candidate')

clipboard = root / 'clipboard-password-copy'
clipboard_binding = b.get('clipboard_password_copy_evidence', {})
clipboard_manifest = clipboard / 'SHA256SUMS.txt'
if not clipboard_manifest.is_file():
    errors.append('clipboard supplement checksum manifest is missing')
else:
    for line in clipboard_manifest.read_text(encoding='utf-8-sig').splitlines():
        if not line.strip():
            continue
        expected_hash, relative = line.split('  ', 1)
        path = clipboard / relative
        if not path.is_file() or digest(path) != expected_hash:
            errors.append(f'clipboard supplement checksum mismatch: {relative}')
if clipboard_binding.get('invocation_sha256') != digest(clipboard / 'invocation.txt'):
    errors.append('clipboard invocation record hash mismatch')
clipboard_source = clipboard / 'VaultListScreenTest.kt'
if not clipboard_source.is_file() or digest(clipboard_source) != clipboard_binding.get('source_sha256'):
    errors.append('clipboard source snapshot hash mismatch')
else:
    try:
        candidate_source = git_blob(b['candidate_commit'], clipboard_binding['source_path'])
        if hashlib.sha256(candidate_source).hexdigest() != clipboard_binding.get('source_sha256'):
            errors.append('clipboard source snapshot does not match the exact candidate')
        candidate_blob = subprocess.check_output(['git', '-C', str(repo), 'rev-parse', f"{b['candidate_commit']}:{clipboard_binding['source_path']}"], text=True).strip()
        if candidate_blob != clipboard_binding.get('source_git_blob'):
            errors.append('clipboard source Git blob does not match the exact candidate')
    except Exception as error:
        errors.append(f'cannot verify candidate clipboard source: {error}')
for report in ['TEST-API29-Mi-A2.xml', 'TEST-API35-ATD.xml']:
    path = clipboard / report
    try:
        xml = ET.parse(path).getroot()
        suite = xml.find('testsuite')
        names = {x.attrib.get('name') for x in suite.findall('testcase')} if suite is not None else set()
        if suite is None or int(suite.attrib.get('tests', -1)) != 5 or any(int(suite.attrib.get(k, -1)) != 0 for k in ['failures', 'errors', 'skipped']) or clipboard_binding.get('test_name', '').split('.')[-1] not in names:
            errors.append(f'clipboard report does not show the expected passing test class: {report}')
        elif clipboard_binding.get('report_sha256', {}).get(report) != digest(path):
            errors.append(f'clipboard report digest is not bound in candidate metadata: {report}')
    except Exception as error:
        errors.append(f'cannot parse clipboard report {report}: {error}')

# The predecessor response is a separate completed review; verify its own four-file checksum manifest.
prior = root / 'prior-review-3e971cb'
prior_sum = prior / 't168-independent-review-final-SHA256SUMS.txt'
for line in prior_sum.read_text(encoding='utf-8-sig').splitlines():
    if not line.strip():
        continue
    digest_expected, name = line.split(' *', 1)
    path = prior / name
    if not path.is_file() or digest(path) != digest_expected:
        errors.append(f'predecessor reviewer artifact mismatch: {name}')

# Candidate-bound clipboard process-termination evidence is independently verified.
clipboard_termination = root / 'clipboard-process-termination'
termination_binding = b.get('clipboard_process_termination_evidence', {})
clipboard_termination_verifier = clipboard_termination / 'verify-clipboard-process-termination.py'
if not clipboard_termination_verifier.is_file():
    errors.append('candidate clipboard process-termination verifier is missing')
else:
    if termination_binding.get('path') != 'clipboard-process-termination/evidence-manifest.json':
        errors.append('candidate clipboard process-termination binding path mismatch')
    elif termination_binding.get('evidence_manifest_sha256') != digest(clipboard_termination / 'evidence-manifest.json'):
        errors.append('candidate clipboard process-termination evidence manifest hash mismatch')
    try:
        result = subprocess.run(
            [sys.executable, '-B', str(clipboard_termination_verifier), str(repo)],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            errors.append('clipboard process-termination evidence failed verification: ' + result.stdout.strip() + result.stderr.strip())
    except Exception as error:
        errors.append(f'cannot verify clipboard process-termination evidence: {error}')

if errors:
    print('FAIL: ' + '; '.join(errors))
    sys.exit(1)
print('PASS: packet checksums, candidate capture, transformed target receipts, comparison-only decision, removal proof, source snapshots, 348+6 blank reviewer rows, and predecessor response hashes')
