#!/usr/bin/env python3
"""Create additive R10 ledgers from the verified T.A. R1 response."""

from __future__ import annotations

import csv
import io
import json
import zipfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[4]
ARCHIVE = HERE / "TA-R1.zip"
DECISION_OUT = HERE / "decision-ledger-r10.csv"
ADDENDUM_OUT = HERE / "t234-rerun-addendum-r10.csv"
SUMMARY_OUT = HERE / "reconciliation-summary-r10.json"

BASES = {
    "T181": (ROOT / "specs/065-security-secret-cleanup/evidence/t181-t188-search-staging-admission-review-response-r9-20261216/t181-83-row-current-view-r9.csv", "effective_disposition_after_r9"),
    "T188": (ROOT / "specs/065-security-secret-cleanup/evidence/t181-t188-search-staging-admission-review-response-r9-20261216/t188-96-row-current-view-r9.csv", "effective_disposition_after_r9"),
    "T207": (ROOT / "specs/065-security-secret-cleanup/evidence/t181-t188-search-staging-admission-review-response-r9-20261216/t207-136id-ledger-r9-unchanged.csv", "effective_disposition_after_r8"),
}


def read_csv_bytes(data: bytes) -> tuple[list[str], list[dict[str, str]]]:
    reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig", errors="strict"), newline=""))
    return list(reader.fieldnames or []), list(reader)


