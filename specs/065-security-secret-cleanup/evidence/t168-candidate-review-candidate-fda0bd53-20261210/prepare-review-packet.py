import argparse
import csv
import hashlib
import json
import pathlib
import re
import subprocess


ROOT = pathlib.Path(__file__).resolve().parent
RUN = ROOT / "candidate-run"
ASSESSMENT = ROOT / "assessment" / "decision.json"
PREVIOUS_PACKET = ROOT.parent / "t168-candidate-review-candidate-04d8da8-20261209"
PRIOR_RESPONSE = pathlib.Path(r"D:\temp\t168-independent-review-response-3e971cb-20261209")
FA707_RESPONSE = ROOT.parent / "t168-independent-review-response-fa7073-20261209"
COMMIT = "fda0bd53f55a73fce6313ccca45a01b6b6f4296a"
TREE = "38c5dfc09751849c672674ea2c0725214e9d2c8c"
PRIOR_COMMIT = "3e971cb2c2bfb750155ce1d9bb8905bd06855aa2"
FA707_COMMIT = "fa7073bcfef3d70b720731574c7ea66fe7136f89"
FA707_TREE = "1d9117eb965771fea0ee58748531e1aa35fb3f4f"
RUN_ID = "294a8bb4-9d7a-4594-9595-9ac930eb2a06"
TARGET = "f1fd56baf8641cea99edc7fafa8725fdda21044c"
TARGET_INDEX_REL = pathlib.Path("baselines") / "current.json"
SOURCE_REVIEW_FIELDS = [
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_disposition",
    "reviewer_rationale",
]
DELTA_BY_USAGE = {
    "U-FIDO-AUTH-PROMPT-STATE-OWNER-001": (
        "The 703dc5e1 predecessor removed AuthenticationState.SelectingCredential and its prompt-screen rendering/cleanup branch; verify this remains absent in fda0bd53. "
        "Reassess whether the mapped auth-prompt state owner is now inapplicable; distinguish it from the separate active "
        "CredentialManagementIntent.SelectCredential flow. AuthenticationPromptScreenTest is 7/7 in the exact candidate capture; "
        "this does not establish behavior of the removed chooser or runtime/heap cleanup."
    ),
    "U-FIDO-CREDENTIAL-SELECTION-DIALOG-001": (
        "CredentialSelectionDialog.kt is absent because the dead authentication chooser path was removed in this candidate. "
        "Do not conflate it with the active feature/fido2 credential-management selection flow. The exact-candidate "
        "AuthenticationPromptScreenTest covers the remaining prompt flow (7/7), not the removed dialog's former behavior."
    ),
    "U-FIDO-AUTH-CHOOSER-SCREEN-OWNER-001": (
        "AuthenticationPromptScreen.kt changed with removal of the dead SelectingCredential authentication-chooser branch. "
        "Reassess the remaining prompt-screen ownership against the exact candidate; do not infer the separate active "
        "credential-management selection flow was removed."
    ),
}
CLIPBOARD_SUPPLEMENT_ROWS = {
    "U-CLIP-OBS-HOST-CTRL-027": "clipboard-process-termination/ (703dc5e1 predecessor process-termination evidence; not an exact fda0bd53 runtime run)",
    "U-CLIP-OBSERVER-ACTIVITY-001": "clipboard-process-termination/ (703dc5e1 predecessor observer behavior; synthetic only)",
    "U-CLIP-OBSERVER-ISOLATION-TEST-001": "clipboard-process-termination/ (703dc5e1 predecessor observer behavior; synthetic only)",
    "U-CLIP-OBSERVER-TEST-MANIFEST-001": "clipboard-process-termination/ (703dc5e1 predecessor audit test package evidence)",
    "U-CLIP-TARGET-AUDIT-ACTIVITY-001": "clipboard-process-termination/ (703dc5e1 predecessor target audit behavior; synthetic only)",
    "U-CLIP-TARGET-MANIFEST-001": "clipboard-process-termination/ (exact-candidate audit target package evidence)",
    "U-VAULT-PASSWORD-DETAIL-COPY-001": "clipboard-process-termination/ (703dc5e1 predecessor Android process/clipboard limitation only; does not exercise production password-copy integration)",
}
VAULT_COPY_FEEDBACK_REPORT = (
    "candidate-run/reports/tests/feature/vault/build/test-results/testDebugUnitTest/"
    "TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml "
    "[sha256=025925df13aa361c58c90c66af254a252ba8076a1be260ce68943cf2a8e66086]"
)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_blob(repo: pathlib.Path, path: str) -> bytes | None:
    if not path:
        return None
    try:
        return subprocess.check_output(["git", "-C", str(repo), "show", f"{COMMIT}:{path}"], stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        return None


def update_csv(source: pathlib.Path, destination: pathlib.Path, repo: pathlib.Path, removed: bool = False) -> dict:
    with source.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        fields = list(reader.fieldnames or [])
        rows = list(reader)
    for row in rows:
        row["candidate_commit"] = COMMIT
        row["candidate_tree"] = TREE
        row["capture_run_id"] = RUN_ID
        source_path = row.get("removed_source_path", "") if removed else row.get("source_path", "")
        blob = git_blob(repo, source_path)
        digest = sha(blob) if blob is not None else ""
        if removed:
            row["candidate_source_status"] = "StillRemoved" if blob is None else "RestoredSinceReview"
        else:
            old = row.get("prior_source_sha256", "") or row.get("candidate_source_sha256", "")
            row["candidate_source_status"] = "MissingSinceReview" if blob is None else (
                "PresentSameHash" if old and old == digest else "ChangedSinceReview"
            )
            row["candidate_source_sha256"] = digest
            row["current_source_sha256"] = digest
            evidence_paths = row.get("exact_candidate_evidence_paths", "")
            row["exact_candidate_evidence_paths"] = re.sub(
                r"candidate-run/ \(capture [0-9a-fA-F-]+\)",
                f"candidate-run/ (capture {RUN_ID})",
                evidence_paths,
            )
        row["review_scope"] = (
            "Confirm the path remains absent from this exact candidate; explicitly accept or reject predecessor carry-forward."
            if removed
            else (
                "Reassess this row against exact candidate fda0bd53 and its cited evidence. Previous review is context only; no disposition transfers automatically."
                if row.get("candidate_source_status") == "ChangedSinceReview"
                else "Verify cited evidence applicability to exact candidate fda0bd53 and explicitly decide whether the predecessor disposition carries forward."
            )
        )
        for field in SOURCE_REVIEW_FIELDS:
            row[field] = ""
        if not removed and row.get("usage_id") in DELTA_BY_USAGE:
            row["new_candidate_delta"] = DELTA_BY_USAGE[row["usage_id"]]
        if not removed and row.get("usage_id") in CLIPBOARD_SUPPLEMENT_ROWS:
            evidence = row.get("exact_candidate_evidence_paths", "")
            addition = CLIPBOARD_SUPPLEMENT_ROWS[row["usage_id"]]
            if addition not in evidence:
                row["exact_candidate_evidence_paths"] = f"{evidence}; {addition}" if evidence else addition
        if not removed and row.get("usage_id") == "U-VAULT-PASSWORD-DETAIL-COPY-001":
            evidence = row.get("exact_candidate_evidence_paths", "")
            if VAULT_COPY_FEEDBACK_REPORT not in evidence:
                row["exact_candidate_evidence_paths"] = f"{evidence}; {VAULT_COPY_FEEDBACK_REPORT}" if evidence else VAULT_COPY_FEEDBACK_REPORT
            note = (
                " The exact-candidate VaultViewModelTest also asserts cleanup feedback for submitted, "
                "ownership-unavailable, rejected, and interrupted outcomes; this host test verifies "
                "truthful messaging, not clipboard removal."
            )
            if note.strip() not in row.get("new_candidate_delta", ""):
                row["new_candidate_delta"] = row.get("new_candidate_delta", "") + note
        if removed and "reviewer_carry_forward_decision" in row:
            row["reviewer_carry_forward_decision"] = ""
    with destination.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    return {"rows": len(rows), "fields": fields, "blank_reviewer_rows": sum(not any(r.get(k, "") for k in SOURCE_REVIEW_FIELDS) for r in rows)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True)
    args = parser.parse_args()
    repo = pathlib.Path(args.repository).resolve()
    manifest = json.loads((RUN / "manifest.json").read_text(encoding="utf-8-sig"))
    decision = json.loads(ASSESSMENT.read_text(encoding="utf-8-sig"))
    proof = json.loads((RUN / "removed-module-proof.json").read_text(encoding="utf-8-sig"))
    if manifest["git"]["source_commit"] != COMMIT or manifest["git"]["source_tree"] != TREE or manifest["run_id"] != RUN_ID:
        raise SystemExit("capture bundle identity mismatch")
    if decision["run_id"] != RUN_ID or decision["decision_type"] != "TransformedTargetComparisonOnly":
        raise SystemExit("assessment identity or decision type mismatch")
    if proof["candidate_commit"] != COMMIT or proof["candidate_tree"] != TREE:
        raise SystemExit("removed-module proof is not bound to current candidate")
    ancestor = subprocess.run(
        ["git", "-C", str(repo), "merge-base", "--is-ancestor", FA707_COMMIT, COMMIT],
        check=False,
    )
    if ancestor.returncode:
        raise SystemExit("fa7073bc is not an ancestor of candidate fda0bd53")
    fa707_tree = subprocess.check_output(
        ["git", "-C", str(repo), "rev-parse", f"{FA707_COMMIT}^{{tree}}"], text=True
    ).strip()
    if fa707_tree != FA707_TREE:
        raise SystemExit("fa7073bc review context tree mismatch")

    prior_dir = ROOT / "prior-review-3e971cb"
    prior_dir.mkdir(exist_ok=True)
    for name in [
        "review-response-completed.csv",
        "removed-row-response-completed.csv",
        "t168-independent-review-disposition.md",
        "t168-independent-security-review-findings.md",
        "t168-independent-review-final-SHA256SUMS.txt",
    ]:
        (prior_dir / name).write_bytes((PRIOR_RESPONSE / name).read_bytes())
    (prior_dir / "README.md").write_text(
        "# Predecessor review context\n\n"
        f"These files record the independent review of `{PRIOR_COMMIT}` only. Its 249 Accepted with limitations, 99 Unresolved, and six removed-path Accept carry-forward outcomes do not transfer automatically to candidate `{COMMIT}`.\n",
        encoding="utf-8",
    )

    fa707_dir = ROOT / "prior-review-fa7073bc"
    fa707_dir.mkdir(exist_ok=True)
    for name in [
        "reassessment-completed.csv",
        "carry-forward-main-completed.csv",
        "carry-forward-removals-completed.csv",
        "t168-independent-review-disposition.md",
        "t168-independent-security-review-findings.md",
        "t168-independent-review-final-SHA256SUMS.txt",
    ]:
        (fa707_dir / name).write_bytes((FA707_RESPONSE / name).read_bytes())
    (fa707_dir / "README.md").write_text(
        "# Additional reviewed ancestor context\n\n"
        f"These files record the independent review of `{FA707_COMMIT}` / `{FA707_TREE}` only. "
        "That candidate is an ancestor of fda0bd53 in the merged history. "
        "Its 242 Accepted with limitations and 106 Unresolved main-row outcomes, and six removed-path "
        "carry-forward decisions, are historical context only; no disposition transfers automatically "
        "to candidate fda0bd53. The reviewer must independently reassess the exact fda0bd53 source, "
        "capture and supplements.\n",
        encoding="utf-8",
    )

    main_path = ROOT / "review-response-template.csv"
    removed_path = ROOT / "removed-row-response-template.csv"
    if main_path.is_file() and removed_path.is_file():
        with main_path.open(newline="", encoding="utf-8-sig") as stream:
            main_rows = list(csv.DictReader(stream))
        with removed_path.open(newline="", encoding="utf-8-sig") as stream:
            removed_rows = list(csv.DictReader(stream))
        for name, rows in ((main_path.name, main_rows), (removed_path.name, removed_rows)):
            if any(row.get("candidate_commit") != COMMIT or row.get("candidate_tree") != TREE for row in rows):
                raise SystemExit(f"refusing to overwrite or reuse a template bound to another candidate: {name}")
        if any(
            f"candidate-run/ (capture {RUN_ID})" not in row.get("exact_candidate_evidence_paths", "")
            for row in main_rows
        ):
            raise SystemExit("review template contains evidence paths not labeled with the exact candidate capture")
        main = {"rows": len(main_rows), "fields": list(main_rows[0]) if main_rows else [], "blank_reviewer_rows": sum(not any(row.get(field, "") for field in SOURCE_REVIEW_FIELDS) for row in main_rows)}
        removed = {"rows": len(removed_rows), "fields": list(removed_rows[0]) if removed_rows else [], "blank_reviewer_rows": sum(not any(row.get(field, "") for field in SOURCE_REVIEW_FIELDS) for row in removed_rows)}
    else:
        main = update_csv(PREVIOUS_PACKET / "review-response-template.csv", main_path, repo)
        removed = update_csv(PREVIOUS_PACKET / "removed-row-response-template.csv", removed_path, repo, removed=True)
    delta_path = ROOT / "candidate-source-delta.patch"
    if not delta_path.is_file():
        changed = subprocess.check_output(
            ["git", "-C", str(repo), "diff", "--no-ext-diff", "--binary", f"{PRIOR_COMMIT}..{COMMIT}", "--", "app", "core", "feature"],
            stderr=subprocess.STDOUT,
        )
        delta_path.write_bytes(changed)
    fa707_changed = subprocess.check_output(
        ["git", "-C", str(repo), "diff", "--no-ext-diff", "--binary", f"{FA707_COMMIT}..{COMMIT}", "--", "app", "core", "feature"],
        stderr=subprocess.STDOUT,
    )
    (ROOT / "candidate-source-delta-fa707.patch").write_bytes(fa707_changed)
    predecessor_changed = subprocess.check_output(
        ["git", "-C", str(repo), "diff", "--no-ext-diff", "--binary", f"703dc5e15aa780c0badae3d9ca947f819b348b07..{COMMIT}", "--", "app", "core", "feature"],
        stderr=subprocess.STDOUT,
    )
    (ROOT / "candidate-source-delta-703dc5e1.patch").write_bytes(predecessor_changed)

    target_ref = pathlib.Path("../t168-candidate-review-candidate-04d8da8-20261209/accepted-target")
    target_index_path = PREVIOUS_PACKET / "accepted-target" / TARGET_INDEX_REL
    target_index = json.loads(target_index_path.read_text(encoding="utf-8-sig"))
    if target_index["target_commit"] != TARGET or target_index["provenance"] != "TransformedTargetComparison":
        raise SystemExit("accepted target identity mismatch")
    inventory_path = ROOT / "candidate-source-inventory.json"
    inventory_summary_path = ROOT / "source-inventory-refresh-summary.json"
    inventory_review_path = ROOT / "source-inventory-review-template.csv"
    inventory_summary = json.loads(inventory_summary_path.read_text(encoding="utf-8-sig"))
    inventory_count_keys = (
        "candidate_files",
        "active_usages",
        "removed_paths",
        "removed_usage_records",
        "new_or_unmapped_files",
        "candidate_addition_rows_with_proposed_owner_mappings",
        "candidate_addition_rows_with_proposed_no_use_disposition",
        "candidate_addition_rows_with_direct_capture_reports",
        "rebound_changed_hashes",
    )

    binding = {
        "schema": "ChimaliT168CandidateReviewPacketV1",
        "candidate_commit": COMMIT,
        "candidate_tree": TREE,
        "previous_review_candidate": PRIOR_COMMIT,
        "additional_reviewed_ancestor": {
            "candidate_commit": FA707_COMMIT,
            "candidate_tree": FA707_TREE,
            "relative_path": "prior-review-fa7073bc",
            "main_tally": {"accepted_with_limitations": 242, "unresolved": 106, "overall": "Pending"},
            "removed_path_carry_forward": 6,
            "source_delta": "candidate-source-delta-fa707.patch",
        },
        "capture_run_id": RUN_ID,
        "capture_manifest_sha256": sha((RUN / "manifest.json").read_bytes()),
        "comparison_decision_sha256": sha(ASSESSMENT.read_bytes()),
        "comparison_decision_type": decision["decision_type"],
        "comparison_result": decision["comparison_result"],
        "promotion_eligible": decision["promotion_eligible"],
        "publication": decision["decisions"]["publication"],
        "integration": decision["decisions"]["integration"],
        "target_commit": TARGET,
        "target_original_tree": target_index["target_tree"],
        "target_tested_commit": target_index["tested_commit"],
        "target_tested_tree": target_index["tested_tree"],
        "accepted_target_run": target_index["run_id"],
        "target_provenance": target_index["provenance"],
        "target_transform": target_index["refresh_method"],
        "target_transform_record_digest": target_index["transform_record_digest"],
        "accepted_target_reference": target_ref.as_posix(),
        "trusted_harness_commit": manifest["harness"]["revision"],
        "trusted_harness_tree": manifest["harness"]["tree"],
        "removed_module_proof_sha256": sha((RUN / "removed-module-proof.json").read_bytes()),
        "main_rows": main["rows"],
        "removed_rows": removed["rows"],
        "predecessor_review_tally": {"accepted_with_limitations": 249, "unresolved": 99, "removed_accept_carry_forward": 6, "overall": "Pending"},
        "candidate_source_inventory_sha256": sha(inventory_path.read_bytes()),
        "candidate_source_inventory_summary_sha256": sha(inventory_summary_path.read_bytes()),
        "candidate_source_inventory_counts": {key: inventory_summary[key] for key in inventory_count_keys},
        "source_inventory_review_template_sha256": sha(inventory_review_path.read_bytes()),
        "reviewer_cells": "blank; candidate-specific disposition pending",
    }
    clipboard_manifest = ROOT / "clipboard-process-termination" / "evidence-manifest.json"
    clipboard_binding_path = ROOT / "clipboard-process-termination" / "candidate-binding.json"
    if clipboard_manifest.is_file() and clipboard_binding_path.is_file():
        clipboard_binding = json.loads(clipboard_binding_path.read_text(encoding="utf-8-sig"))
        binding["clipboard_process_termination_evidence_manifest_sha256"] = sha(clipboard_manifest.read_bytes())
        binding["clipboard_process_termination_candidate"] = {
            "commit": clipboard_binding["candidate_commit"],
            "tree": clipboard_binding["candidate_tree"],
            "run_id": clipboard_binding["candidate_capture_run_id"],
            "classification": "PredecessorRuntimeEvidence; source-equivalence limited to the nine bound source files verified by verify-packet.py",
        }
    (ROOT / "candidate-binding.json").write_text(json.dumps(binding, indent=2) + "\n", encoding="utf-8")

    (ROOT / "independent-review-packet.md").write_text(
        f"""# T168 independent security review — candidate `fda0bd53`

## Exact candidate and capture

- Candidate commit/tree: `{COMMIT}` / `{TREE}`.
- Capture run: `{RUN_ID}`; API 35 Android Test ATD; trusted harness `{manifest['harness']['revision']}` / `{manifest['harness']['tree']}`.
- Capture: {len(manifest['suites'])} suite entries; {sum(int(s.get('tests', 0)) for s in manifest['suites'])} test cases recorded, {sum(int(s.get('successful', 0)) for s in manifest['suites'])} passed, {sum(int(s.get('skipped', 0)) for s in manifest['suites'])} skipped, {sum(int(s.get('failures', 0)) for s in manifest['suites'])} failures, {sum(int(s.get('errors', 0)) for s in manifest['suites'])} errors. Repository instruction coverage: {decision['repository']['InstructionPercent']}%.
- Accepted target: original `main` commit/tree `{TARGET}` / `{target_index['target_tree']}`; tested tree `{target_index['tested_tree']}`; run `{target_index['run_id']}`; AGP 9.5.1 transformed-target provenance. Read-back is in `{target_ref.as_posix()}`.
- Comparison: `TransformedTargetComparisonOnly`; comparison result `{decision['comparison_result']}`; collection `{decision['decisions']['collection']}`, tests `{decision['decisions']['tests']}`, floors `{decision['decisions']['floors']}`, compatibility `{decision['decisions']['comparison_compatibility']}`, regression `{decision['decisions']['regression']}`. Promotion eligible `{decision['promotion_eligible']}`; publication `{decision['decisions']['publication']}`; integration `{decision['decisions']['integration']}`.
- `:core:bluetooth` is proof-bound as `RemovedFromCandidate`; target baseline module counts are retained and the candidate aggregate uses its remaining code.
- Collector emitted a post-workload cleanup warning: `run-as: unknown package: com.chimali.fido2.test`; the capture otherwise completed and tests passed. Do not treat this warning as confirmed cleanup.

## Reviewer response requested

Review all {main['rows']} owner rows in `review-response-template.csv`, all {removed['rows']} removed-path rows in `removed-row-response-template.csv`, and all 24 candidate inventory additions in `source-inventory-review-template.csv`. Complete reviewer fields for every row. For each predecessor disposition, explicitly accept or reject carry-forward after checking the cited evidence against this exact candidate. The 3e971cb review is the template's original predecessor context. The independently reviewed fa7073bc candidate is an additional ancestor in the merged history; inspect `prior-review-fa7073bc/` and `candidate-source-delta-fa707.patch` as supplemental context. No outcome from either earlier candidate transfers automatically.

Focus the source changes listed in `candidate-source-delta.patch`, `candidate-source-delta-fa707.patch`, and `candidate-source-delta-703dc5e1.patch`. The last patch isolates changes since the 703dc5e1 predecessor; it includes CredentialId and assertion ownership changes and the corrected fixed-size LeakCanary marker test. Also verify the earlier removal of the dead authentication chooser (`AuthenticationState.SelectingCredential`, its prompt-screen branch, and `CredentialSelectionDialog`) and clipboard observer test hardening. The active credential-management selection flow is separate and remains in scope. Assess whether prior focused runtime/heap supplements still apply to the exact current source. Identify any row needing new exact-candidate evidence as Unresolved; do not infer runtime, heap or production R8 behavior from host tests or source changes.

## Candidate-bound source inventory

`candidate-source-inventory.json` is a hash-bound snapshot for this exact candidate; it preserves the canonical inventory's historical identity and does not modify that file. It records 747 candidate source/configuration paths and 630 active historical usage records. The snapshot explicitly lists 7 removed paths with 7 associated usage records awaiting candidate-specific disposition, and 24 newly tracked or previously unmapped files whose owner/classification rows remain Open. It also records 119 source hashes that differ from the historical inventory. `source-inventory-review-template.csv` covers all 24 additions: 23 rows include proposed owner-row links as review leads, 14 include exact-candidate JUnit report paths/digests, and one proposes `Assessed-no-relevant-usage` for an annotation marker based on the identical hash and disposition in the prior T121 inventory. Every proposal remains pending independent reviewer confirmation; they do not populate the candidate inventory's owner records or close any row. Entries without a report are identified explicitly and remain open. Run `verify-source-inventory.py --repository <candidate-checkout>` to confirm the candidate tree, complete tracked-source path set, removals, module list, source blob digests, proposed owner IDs, the no-use proposal's prior-candidate basis, and cited report hashes.

Reassess `U-PREF-PROTO-SEED-001` against the exact candidate. Unlike a predecessor review's statement that the schema was unwired, candidate fda0bd53 includes `verifyUserPreferencesProtoSchema` in `check`. The `.proto` is a checked language-neutral contract, not a generated runtime serializer; DataStore snapshots, migration copies, heap/WAL/media erasure, and production R8 remain separate questions. The corrected inventory records this distinction without pre-judging the reviewer disposition.

For focused row-level report attribution, the main response template links exact capture XML and SHA-256 values for `U-VAULT-ITEM-MUTABLE-OWNER-001` (`VaultViewModelTest` and `VaultRepositoryImplIntegrationTest`), `U-VAULT-REPOSITORY-READ-OWNER-001` (`VaultRepositoryImplIntegrationTest`), `U-VAULT-PASSWORD-DETAIL-COPY-001` (`VaultViewModelTest`), `U-FIDO-HMAC-PROCESSOR-OWNER-001` (`CredentialBoundHmacDeriverZeroingTest` and `GetAssertionSignedAuthenticatorDataTest`), and `U-FIDO-ASSERTION-OBJECT-001` (`GetAssertionSignedAuthenticatorDataTest`). The reports record 20/20 ViewModel tests, 11/11 repository integration tests, 4/4 credential-bound derivation tests, and 3/3 signed-assertion tests. The Vault ViewModel report includes `automatic and manual cleanup outcomes never claim clipboard removal`; that host test asserts the UI reports cleanup as unconfirmed after clear requests, ownership-unavailable skips, rejected clears, and interruption. It does not verify clipboard contents or prove removal. These are host/JVM test reports from the exact capture; they do not establish device heap retention, native/provider erasure, or live CTAP hmac-secret support. The packet verifier checks each cited XML against its digest and the capture manifest.

For Bluetooth diagnostic and exception handling, the template links capture-bound suites to the callback coordinator, HID wrapper, permission-failure, report-sender, and transport-log owner rows. The XMLs contain 157 test cases total with zero failures, errors, or skips. Static source review is bound to the reviewed 703dc5e1 ancestor for the callback coordinator, HID wrapper and transport implementation; those source files are unchanged in fda0bd53. This is host-test plus bounded source evidence only; it does not demonstrate a live HID ceremony, OEM behavior, release R8/signing, or production device exception behavior.

The 24 unmapped additions and 7 removed-path records are deliberately not auto-accepted. Their inclusion makes the candidate inventory more complete while leaving owner mapping and independent dispositions pending.

`candidate-source-delta-703dc5e1.patch` isolates the exact source changes from the previously packaged candidate 703dc5e1 to fda0bd53. Review this delta separately from the broader historical diffs; the packet verifier checks that the patch bytes match the candidate Git diff.

## Predecessor clipboard process-termination evidence

`clipboard-process-termination/` is bound to predecessor candidate `703dc5e15aa780c0badae3d9ca947f819b348b07` / tree `d0b8bf74853fafe0738914872dfbd56e637161af` and run `72820c5a-475c-4810-9cb7-56cc9161613a`; it is not an exact-fda0bd53 runtime repeat. Its API 29 physical Mi A2 and API 35 Android Test ATD synthetic runs observed the marker after ordinary process termination and the 30-second deadline, then the observer performed an ownership-checked clear and verified absence. All nine source files listed in `clipboard-process-termination/source-digests.json` have identical SHA-256 digests in fda0bd53; this supports only source-equivalence for those files, not candidate-wide runtime equivalence. The supplement tests the audit harness and platform process boundary only; it does not exercise production password-copy integration, force-stop behavior, clipboard history/sync, or production signing/R8. One preflight attempt before the audit packages were installed is retained and explicitly excluded. Its manifest digest and predecessor identity are recorded separately in `candidate-binding.json`.

## Background cleanup feasibility

Android documents that `ClipboardManager.getPrimaryClip()` and `getPrimaryClipDescription()` return `null` when an app is not the default IME or does not have input focus ([ClipboardManager API](https://developer.android.com/reference/android/content/ClipboardManager)). A background cleanup job therefore cannot rely on reading the embedded ownership token under those conditions. To preserve the ownership rule, it must skip clearing when the token is unreadable; clearing blindly could erase newer clipboard content. The 703dc5e1 predecessor does not claim that a persistent background worker clears the clip after process termination. Review this platform limitation alongside the predecessor process-termination observations; it does not change their `marker remains` result or grant a cleanup-success disposition for fda0bd53.

## Limits to retain

This result is a comparison-only result against a transformed AGP 9.5.1 target. It is not ordinary integration or release acceptance. Hosted integration, production signing/R8, live Bluetooth HID ceremony, untested OEM/runtime destinations, remaining sensitive-data runtime/heap applicability, and the collector cleanup warning remain separately reviewable/unverified. Raw HPROFs remain in the previously disclosed restricted location and are not included here.

## Integrity

Run `python -B verify-packet.py --repository <candidate-checkout>` from this directory. The candidate bundle and assessment are included; the accepted target and trusted harness are referenced from the prior exact-candidate packet to avoid duplicating large evidence files. `SHA256SUMS.txt` covers every file in this packet except itself.
""",
        encoding="utf-8",
    )
    (ROOT / "README.md").write_text(
        f"# T168 candidate review packet `fda0bd53`\n\nSee `independent-review-packet.md`. Exact candidate `{COMMIT}` / `{TREE}` has a complete API 35 capture and passing transformed-target comparison. Candidate-specific review is pending. The `3e971cb`, `fa7073bc`, and `703dc5e1` materials are predecessor context only and do not approve this candidate. The packet includes a candidate-bound source inventory, a 24-row addition review template, and predecessor clipboard evidence that is not represented as an exact-current-candidate runtime run; all owner proposals remain pending.\n",
        encoding="utf-8",
    )
    sums = []
    for path in sorted((p for p in ROOT.rglob("*") if p.is_file() and p.name != "SHA256SUMS.txt"), key=lambda p: p.relative_to(ROOT).as_posix()):
        sums.append(f"{sha(path.read_bytes())}  {path.relative_to(ROOT).as_posix()}")
    (ROOT / "SHA256SUMS.txt").write_text("\n".join(sums) + "\n", encoding="utf-8")
    print(json.dumps({"main_rows": main, "removed_rows": removed, "source_delta_bytes": delta_path.stat().st_size, "decision": decision["comparison_result"]}, indent=2))


if __name__ == "__main__":
    main()
