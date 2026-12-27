#!/usr/bin/env python3
"""Create a candidate-scoped eligibility overlay without rewriting prior ledgers."""
from __future__ import annotations

import csv
import hashlib
import subprocess
from collections import Counter
from pathlib import Path


def read(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    root = Path(__file__).resolve().parent
    evidence = root.parent
    repo = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
    subprocess.run(["python", str(root / "verify_addendum.py"), "--repository", str(repo)], check=True)

    source = read(root / "eligibility.csv")
    t188_crosswalk = read(evidence / "t188-f5-review-response-verification-20261217" / "t188-f5-current-source-crosswalk-r11.csv")
    t181_ledger = read(evidence / "t206-t207-ta-r1-response-verification-20261216" / "t181-ledger-r10.csv")
    overlay: list[dict[str, str]] = []
    for row in source:
        eligible = row["eligibility"] == "Eligible subject to intake verification"
        baseline_ledger = ""
        baseline_candidate = ""
        baseline_disposition = ""
        source_relation = "No cross-candidate equivalence asserted"
        if row["task"] == "T188":
            current = next(item for item in t188_crosswalk if item["review_item_id"] == row["review_item_id"])
            baseline_ledger = "T188 current-source R11"
            baseline_candidate = current["current_head"]
            baseline_disposition = current["provisional_reconciled_disposition"]
            path = current["f5_source_path"]
            candidate_blob = subprocess.run(["git", "rev-parse", f"{row['candidate_commit']}:{path}"], cwd=repo, capture_output=True, text=True)
            head_blob = subprocess.run(["git", "rev-parse", f"{baseline_candidate}:{path}"], cwd=repo, capture_output=True, text=True)
            if candidate_blob.returncode == 0 and head_blob.returncode == 0:
                source_relation = "Source Git blob matches R11 head; evidence remains candidate-bound"
                if candidate_blob.stdout.strip() != head_blob.stdout.strip():
                    source_relation = "Source Git blob differs from R11 head; no carry-forward"
            elif candidate_blob.returncode != 0 and head_blob.returncode != 0:
                source_relation = "Source path absent at both commits; removal disposition remains candidate-bound"
            elif candidate_blob.returncode == 0:
                source_relation = "Source path exists only at reviewed candidate; no carry-forward"
            else:
                source_relation = "Source path exists only at R11 head; no carry-forward"
        else:
            prior = next(item for item in t181_ledger if item["review_item_id"] == row["review_item_id"])
            baseline_ledger = "T181 R10"
            baseline_candidate = "c90dcff66996510ae0f74a2b2fbf94654fe0fc55 (historical base)"
            baseline_disposition = prior["effective_disposition_after_r10"]
        overlay.append({
            "packet": row["packet"], "task": row["task"], "review_item_id": row["review_item_id"],
            "candidate_commit": row["candidate_commit"], "candidate_tree": row["candidate_tree"],
            "reviewer_disposition": row["disposition"], "reviewer": row["reviewer"], "review_date": row["date"],
            "eligibility_source": row["eligibility"],
            "formal_review_status": "Eligible after intake verification" if eligible else "Supplemental; separate eligible reviewer required",
            "baseline_ledger": baseline_ledger, "baseline_candidate": baseline_candidate,
            "baseline_disposition": baseline_disposition, "source_relation_to_baseline": source_relation,
            "scope_rule": "Exact packet/task/item/commit/tree only; no cross-candidate or cross-register transfer",
        })

    out_csv = root / "candidate-specific-eligibility-overlay.csv"
    with out_csv.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(overlay[0]))
        writer.writeheader()
        writer.writerows(overlay)

    t188_base = evidence / "t188-f5-review-response-verification-20261217" / "t188-candidate-aware-effective-r11.csv"
    t181_base = evidence / "t206-t207-ta-r1-response-verification-20261216" / "t181-ledger-r10.csv"
    t188_rows, t181_rows = read(t188_base), read(t181_base)
    t188_counts = Counter(row["candidate_aware_current_disposition"] for row in t188_rows)
    t181_counts = Counter(row["effective_disposition_after_r10"] for row in t181_rows)
    eligible = [row for row in overlay if row["formal_review_status"] == "Eligible after intake verification"]
    t188_eligible = [row for row in eligible if row["task"] == "T188"]
    t181_eligible = [row for row in eligible if row["task"] == "T181"]
    supplemental = [row for row in overlay if row["formal_review_status"].startswith("Supplemental")]
    relation_counts = Counter(row["source_relation_to_baseline"] for row in t188_eligible)

    # Build a new additive R12 view only where the addendum names the exact R11 HEAD.
    # Older candidate-bound decisions stay in the separate overlay and are not carried forward.
    r12 = [dict(row) for row in t188_rows]
    extra = ("t206_eligibility", "t206_candidate_commit", "t206_candidate_tree", "t206_reviewer",
             "t206_review_date", "t206_formal_review_status", "r12_effective_disposition", "r12_basis")
    for row in r12:
        for field in extra:
            row[field] = ""
        row["r12_effective_disposition"] = row["candidate_aware_current_disposition"]
        row["r12_basis"] = "R11 current-source disposition preserved"
    applied_ids: list[str] = []
    for item in t188_eligible:
        if item["candidate_commit"] != item["baseline_candidate"]:
            continue
        target = next(row for row in r12 if row["review_item_id"] == item["review_item_id"])
        target["t206_eligibility"] = item["formal_review_status"]
        target["t206_candidate_commit"] = item["candidate_commit"]
        target["t206_candidate_tree"] = item["candidate_tree"]
        target["t206_reviewer"] = item["reviewer"]
        target["t206_review_date"] = item["review_date"]
        target["t206_formal_review_status"] = item["reviewer_disposition"]
        target["r12_effective_disposition"] = item["reviewer_disposition"]
        target["r12_basis"] = "Exact R11 HEAD candidate; T206 eligible disposition applied"
        applied_ids.append(item["review_item_id"])
    expected_head_ids = {
        "USAGE-U-FIDO-LOG-DIRECTORY-CONTRACT-OWNER-001",
        "USAGE-U-FIDO-LEGACY-REPOSITORY-API-OWNER-001",
        "USAGE-U-FIDO-BIOMETRIC-PROMPT-IDENTITY-BOUNDARY-001",
    }
    if set(applied_ids) != expected_head_ids:
        raise SystemExit(f"FAIL: exact-head T188 overlay set changed unexpectedly: {sorted(applied_ids)}")
    r12_path = root / "t188-candidate-aware-effective-r12.csv"
    with r12_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(r12[0]))
        writer.writeheader()
        writer.writerows(r12)
    r12_counts = Counter(row["r12_effective_disposition"] for row in r12)

    # T181 R10 is a c90 view; preserve it and emit only the exact c3116-bound row overlay.
    t181_overlay = []
    for item in t181_eligible:
        prior = next(row for row in t181_ledger if row["review_item_id"] == item["review_item_id"])
        t181_overlay.append({
            "task": "T181", "review_item_id": item["review_item_id"], "candidate_commit": item["candidate_commit"],
            "candidate_tree": item["candidate_tree"], "reviewer_disposition": item["reviewer_disposition"],
            "reviewer": item["reviewer"], "review_date": item["review_date"],
            "eligibility": item["formal_review_status"], "historical_r10_candidate_disposition": prior["effective_disposition_after_r10"],
            "r10_transfer": "No transfer: R10 is historical c90 candidate view; preserve separately",
        })
    with (root / "t181-candidate-specific-overlay-ta-20261217.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(t181_overlay[0]))
        writer.writeheader()
        writer.writerows(t181_overlay)

    # Attach baseline references only; do not rewrite either sealed/current ledger.
    report = f"""# T206 eligibility addendum verification and candidate-aware reconciliation

Date: 2026-12-17  
Reviewer: T. A.  
Addendum scope: eligibility update only; original technical dispositions and limitations remain unchanged.

## Integrity and intake result

- `verify_addendum.py --repository <checkout>` passed: archive SHA-256, ZIP CRC, embedded and extracted manifests, preserved original response verification, all 18 exact packet/task/item/commit/tree matches, and live Git commit-to-tree resolution.
- Addendum archive SHA-256: `6d84c01746843abb4b703aeb275de5d7872c40b78c281948e8f6d64a5a891123`.
- Addendum manifest SHA-256: `febc1f7a3588994f4979f46b024f145c73d06a2d418193e0ba4712f3ef49a2c2`.
- The owner’s cross-session independence attestation is recorded by the reviewer in `addendum.md`; reviewer states they did not author the relevant implementation, tests, or original T188 assessment. Prior f5/R1 review participation remains disclosed.

## Verified eligibility overlay

- Eligible after intake verification: **{len(eligible)}** decisions — **{len(t188_eligible)} T188** and **{len(t181_eligible)} T181**.
- Supplemental only: **{len(supplemental)}** decision — A5 / T188 / `USAGE-U-FIDO-PAIRED-HOST-MODEL-001` (T242). A different eligible reviewer is required by that child packet’s non-authorship rule.
- Every addendum decision remains `Accepted with limitations`; eligibility changes formal-review credit only, not technical scope or limitations.
- `candidate-specific-eligibility-overlay.csv` records every decision and its exact candidate binding. No acceptance is transferred between candidates, T181/T188, or T241.
- For the 16 eligible T188 decisions, source comparison to the R11 head is recorded row by row: {dict(relation_counts)}. Even identical source blobs do not transfer the candidate-bound test/review decision to another candidate.

## Ledger reconciliation and counts

The source ledgers are preserved byte-for-byte. Their existing views remain:

- T188 current-source R11 baseline: **{t188_counts.get('Accepted with limitations', 0)} Accepted with limitations / {t188_counts.get('Unresolved', 0)} Unresolved** across {len(t188_rows)} rows.
- T181 R10 baseline: **{t181_counts.get('Accepted with limitations', 0)} Accepted with limitations / {t181_counts.get('Unresolved', 0)} Unresolved** across {len(t181_rows)} rows.

An additive T188 R12 view applies the new disposition only when the decision's commit exactly equals the R11 head (`c3116e95`). It changes `USAGE-U-FIDO-LEGACY-REPOSITORY-API-OWNER-001` from Unresolved to Accepted with limitations; the other exact-head rows were already Accepted with limitations. R12 is therefore **70 Accepted with limitations / 26 Unresolved**. The original R11 file remains unchanged. The 13 eligible T188 decisions bound to other commits stay in the candidate-specific overlay; identical source blobs alone do not transfer their test/review decisions. T181's one accepted decision is bound to `c3116e95`, while T181 R10 is a `c90dcff6` view. It is recorded as a one-row candidate overlay and is not added to the historical R10 aggregate.

The addendum is candidate-specific and does not authorize transferring any disposition to another candidate or register. T188 R11 is preserved as the 69/27 baseline; the additive R12 view applies the T206 acceptance to the three assessments bound to its exact `c3116e95` head (two already accepted, one changed from unresolved), producing 70/26. The other 13 eligible T188 decisions remain in the separate overlay because their reviewed commits differ from R11's head. T181 R10 remains 65/18 at its historical `c90dcff6` view; the c3116e95 T181 disposition is recorded as a one-row candidate overlay and does not alter that historical aggregate. For review intake, the outstanding replacement-review requirement arising from this addendum is now **one** separate eligible T242 review; the 17 eligible decisions no longer need a replacement reviewer. T242 remains supplemental. No T241 count is added.

## Remaining review and task blockers

1. Obtain a different eligible reviewer for the sealed T242 child packet; preserve the A5 response as supplemental context.
2. Keep the remaining 26 unresolved rows in T188 R12 and 18 unresolved rows in the historical T181 R10 view open until their exact-candidate criteria are met; T181 needs a complete candidate-aware refresh before a new aggregate can be declared.
3. T181, T188, T207, T168, and T189 task closure criteria remain separate. This addendum does not grant closure, production, release, hosted integration, publication, or promotion acceptance.
4. Preserve the A0 erratum: the packet text says five host reports, while the sealed evidence contains two XML suites and 16 passing tests total (12 + 4).

## Preserved inputs

- T188 baseline: `t188-f5-review-response-verification-20261217/t188-candidate-aware-effective-r11.csv` (SHA-256 `{digest(t188_base)}`).
- T181 baseline: `t206-t207-ta-r1-response-verification-20261216/t181-ledger-r10.csv` (SHA-256 `{digest(t181_base)}`).
- Original combined response and historical f5 ledger are not modified by this overlay.
"""
    (root / "T206-VERIFICATION-AND-RECONCILIATION.md").write_text(report, encoding="utf-8")
    print(f"Wrote {out_csv.name} ({len(overlay)} rows) and T206-VERIFICATION-AND-RECONCILIATION.md")
    print(f"T188 baseline: {t188_counts.get('Accepted with limitations', 0)} accepted / {t188_counts.get('Unresolved', 0)} unresolved; T181 baseline: {t181_counts.get('Accepted with limitations', 0)} accepted / {t181_counts.get('Unresolved', 0)} unresolved")
    print(f"T188 exact-HEAD R12: {r12_counts.get('Accepted with limitations', 0)} accepted / {r12_counts.get('Unresolved', 0)} unresolved; exact-head T206 overlays: {len(applied_ids)} ({', '.join(applied_ids)})")
    print(f"Eligible formal decisions: {len(eligible)} ({len(t188_eligible)} T188, {len(t181_eligible)} T181); supplemental: {len(supplemental)}")


if __name__ == "__main__":
    main()
