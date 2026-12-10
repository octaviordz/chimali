import argparse, csv, hashlib, json, pathlib, subprocess

ap = argparse.ArgumentParser()
ap.add_argument('--repository', required=True)
a = ap.parse_args()
root = pathlib.Path(__file__).resolve().parent
repo = pathlib.Path(a.repository).resolve()
manifest_path = root / 'candidate-run' / 'manifest.json'
manifest = json.loads(manifest_path.read_text(encoding='utf-8-sig'))
run_id = manifest['run_id']
commit = manifest['git']['source_commit']
tree = manifest['git']['source_tree']
prior = root / 'prior-review-3e971cb'
source_fields = [
    'reviewer_assertion_adequacy',
    'reviewer_runtime_applicability_and_evidence',
    'reviewer_heap_applicability_and_evidence',
    'reviewer_disposition',
    'reviewer_rationale',
]
delta = {
    'U-APP-MNEMONIC-LEAK-TEST-001': 'Updated LeakCanaryMnemonicOwnerTest with the assertion response-buffer clearMemory regression; five heap-owner tests remain skipped in the normal candidate run and separate heapAudit evidence is included with its exact source binding.',
    'U-FIDO-ASSERTION-OBJECT-001': 'Added assertion clearMemory byte-owner regression plus separate two-device heap cohort evidence; the heap supplement is bound to source commit 001b16ede1bf031ec7cca9582d42c99a6b5498c8, whose non-document source matches this candidate.',
    'U-PREF-PROTO-SEED-001': 'Added verifyUserPreferencesProtoSchema Gradle task and wired it to :core:common:check; this checks schema agreement only and does not generate/use the .proto serializer.',
    'U-FIDO-AUTH-PROMPT-STATE-OWNER-001': 'Focused source reachability note confirms that the exact candidate declares/renders/cleans SelectingCredential but has no production state constructor; assess whether this makes the mapped owner inapplicable or whether the dead path should be removed. No disposition is assumed.',
    'U-VAULT-PASSWORD-DETAIL-COPY-001': 'Added exact-candidate foreground clipboard copy/cleanup instrumentation on Mi A2 API 29 and API 35 ATD. The synthetic clip had sensitive metadata, cleanup request was submitted after the 30-second schedule, and the exact marker was absent while the app remained alive; process death, force-stop, clipboard history, and production R8/signing remain open.',
}
def git_blob(path):
    try:
        return subprocess.check_output(['git', '-C', str(repo), 'show', f'{commit}:{path}'], stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        return None

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write_csv(src, dst, removed=False):
    with src.open(newline='', encoding='utf-8-sig') as f:
        rows = list(csv.DictReader(f))
        fields = list(rows[0].keys()) if rows else []
    added = ['previous_review_candidate', 'previous_review_assertion_adequacy', 'previous_review_runtime_applicability_and_evidence', 'previous_review_heap_applicability_and_evidence', 'previous_review_disposition', 'previous_review_rationale', 'previous_review_carry_forward_decision', 'new_candidate_delta', 'candidate_source_status', 'current_source_sha256']
    for name in added:
        if name not in fields:
            fields.append(name)
    for row in rows:
        for field in source_fields:
            row['previous_' + field.removeprefix('reviewer_')] = row.get(field, '')
            if field in row:
                row[field] = ''
        row['previous_review_candidate'] = '3e971cb2c2bfb750155ce1d9bb8905bd06855aa2'
        row['previous_review_disposition'] = row.get('previous_disposition', '')
        row['previous_review_rationale'] = row.get('previous_rationale', '')
        row['candidate_commit'] = commit
        row['candidate_tree'] = tree
        if 'capture_run_id' in row:
            row['capture_run_id'] = run_id
        uid = row.get('usage_id', '')
        row['new_candidate_delta'] = delta.get(uid, '')
        path = row.get('source_path', '') or row.get('removed_source_path', '')
        blob = git_blob(path) if path else None
        digest = sha(blob) if blob is not None else ''
        row['current_source_sha256'] = digest
        if not removed:
            old_digest = row.get('candidate_source_sha256', '')
            row['candidate_source_status'] = 'MissingSinceReview' if blob is None else ('PresentSameHash' if old_digest and digest == old_digest else 'ChangedSinceReview')
            row['candidate_source_sha256'] = digest
            row['review_scope'] = ('Reassess this owner row against the exact current candidate; prior disposition is predecessor context only. ' + delta[uid]) if uid in delta else 'Explicitly decide whether the candidate-3e971cb disposition may carry forward; review its cited evidence against this exact candidate. No previous disposition transfers automatically.'
        else:
            row['candidate_source_status'] = 'StillRemoved' if blob is None else 'RestoredSinceReview'
            if 'reviewer_carry_forward_decision' in row:
                row['previous_review_carry_forward_decision'] = row.get('reviewer_carry_forward_decision', '')
                row['previous_review_disposition'] = row.get('reviewer_carry_forward_decision', '')
                row['previous_disposition'] = row.get('reviewer_carry_forward_decision', '')
                row['reviewer_carry_forward_decision'] = ''
            if 'reviewer_rationale' in row:
                row['reviewer_rationale'] = ''
            row['review_scope'] = 'Explicitly accept or reject carry-forward of the candidate-3e971cb removed-path disposition; verify the path remains absent in this exact candidate. No previous disposition transfers automatically.'
        for field in source_fields:
            row[field] = ''
    with dst.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)
    return len(rows), fields