def read_csv_path(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    return read_csv_bytes(path.read_bytes())


def write_csv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n", extrasaction="raise")
        writer.writeheader()
        writer.writerows(rows)


def find_row(rows: list[dict[str, str]], row_id: str, task: str) -> int:
    aliases = {row_id}
    if row_id.startswith("USAGE-"):
        aliases.add(row_id.removeprefix("USAGE-"))
    else:
        aliases.add(f"USAGE-{row_id}")
    matches = [
        index
        for index, row in enumerate(rows)
        if row.get("review_item_id", "") in aliases or row.get("usage_id", "") in aliases
    ]
    assert len(matches) == 1, f"{task}: expected one ledger row for {row_id}; found {len(matches)}"
    return matches[0]


def main() -> None:
    for output in (DECISION_OUT, ADDENDUM_OUT, SUMMARY_OUT):
        if output.exists():
            raise FileExistsError(f"refusing to overwrite existing additive output: {output}")

    with zipfile.ZipFile(ARCHIVE) as archive:
        decisions_fields, decisions = read_csv_bytes(archive.read("decisions.csv"))
        addendum_fields, addendum = read_csv_bytes(archive.read("T234-addendum-only.csv"))

    decision_fields = ["record_kind", *decisions_fields]
    decision_records = [{"record_kind": "consolidated-r1", **row} for row in decisions]
    addendum_records = [{"record_kind": "t234-candidate-i-addendum", **row} for row in addendum]
    write_csv(DECISION_OUT, decision_fields, decision_records)
    write_csv(ADDENDUM_OUT, ["record_kind", *addendum_fields], addendum_records)

    summary: dict[str, object] = {
        "reviewer": "T. A.",
        "review_date": "2026-12-16",
        "review_archive": "TA-R1.zip",
        "main_decision_count": len(decisions),
        "main_decisions_by_scope": dict(Counter(row["review_scope"] for row in decisions)),
        "separate_t234_rerun_addendum_count": len(addendum),
        "duplicate_handling": {
            "R4.csv": "12-row mirror of T231-T235 decisions; excluded from additional decision count",
            "T224-reference-only.csv": "two search-use-case references already represented in T225; excluded from additional decision count",
            "T234-addendum-only.csv": "three separate candidate-I decisions, preserved as an additive candidate overlay; not included in the 29 main decisions or unique-row tally",
        },
        "ledgers": {},
    }

    for task, (path, base_status_field) in BASES.items():
        fields, rows = read_csv_path(path)
        source_count = len(rows)
        assert source_count == {"T181": 83, "T188": 96, "T207": 136}[task]
        matching = [row for row in decisions if row["review_scope"] == task]
        assert len(matching) == {"T181": 14, "T188": 11, "T207": 4}[task]
        addendum_matching = [row for row in addendum if row["review_scope"] == task]
        if task in {"T181", "T188", "T207"}:
            assert len(addendum_matching) == 1

        added_fields = [
            "r10_followup_disposition",
            "r10_batch_task",
            "r10_candidate_commit",
            "r10_candidate_tree",
            "r10_reviewer",
            "r10_review_date",
            "r10_response_archive_sha256",
            "r10_evidence_refs",
            "r10_rationale",
            "r10_limitations",
            "r10_independence_statement",
            "t234_rerun_candidate_i_disposition",
            "t234_rerun_candidate_i_commit",
            "t234_rerun_candidate_i_tree",
            "t234_rerun_candidate_i_reviewer",
            "t234_rerun_candidate_i_rationale",
            "t234_rerun_candidate_i_limitations",
            "effective_disposition_after_r10",
        ]
        for field in added_fields:
            assert field not in fields, f"{task}: additive field already exists: {field}"
        fields.extend(added_fields)

        for decision in matching:
            index = find_row(rows, decision["review_row_id"], task)
            target = rows[index]
            key = target.get("review_item_id", target.get("usage_id", ""))
            assert not target.get("r10_followup_disposition"), f"{task}: duplicate R10 overlay: {key}"
            target.update(
                {
                    "r10_followup_disposition": decision["disposition"],
                    "r10_batch_task": decision["batch_task"],
                    "r10_candidate_commit": decision["candidate_commit"],
                    "r10_candidate_tree": decision["candidate_tree"],
                    "r10_reviewer": f"{decision['reviewer_name']} | {decision['reviewer_role']}",
                    "r10_review_date": decision["review_date"],
                    "r10_response_archive_sha256": "fd9e3d78070d9dac8b4fe42d0ca4cd01c18fa3cb28d618fff1068bbf12c410a6",
                    "r10_evidence_refs": decision["evidence_refs"],
                    "r10_rationale": decision["rationale"],
                    "r10_limitations": decision["limitations"],
                    "r10_independence_statement": decision["independence_statement"],
                }
            )

        for decision in addendum_matching:
            index = find_row(rows, decision["review_row_id"], task)
            target = rows[index]
            target.update(
                {
                    "t234_rerun_candidate_i_disposition": decision["disposition"],
                    "t234_rerun_candidate_i_commit": decision["candidate_commit"],
                    "t234_rerun_candidate_i_tree": decision["candidate_tree"],
                    "t234_rerun_candidate_i_reviewer": f"{decision['reviewer_name']} | {decision['reviewer_role']}",
                    "t234_rerun_candidate_i_rationale": decision["rationale"],
                    "t234_rerun_candidate_i_limitations": decision["limitations"],
                }
            )

        before = Counter(row[base_status_field] for row in rows)
        after_counts: Counter[str] = Counter()
        promoted: list[str] = []
        for row in rows:
            before_status = row[base_status_field]
            overlay = row.get("r10_followup_disposition", "")
            # The response contains no rejection; retain any pre-existing rejection fail-closed.
            if before_status == "Rejected":
                effective = "Rejected"
            elif before_status == "Accepted with limitations" or overlay == "Accepted with limitations":
                effective = "Accepted with limitations"
            else:
                effective = before_status
            row["effective_disposition_after_r10"] = effective
            if before_status == "Unresolved" and effective == "Accepted with limitations":
                promoted.append(row.get("review_item_id", row.get("usage_id", "")))
            after_counts[effective] += 1

        assert source_count == sum(after_counts.values())
        if task == "T181":
            assert before["Accepted with limitations"] == 55 and before["Unresolved"] == 28
            assert after_counts["Accepted with limitations"] == 65 and after_counts["Unresolved"] == 18
        elif task == "T188":
            assert before["Accepted with limitations"] == 52 and before["Unresolved"] == 44
            assert after_counts["Accepted with limitations"] == 60 and after_counts["Unresolved"] == 36
        else:
            assert before["Accepted with limitations"] == 89 and before["Unresolved"] == 47
            # CTAP response-builder was already accepted in the unique-row T207 ledger;
            # this new 0be6f33c decision is retained as a candidate-specific overlay.
            assert after_counts["Accepted with limitations"] == 92 and after_counts["Unresolved"] == 44

        out = HERE / f"{task.lower()}-ledger-r10.csv"
        write_csv(out, fields, rows)
        summary["ledgers"][task] = {
            "base_file": str(path.relative_to(ROOT)).replace("\\", "/"),
            "base_status_field": base_status_field,
            "rows": source_count,
            "before": dict(before),
            "after": dict(after_counts),
            "newly_accepted_rows": sorted(promoted),
            "overlay_rows": len(matching),
            "separate_t234_candidate_i_rows": len(addendum_matching),
            "output": out.name,
        }

    SUMMARY_OUT.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print("PASS: R10 additive overlays preserve base ledger rows and candidate-specific history")
    for task, result in summary["ledgers"].items():
        print(f"{task}: {result['before']} -> {result['after']}; new accepted rows={len(result['newly_accepted_rows'])}")
    print(f"Main decisions: {len(decisions)}; separate T234 rerun addendum: {len(addendum)}")


if __name__ == "__main__":
    main()
