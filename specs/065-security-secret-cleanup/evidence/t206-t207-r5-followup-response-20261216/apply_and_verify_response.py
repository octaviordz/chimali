#!/usr/bin/env python3
"""Verify T.A.'s response and create additive T181/T188/T207 ledger views."""

from __future__ import annotations

import argparse
import csv
import hashlib
import subprocess
from collections import Counter
from pathlib import Path

T181_ACCEPTS = {
    "U-FIDO-TEST-CREDENTIAL-ID-BUFFER-CLEANUP-001",
    "U-FIDO-INITIALIZER-WRITER-CONFIG-001",
    "U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001",
}
T188_ACCEPTS = {
    "U-APP-FIDO-LOG-ORDER-001",
    "U-FIDO-INITIALIZER-WRITER-CONFIG-001",
    "U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001",
}
T188_PRESERVE = "U-FIDO-TEST-CREDENTIAL-ID-BUFFER-CLEANUP-001"
EXPECTED_RESPONSE_HASHES = {
    "TA.txt": "0c8a6a654310647eff037fb60004391e8339111b317e10787d029ce31aee8f72",
    "r5-followup-response.csv": "d308e48918b2bcf3fe9449cdf14dd5e6b1b03023bdefdc1324b0fb330b0e6ec6",
    "credential-id-response.csv": "bbc0e33aed81f11ea496af82aa22098096e5637b7484e188c8b88a309de784b0",
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames or []), list(reader)


def write_csv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n", extrasaction="raise")
        writer.writeheader()
        writer.writerows(rows)


def verify_tree(repo: Path, commit: str, tree: str) -> None:
    actual = subprocess.check_output(
        ["git", "-C", str(repo), "show", "-s", "--format=%T", commit], text=True
    ).strip()
    if actual != tree:
        raise ValueError(f"candidate tree mismatch for {commit}: expected {tree}, got {actual}")


def counts(rows: list[dict[str, str]], key: str) -> Counter[str]:
    return Counter(row.get(key, "") for row in rows)


def append_fields(rows: list[dict[str, str]], fields: list[str], names: list[str]) -> list[str]:
    for row in rows:
        for name in names:
            row[name] = ""
    return fields + names