main_n, main_fields = write_csv(prior / 'review-response-completed.csv', root / 'review-response-template.csv')
removed_n, removed_fields = write_csv(prior / 'removed-row-response-completed.csv', root / 'removed-row-response-template.csv', removed=True)

target_index = json.loads((root / 'accepted-target' / 'baselines' / 'current.json').read_text(encoding='utf-8-sig'))
target_run = root / 'accepted-target' / 'runs' / target_index['run_id']
target_manifest = json.loads((target_run / 'manifest.json').read_text(encoding='utf-8-sig'))
acceptance = json.loads((root / 'accepted-target' / 'assessments' / target_index['run_id'] / 'target-refresh-acceptance.json').read_text(encoding='utf-8-sig'))
decision_path = root / 'assessment' / 'decision.json'
decision = json.loads(decision_path.read_text(encoding='utf-8-sig'))
proof_path = root / 'candidate-run' / 'removed-module-proof.json'
proof = json.loads(proof_path.read_text(encoding='utf-8-sig'))
source_hashes = {
    'app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt': sha((root / 'source-snapshot/app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt').read_bytes()),
    'core/common/build.gradle.kts': sha((root / 'source-snapshot/core/common/build.gradle.kts').read_bytes()),
}
trusted_harness_hashes = {}
for rel in [
    'tools/coverage/capture.ps1',
    'tools/coverage/coverage-common.ps1',
    'tools/coverage/verify.ps1',
    'tools/coverage/resolve-accepted-baseline.ps1',
    'tools/coverage/policy.json',
    'tools/hdk-coverage.init.gradle',
    'tools/integration-ci.ps1',
    'tools/local-ci.ps1',
    '.github/workflows/coverage.yml',
    '.github/workflows/coverage-report.yml',
]:
    blob = subprocess.check_output(['git', '-C', str(repo), 'show', f"72d7c2a363a380a006cbf4a086602cdb9892bfe6:{rel}"])
    trusted_harness_hashes[rel] = sha(blob)
