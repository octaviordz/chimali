import argparse
import csv
import hashlib
import json
import pathlib
import subprocess


ROOT = pathlib.Path(__file__).resolve().parent
RUN = ROOT / "candidate-run"
ASSESSMENT = ROOT / "assessment" / "decision.json"
PREVIOUS_PACKET = ROOT.parent / "t168-candidate-review-candidate-04d8da8-20261209"
PRIOR_RESPONSE = pathlib.Path(r"D:\temp\t168-independent-review-response-3e971cb-20261209")
COMMIT = "703dc5e15aa780c0badae3d9ca947f819b348b07"
TREE = "d0b8bf74853fafe0738914872dfbd56e637161af"
PRIOR_COMMIT = "3e971cb2c2bfb750155ce1d9bb8905bd06855aa2"
RUN_ID = "72820c5a-475c-4810-9cb7-56cc9161613a"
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
        "Candidate 703dc5e1 removes AuthenticationState.SelectingCredential and its prompt-screen rendering/cleanup branch. "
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
    "U-CLIP-OBS-HOST-CTRL-027": "clipboard-process-termination/ (exact-candidate audit-harness process-termination evidence)",
    "U-CLIP-OBSERVER-ACTIVITY-001": "clipboard-process-termination/ (exact-candidate observer behavior; synthetic only)",
    "U-CLIP-OBSERVER-ISOLATION-TEST-001": "clipboard-process-termination/ (exact-candidate observer behavior; synthetic only)",
    "U-CLIP-OBSERVER-TEST-MANIFEST-001": "clipboard-process-termination/ (exact-candidate audit test package evidence)",
    "U-CLIP-TARGET-AUDIT-ACTIVITY-001": "clipboard-process-termination/ (exact-candidate target audit behavior; synthetic only)",
    "U-CLIP-TARGET-MANIFEST-001": "clipboard-process-termination/ (exact-candidate audit target package evidence)",
    "U-VAULT-PASSWORD-DETAIL-COPY-001": "clipboard-process-termination/ (related Android process/clipboard limitation only; does not exercise production password-copy integration)",
}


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
        row["review_scope"] = (
            "Confirm the path remains absent from this exact candidate; explicitly accept or reject predecessor carry-forward."
            if removed
            else (
                "Reassess this row against exact candidate 703dc5e1 and its cited evidence. Previous review is context only; no disposition transfers automatically."
                if row.get("candidate_source_status") == "ChangedSinceReview"
                else "Verify cited evidence applicability to exact candidate 703dc5e1 and explicitly decide whether the predecessor disposition carries forward."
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

    main = update_csv(PREVIOUS_PACKET / "review-response-template.csv", ROOT / "review-response-template.csv", repo)
    removed = update_csv(PREVIOUS_PACKET / "removed-row-response-template.csv", ROOT / "removed-row-response-template.csv", repo, removed=True)
    changed = subprocess.check_output(
        ["git", "-C", str(repo), "diff", "--no-ext-diff", "--binary", f"{PRIOR_COMMIT}..{COMMIT}", "--", "app", "core", "feature"],
        stderr=subprocess.STDOUT,
    )
    (ROOT / "candidate-source-delta.patch").write_bytes(changed)

    target_ref = pathlib.Path("../t168-candidate-review-candidate-04d8da8-20261209/accepted-target")
    target_index_path = PREVIOUS_PACKET / "accepted-target" / TARGET_INDEX_REL
    target_index = json.loads(target_index_path.read_text(encoding="utf-8-sig"))
    if target_index["target_commit"] != TARGET or target_index["provenance"] != "TransformedTargetComparison":
        raise SystemExit("accepted target identity mismatch")

    binding = {
        "schema": "ChimaliT168CandidateReviewPacketV1",
        "candidate_commit": COMMIT,
        "candidate_tree": TREE,
        "previous_review_candidate": PRIOR_COMMIT,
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
        "reviewer_cells": "blank; candidate-specific disposition pending",
    }
    clipboard_manifest = ROOT / "clipboard-process-termination" / "evidence-manifest.json"
    if clipboard_manifest.is_file():
        binding["clipboard_process_termination_evidence_manifest_sha256"] = sha(clipboard_manifest.read_bytes())
    (ROOT / "candidate-binding.json").write_text(json.dumps(binding, indent=2) + "\n", encoding="utf-8")

    (ROOT / "independent-review-packet.md").write_text(
        f"""# T168 independent security review — candidate `703dc5e1`

## Exact candidate and capture

- Candidate commit/tree: `{COMMIT}` / `{TREE}`.
- Capture run: `{RUN_ID}`; API 35 Android Test ATD; trusted harness `{manifest['harness']['revision']}` / `{manifest['harness']['tree']}`.
- Capture: {len(manifest['suites'])} suite entries; {sum(int(s.get('tests', 0)) for s in manifest['suites'])} test cases recorded, {sum(int(s.get('successful', 0)) for s in manifest['suites'])} passed, {sum(int(s.get('skipped', 0)) for s in manifest['suites'])} skipped, {sum(int(s.get('failures', 0)) for s in manifest['suites'])} failures, {sum(int(s.get('errors', 0)) for s in manifest['suites'])} errors. Repository instruction coverage: {decision['repository']['InstructionPercent']}%.
- Accepted target: original `main` commit/tree `{TARGET}` / `{target_index['target_tree']}`; tested tree `{target_index['tested_tree']}`; run `{target_index['run_id']}`; AGP 9.5.1 transformed-target provenance. Read-back is in `{target_ref.as_posix()}`.
- Comparison: `TransformedTargetComparisonOnly`; comparison result `{decision['comparison_result']}`; collection `{decision['decisions']['collection']}`, tests `{decision['decisions']['tests']}`, floors `{decision['decisions']['floors']}`, compatibility `{decision['decisions']['comparison_compatibility']}`, regression `{decision['decisions']['regression']}`. Promotion eligible `{decision['promotion_eligible']}`; publication `{decision['decisions']['publication']}`; integration `{decision['decisions']['integration']}`.
- `:core:bluetooth` is proof-bound as `RemovedFromCandidate`; target baseline module counts are retained and the candidate aggregate uses its remaining code.
- Collector emitted a post-workload cleanup warning: `run-as: unknown package: com.chimali.fido2.test`; the capture otherwise completed and tests passed. Do not treat this warning as confirmed cleanup.

## Reviewer response requested

Review all {main['rows']} owner rows in `review-response-template.csv` and all {removed['rows']} removed-path rows in `removed-row-response-template.csv`. Complete the five reviewer columns for every row. For each predecessor disposition, explicitly accept or reject carry-forward after checking the cited evidence against this exact candidate. The predecessor review files under `prior-review-3e971cb/` are context only; no outcome transfers automatically.

Focus the source changes listed in `candidate-source-delta.patch`, including removal of the dead authentication chooser (`AuthenticationState.SelectingCredential`, its prompt-screen branch, and `CredentialSelectionDialog`) and clipboard observer test hardening. The active credential-management selection flow is separate and remains in scope. Assess whether prior focused runtime/heap supplements still apply to the exact current source. Identify any row needing new exact-candidate evidence as Unresolved; do not infer runtime, heap or production R8 behavior from host tests or source changes.

## Candidate-specific clipboard process-termination evidence

`clipboard-process-termination/` contains exact-candidate API 29 physical Mi A2 and API 35 Android Test ATD synthetic runs. In both, the marker remained observable after ordinary process termination and the scheduled 30-second deadline; the observer then performed an ownership-checked clear and verified absence. This supplement tests the audit harness and platform process boundary only; it does not exercise production password-copy integration, force-stop behavior, clipboard history/sync, or production signing/R8. One preflight attempt before the audit packages were installed is retained and explicitly excluded. The evidence manifest digest is bound in `candidate-binding.json`.

## Limits to retain

This result is a comparison-only result against a transformed AGP 9.5.1 target. It is not ordinary integration or release acceptance. Hosted integration, production signing/R8, live Bluetooth HID ceremony, untested OEM/runtime destinations, remaining sensitive-data runtime/heap applicability, and the collector cleanup warning remain separately reviewable/unverified. Raw HPROFs remain in the previously disclosed restricted location and are not included here.

## Integrity

Run `python -B verify-packet.py --repository <candidate-checkout>` from this directory. The candidate bundle and assessment are included; the accepted target and trusted harness are referenced from the prior exact-candidate packet to avoid duplicating large evidence files. `SHA256SUMS.txt` covers every file in this packet except itself.
""",
        encoding="utf-8",
    )
    (ROOT / "README.md").write_text(
        f"# T168 candidate review packet `703dc5e1`\n\nSee `independent-review-packet.md`. Exact candidate `{COMMIT}` / `{TREE}` has a complete API 35 capture and passing transformed-target comparison. Review is pending; the predecessor response for `3e971cb` is not approval of this candidate.\n",
        encoding="utf-8",
    )
    sums = []
    for path in sorted((p for p in ROOT.rglob("*") if p.is_file() and p.name != "SHA256SUMS.txt"), key=lambda p: p.relative_to(ROOT).as_posix()):
        sums.append(f"{sha(path.read_bytes())}  {path.relative_to(ROOT).as_posix()}")
    (ROOT / "SHA256SUMS.txt").write_text("\n".join(sums) + "\n", encoding="utf-8")
    print(json.dumps({"main_rows": main, "removed_rows": removed, "source_delta_bytes": len(changed), "decision": decision["comparison_result"]}, indent=2))


if __name__ == "__main__":
    main()