def overlay_rows(rows: list[dict[str, str]], usage_ids: set[str], disposition: str, response_file: str, response_sha: str, *, scope_note: str = "") -> None:
    matches = [row for row in rows if row.get("usage_id") in usage_ids]
    if {row.get("usage_id", "") for row in matches} != usage_ids:
        raise ValueError(f"ledger row set mismatch: expected {sorted(usage_ids)}")
    for row in matches:
        before = row.get("effective_disposition_after_overlay", row.get("current_disposition_after_overlay", ""))
        if before != "Unresolved":
            raise ValueError(f"expected unresolved base row {row.get('usage_id')}, got {before!r}")
        row["r5_followup_disposition"] = disposition
        row["r5_followup_response_file"] = response_file
        row["r5_followup_response_sha256"] = response_sha
        row["r5_followup_scope_note"] = scope_note
        row["effective_disposition_after_r5"] = disposition


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True, type=Path)
    parser.add_argument("--r4-ledgers", required=True, type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    repo = args.repository.resolve()
    base = args.r4_ledgers.resolve()

    for name, expected in EXPECTED_RESPONSE_HASHES.items():
        if sha(root / name) != expected:
            raise ValueError(f"reviewer-provided response hash mismatch: {name}")

    r5_headers, r5_rows = read_csv(root / "r5-followup-response.csv")
    credential_headers, credential_rows = read_csv(root / "credential-id-response.csv")
    expected_r5_ids = {
        "R5-01-SOURCE-SHA256-ERRATUM",
        "USAGE-U-APP-FIDO-LOG-ORDER-001",
        "USAGE-U-FIDO-INITIALIZER-WRITER-CONFIG-001",
        "USAGE-U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001",
    }
    if set(r5_headers) != {
        "review_item_id", "candidate_commit", "candidate_tree", "reviewer", "role",
        "authorship_independence_statement", "disposition", "rationale",
        "accepted_limitations", "response_artifact_sha256",
    }:
        raise ValueError("R5 response column set mismatch")
    if {row["review_item_id"] for row in r5_rows} != expected_r5_ids or len(r5_rows) != 4:
        raise ValueError("R5 response IDs are missing, extra, or duplicated")
    if len(credential_rows) != 1 or credential_rows[0]["review_item_id"] != "U-FIDO-TEST-CREDENTIAL-ID-BUFFER-CLEANUP-001":
        raise ValueError("credential-ID response ID mismatch")
    if not {"review_item_id", "task", "candidate_commit", "candidate_tree", "reviewer", "role", "independence_statement", "review_date", "disposition", "rationale", "accepted_limitations"} <= set(credential_headers):
        raise ValueError("credential-ID response columns incomplete")
    all_rows = r5_rows + credential_rows
    if any(row.get("reviewer") != "T. A." or row.get("role") != "Independent security reviewer" for row in all_rows):
        raise ValueError("reviewer identity mismatch")
    if any("See TA.txt" not in row.get("authorship_independence_statement", row.get("independence_statement", "")) for row in all_rows):
        raise ValueError("independence statement reference missing")
    if any(not row.get("rationale") and row in r5_rows for row in all_rows):
        raise ValueError("R5 rationale is blank")
    if any(not row.get("accepted_limitations") for row in all_rows):
        raise ValueError("review limitation field is blank")

    for row in all_rows:
        verify_tree(repo, row["candidate_commit"], row["candidate_tree"])
    disposition_by_id = {row["review_item_id"]: row["disposition"] for row in r5_rows}
    if disposition_by_id != {
        "R5-01-SOURCE-SHA256-ERRATUM": "Unresolved",
        "USAGE-U-APP-FIDO-LOG-ORDER-001": "Accepted with limitations",
        "USAGE-U-FIDO-INITIALIZER-WRITER-CONFIG-001": "Accepted with limitations",
        "USAGE-U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001": "Accepted with limitations",
    } or credential_rows[0]["disposition"] != "Accepted with limitations":
        raise ValueError("reviewer dispositions differ from the received response")

    ledger_names = [
        "r5_followup_disposition", "r5_followup_candidate_commit", "r5_followup_candidate_tree",
        "r5_followup_reviewer", "r5_followup_review_date", "r5_followup_response_file",
        "r5_followup_response_sha256", "r5_followup_rationale", "r5_followup_limitations",
        "r5_followup_independence", "r5_followup_scope_note", "effective_disposition_after_r5",
    ]

    # T181 task view: apply the three row dispositions explicitly scoped to T181.
    t181_fields, t181_rows = read_csv(base / "t207-t181-83-row-current-view-r4.csv")
    t181_fields = append_fields(t181_rows, t181_fields, ledger_names)
    t181_rows_by_usage = {row["usage_id"]: row for row in t181_rows}
    if len(t181_rows) != 83 or counts(t181_rows, "effective_disposition_after_overlay") != Counter({"Accepted with limitations": 47, "Unresolved": 36}):
        raise ValueError("T181 R4 base counts differ from verified baseline")
    t181_response_map = {
        "U-FIDO-TEST-CREDENTIAL-ID-BUFFER-CLEANUP-001": credential_rows[0],
        "U-FIDO-INITIALIZER-WRITER-CONFIG-001": next(row for row in r5_rows if row["review_item_id"] == "USAGE-U-FIDO-INITIALIZER-WRITER-CONFIG-001"),
        "U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001": next(row for row in r5_rows if row["review_item_id"] == "USAGE-U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001"),
    }
    for usage, response in t181_response_map.items():
        row = t181_rows_by_usage[usage]
        if row["effective_disposition_after_overlay"] != "Unresolved":
            raise ValueError(f"T181 expected unresolved base: {usage}")
        row.update({
            "r5_followup_disposition": "Accepted with limitations",
            "r5_followup_candidate_commit": response["candidate_commit"],
            "r5_followup_candidate_tree": response["candidate_tree"],
            "r5_followup_reviewer": "T. A.",
            "r5_followup_review_date": "2026-12-16",
            "r5_followup_response_file": "credential-id-response.csv" if usage == "U-FIDO-TEST-CREDENTIAL-ID-BUFFER-CLEANUP-001" else "r5-followup-response.csv",
            "r5_followup_response_sha256": EXPECTED_RESPONSE_HASHES["credential-id-response.csv"] if usage == "U-FIDO-TEST-CREDENTIAL-ID-BUFFER-CLEANUP-001" else EXPECTED_RESPONSE_HASHES["r5-followup-response.csv"],
            "r5_followup_rationale": response["rationale"],
            "r5_followup_limitations": response["accepted_limitations"],
            "r5_followup_independence": "Owner-confirmed cross-session independence; reviewer relies on the owner and cannot independently audit other sessions.",
            "r5_followup_scope_note": "T181-only update. The reviewer explicitly preserves the prior T188 credential-helper disposition.",
            "effective_disposition_after_r5": "Accepted with limitations",
        })
    for row in t181_rows:
        if not row["effective_disposition_after_r5"]:
            row["effective_disposition_after_r5"] = row["effective_disposition_after_overlay"]

    # T188 task view: only the three T188 rows accepted by this response change.
    t188_fields, t188_rows = read_csv(base / "t206-t188-review-tracking-r3.csv")
    t188_fields = append_fields(t188_rows, t188_fields, ledger_names)
    if len(t188_rows) != 96 or counts(t188_rows, "current_disposition_after_overlay") != Counter({"Accepted with limitations": 46, "Unresolved": 50}):
        raise ValueError("T188 R3 base counts differ from verified baseline")
    t188_rows_by_usage = {row["usage_id"]: row for row in t188_rows}
    t188_response_map = {
        row["review_item_id"].removeprefix("USAGE-"): row
        for row in r5_rows
        if row["review_item_id"].startswith("USAGE-")
    }
    # The T181-only credential acceptance does not supersede the T188 row.
    for usage in T188_ACCEPTS:
        response = t188_response_map[usage]
        row = t188_rows_by_usage[usage]
        if row["current_disposition_after_overlay"] != "Unresolved":
            raise ValueError(f"T188 expected unresolved base: {usage}")
        row.update({
            "r5_followup_disposition": "Accepted with limitations",
            "r5_followup_candidate_commit": response["candidate_commit"],
            "r5_followup_candidate_tree": response["candidate_tree"],
            "r5_followup_reviewer": "T. A.",
            "r5_followup_review_date": "2026-12-16",
            "r5_followup_response_file": "r5-followup-response.csv",
            "r5_followup_response_sha256": EXPECTED_RESPONSE_HASHES["r5-followup-response.csv"],
            "r5_followup_rationale": response["rationale"],
            "r5_followup_limitations": response["accepted_limitations"],
            "r5_followup_independence": "Owner-confirmed cross-session independence; reviewer relies on the owner and cannot independently audit other sessions.",
            "effective_disposition_after_r5": "Accepted with limitations",
        })
    preserved = t188_rows_by_usage[T188_PRESERVE]
    preserved["r5_followup_scope_note"] = "T181 reviewer response explicitly says the prior T188 credential-helper disposition remains unchanged."
    for row in t188_rows:
        if not row["effective_disposition_after_r5"]:
            row["effective_disposition_after_r5"] = row["current_disposition_after_overlay"]

    # T207's 136-ID union follows its disjoint source partitions. Apply only the
    # three T188 partition outcomes here; keep T181-only credential reassessment
    # separate so it cannot overwrite the preserved T188 status.
    t207_fields, t207_rows = read_csv(base / "t207-current-136id-ledger-r4.csv")
    t207_fields = append_fields(t207_rows, t207_fields, ledger_names)
    if len(t207_rows) != 136 or counts(t207_rows, "current_disposition_after_overlay") != Counter({"Accepted with limitations": 82, "Unresolved": 54}):
        raise ValueError("T207 R4 base counts differ from verified baseline")
    t207_rows_by_usage = {row["usage_id"]: row for row in t207_rows}
    for usage in T188_ACCEPTS:
        response = t188_response_map[usage]
        row = t207_rows_by_usage[usage]
        if row["decision_source"] != "T188 96-row response" or row["current_disposition_after_overlay"] != "Unresolved":
            raise ValueError(f"T207 source partition/base disposition mismatch: {usage}")
        row.update({
            "r5_followup_disposition": "Accepted with limitations",
            "r5_followup_candidate_commit": response["candidate_commit"],
            "r5_followup_candidate_tree": response["candidate_tree"],
            "r5_followup_reviewer": "T. A.",
            "r5_followup_review_date": "2026-12-16",
            "r5_followup_response_file": "r5-followup-response.csv",
            "r5_followup_response_sha256": EXPECTED_RESPONSE_HASHES["r5-followup-response.csv"],
            "r5_followup_rationale": response["rationale"],
            "r5_followup_limitations": response["accepted_limitations"],
            "r5_followup_independence": "Owner-confirmed cross-session independence; reviewer relies on the owner and cannot independently audit other sessions.",
            "effective_disposition_after_r5": "Accepted with limitations",
        })
    t207_rows_by_usage[T188_PRESERVE]["r5_followup_scope_note"] = "T181-only credential helper response is kept separate; the T188 source-partition disposition remains unchanged."
    for row in t207_rows:
        if not row["effective_disposition_after_r5"]:
            row["effective_disposition_after_r5"] = row["current_disposition_after_overlay"]

    final_t181 = counts(t181_rows, "effective_disposition_after_r5")
    final_t188 = counts(t188_rows, "effective_disposition_after_r5")
    final_t207 = counts(t207_rows, "effective_disposition_after_r5")
    expected_counts = (
        Counter({"Accepted with limitations": 50, "Unresolved": 33}),
        Counter({"Accepted with limitations": 49, "Unresolved": 47}),
        Counter({"Accepted with limitations": 85, "Unresolved": 51}),
    )
    if (final_t181, final_t188, final_t207) != expected_counts:
        raise ValueError(f"final ledger counts unexpected: {final_t181}; {final_t188}; {final_t207}")

    write_csv(root / "t207-t181-83-row-current-view-r5.csv", t181_fields, t181_rows)
    write_csv(root / "t206-t188-review-tracking-r4.csv", t188_fields, t188_rows)
    write_csv(root / "t207-current-136id-ledger-r5.csv", t207_fields, t207_rows)
    (root / "R5-Reconciliation.md").write_text(
        "# R5 follow-up reconciliation\n\n"
        "Derived additively from the verified R4 ledgers. Source ledger bytes are preserved.\n\n"
        "- T181: 50 Accepted with limitations / 33 Unresolved of 83. Three T181 rows were accepted.\n"
        "- T188: 49 Accepted with limitations / 47 Unresolved of 96. Three T188 rows were accepted; the credential-helper row retains its prior T188 decision.\n"
        "- T207: 85 Accepted with limitations / 51 Unresolved of 136. Only the three T188 source-partition rows are overlaid; the T181-only credential outcome remains separately visible in the T181 view.\n"
        "- R5-01 is Unresolved and not counted as a usage row.\n\n"
        "T181, T188, T168 and T189 remain open under their own criteria. No release, production, hosted-integration, publication or promotion acceptance is inferred.\n",
        encoding="utf-8",
        newline="\n",
    )
    print("PASS: reviewer response integrity, five IDs, four candidate trees, and additive ledger overlays verified")
    print("COUNTS: T181 50 accepted / 33 unresolved; T188 49 accepted / 47 unresolved; T207 85 accepted / 51 unresolved")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"FAIL: {error}")