prior_sum = (prior / 't168-independent-review-final-SHA256SUMS.txt').read_text(encoding='utf-8-sig')
clipboard = root / 'clipboard-password-copy'
clipboard_source = 'feature/vault/src/androidTest/java/com/chimali/feature/vault/ui/VaultListScreenTest.kt'
clipboard_source_blob = subprocess.check_output(['git', '-C', str(repo), 'rev-parse', f'{commit}:{clipboard_source}'], text=True).strip()
clipboard_xmls = {name: sha((clipboard / name).read_bytes()) for name in ['TEST-API29-Mi-A2.xml', 'TEST-API35-ATD.xml']}
binding = {
    'schema': 'ChimaliT168CandidateReviewPacketV1',
    'candidate_commit': commit,
    'candidate_tree': tree,
    'previous_review_candidate': '3e971cb2c2bfb750155ce1d9bb8905bd06855aa2',
    'capture_run_id': run_id,
    'capture_manifest_sha256': sha(manifest_path.read_bytes()),
    'comparison_decision_sha256': sha(decision_path.read_bytes()),
    'comparison_decision_type': decision['decision_type'],
    'comparison_result': decision['comparison_result'],
    'promotion_eligible': decision['promotion_eligible'],
    'publication': decision['decisions']['publication'],
    'integration': decision['decisions']['integration'],
    'target_commit': target_index['target_commit'],
    'target_original_tree': target_index['target_tree'],
    'target_tested_commit': target_index['tested_commit'],
    'target_tested_tree': target_index['tested_tree'],
    'accepted_target_run': target_index['run_id'],
    'accepted_target_bundle_digest': target_index['bundle_digest'],
    'target_provenance': target_index['provenance'],
    'target_transform': target_index['refresh_method'],
    'target_transform_record_digest': target_index['transform_record_digest'],
    'target_acceptance_sha256': sha((root / 'accepted-target' / 'assessments' / target_index['run_id'] / 'target-refresh-acceptance.json').read_bytes()),
    'accepted_target_index_sha256': sha((root / 'accepted-target' / 'baselines' / 'current.json').read_bytes()),
    'accepted_target_manifest_sha256': sha((target_run / 'manifest.json').read_bytes()),
    'trusted_harness_commit': '72d7c2a363a380a006cbf4a086602cdb9892bfe6',
    'trusted_harness_tree': '324b3a72d6701e425d8b827b458e393de64abfd4',
    'removed_module_proof_sha256': sha(proof_path.read_bytes()),
    'main_rows': main_n,
    'removed_rows': removed_n,
    'focused_reassessment_ids': ['U-APP-MNEMONIC-LEAK-TEST-001', 'U-FIDO-ASSERTION-OBJECT-001', 'U-PREF-PROTO-SEED-001', 'U-FIDO-AUTH-PROMPT-STATE-OWNER-001', 'U-VAULT-PASSWORD-DETAIL-COPY-001'],
    'clipboard_password_copy_evidence': {
        'path': 'clipboard-password-copy/',
        'test_name': 'VaultListScreenTest.passwordDetailMarksAndAttemptsForegroundCleanupAfterThirtySeconds',
        'source_path': clipboard_source,
        'source_git_blob': clipboard_source_blob,
        'source_sha256': sha((clipboard / 'VaultListScreenTest.kt').read_bytes()),
        'report_sha256': clipboard_xmls,
        'invocation_sha256': sha((clipboard / 'invocation.txt').read_bytes()),
        'supplement_manifest_sha256': sha((clipboard / 'SHA256SUMS.txt').read_bytes()),
        'test_apk_sha256': '14b487894e2e4593d5fe13394b7a056f6094c489a7fe7a803fe27a79be8983d2',
        'scope': 'foreground cleanup while app process remains alive; does not establish process-death or force-stop cleanup',
    },
    'changed_source_snapshots': source_hashes,
    'trusted_harness_file_hashes': trusted_harness_hashes,
    'heap_evidence_source_commit': '001b16ede1bf031ec7cca9582d42c99a6b5498c8',
    'heap_evidence_source_tree': '50a6aeec2ba16c0267a7da4f311e927dceae4782',
    'capture_counts': {
        'suite_entries': len(manifest.get('suites', [])),
        'tests_recorded': sum(int(x.get('tests', 0)) for x in manifest.get('suites', [])),
        'tests_passed': sum(int(x.get('successful', 0)) for x in manifest.get('suites', [])),
        'skipped': sum(int(x.get('skipped', 0)) for x in manifest.get('suites', [])),
        'failures': sum(int(x.get('failures', 0)) for x in manifest.get('suites', [])),
        'errors': sum(int(x.get('errors', 0)) for x in manifest.get('suites', [])),
        'api_level': manifest['device']['api_level'],
        'device': manifest['device']['model'],
        'repository_instruction_coverage': decision['repository']['InstructionPercent'],
    },
    'prior_3e971_response_hashes': {line.split(' *', 1)[1]: line.split(' ', 1)[0] for line in prior_sum.splitlines() if ' *' in line},
    'prior_review_disposition': {'accepted_with_limitations': 249, 'unresolved': 99, 'removed_accept_carry_forward': 6, 'overall': 'Pending', 'carry_forward_only': True},
    'reviewer_cells': 'blank; all current dispositions pending',
}
(root / 'candidate-binding.json').write_text(json.dumps(binding, indent=2) + '\n', encoding='utf-8')
sum_lines = []
for path in sorted((p for p in root.rglob('*') if p.is_file() and p.name != 'SHA256SUMS.txt'), key=lambda p: p.relative_to(root).as_posix()):
    sum_lines.append(f'{sha(path.read_bytes())}  {path.relative_to(root).as_posix()}')
(root / 'SHA256SUMS.txt').write_text('\n'.join(sum_lines) + '\n', encoding='utf-8')
print(json.dumps({'main_rows': main_n, 'removed_rows': removed_n, 'capture_counts': binding['capture_counts'], 'changed_source_snapshots': source_hashes}, indent=2))
