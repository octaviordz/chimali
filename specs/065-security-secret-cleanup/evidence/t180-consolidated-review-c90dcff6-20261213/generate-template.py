#!/usr/bin/env python3
"""Generate the T180 consolidated independent-review template for c90dcff6.

Builds one blank reviewer row per outstanding item:
- every usage_id with decision_required=true in the T177 c90 owner decision
  worklist (105 rows), enriched with the T178/T179 c90-bound evidence maps;
- every inventory reconciliation record (25 additions + 6 removals).

The four historical mapping discrepancies are usage rows already inside the
105; they are flagged via `flags=historical_mapping_discrepancy` rather than
duplicated. All reviewer columns are left blank; packet-owned columns are
immutable inputs for the reviewer.
"""

import csv
import json
import pathlib

EVIDENCE = pathlib.Path(__file__).resolve().parent
INPUTS = EVIDENCE / "inputs"
WORKLIST = INPUTS / "t169-c90-owner-decision-worklist.csv"
OWNER_RECON = INPUTS / "t168-owner-reconciliation-c90dcff6.csv"
INVENTORY = INPUTS / "t168-inventory-reconciliation-c90dcff6.csv"
DISCREPANCIES = INPUTS / "t169-c90-historical-mapping-discrepancies.csv"
T178_MAP = INPUTS / "t178-c90-app-core-vault-row-map.csv"
T179_MAP = INPUTS / "t179-c90-fido-macrobenchmark-row-map.csv"
OUT_CSV = EVIDENCE / "review-response-template.csv"
OUT_COUNTS = EVIDENCE / "review-scope-counts.json"

CANDIDATE = "c90dcff66996510ae0f74a2b2fbf94654fe0fc55"
TREE = "fac6ddcd75d9f2b6b84023a50e7e010af0a956e2"

FIELDNAMES = [
    "review_item_id",
    "item_kind",
    "flags",
    "usage_id",
    "record_type",
    "record_id",
    "source_path",
    "candidate_commit",
    "candidate_tree",
    "candidate_source_sha256",
    "source_status",
    "prior_disposition",
    "effective_disposition",
    "decision_required",
    "decision_reason",
    "prior_review_evidence",
    "mapped_c90_assertions_and_terminal_events",
    "exact_c90_evidence_paths",
    "prior_or_supplemental_evidence",
    "applicability_limits_and_gaps",
    "proposed_next_action",
    "question_for_reviewer",
    "reviewer_disposition",
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_limitations",
    "reviewer_rationale",
]

REVIEWER_FIELDS = FIELDNAMES[22:]


def load_csv(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def map_by_id(path):
    return {r["usage_id"]: r for r in load_csv(path)}


def merge_evidence(*parts):
    seen = []
    for part in parts:
        for p in str(part or "").split(";"):
            p = p.strip()
            if p and p not in seen:
                seen.append(p)
    return "; ".join(seen)


def main():
    worklist = load_csv(WORKLIST)
    decision_rows = [r for r in worklist if r["decision_required"] == "true"]
    inventory = load_csv(INVENTORY)
    discrepancies = {r["usage_id"] for r in load_csv(DISCREPANCIES)}
    t178 = map_by_id(T178_MAP)
    t179 = map_by_id(T179_MAP)

    out = []
    for r in decision_rows:
        uid = r["usage_id"]
        m = t178.get(uid) or t179.get(uid) or {}
        flags = []
        if uid in discrepancies:
            flags.append("historical_mapping_discrepancy")
        if r["source_status"] in ("changed", "still removed"):
            flags.append("c90_source_" + r["source_status"].replace(" ", "_"))
        evidence = merge_evidence(
            m.get("exact_c90_evidence_paths", ""),
            r.get("prior_review_evidence", ""),
        )
        out.append(
            {
                "review_item_id": "USAGE-" + uid,
                "item_kind": "usage_owner_decision",
                "flags": ";".join(flags),
                "usage_id": uid,
                "record_type": "",
                "record_id": "",
                "source_path": r["source_path"],
                "candidate_commit": r["candidate_commit"],
                "candidate_tree": r["candidate_tree"],
                "candidate_source_sha256": r["candidate_source_sha256"],
                "source_status": r["source_status"],
                "prior_disposition": r["prior_disposition"],
                "effective_disposition": r["effective_disposition"],
                "decision_required": r["decision_required"],
                "decision_reason": r["decision_reason"],
                "prior_review_evidence": r["prior_review_evidence"],
                "mapped_c90_assertions_and_terminal_events": m.get(
                    "c90_exact_assertions_and_terminal_events", ""
                ),
                "exact_c90_evidence_paths": m.get("exact_c90_evidence_paths", ""),
                "prior_or_supplemental_evidence": merge_evidence(
                    m.get("prior_or_supplemental_evidence", ""),
                    r.get("prior_scope_and_limits", ""),
                ),
                "applicability_limits_and_gaps": m.get(
                    "applicability_limits_and_gaps", r.get("prior_scope_and_limits", "")
                ),
                "proposed_next_action": r.get("next_action", ""),
                "question_for_reviewer": (
                    "Independently reassess this usage row against exact "
                    "candidate c90dcff6 / tree fac6ddcd using the mapped "
                    "c90-bound and prior evidence. Confirm, limit, or reject "
                    "the effective disposition with rationale; do not inherit "
                    "group-review outcomes."
                ),
                **{k: "" for k in REVIEWER_FIELDS},
            }
        )

    for r in inventory:
        rid = r["record_id"]
        out.append(
            {
                "review_item_id": "INV-" + r["record_type"].upper() + "-" + rid,
                "item_kind": "inventory_" + r["record_type"],
                "flags": "",
                "usage_id": r.get("canonical_usage_ids", "") or r.get("mapped_usage_ids", ""),
                "record_type": r["record_type"],
                "record_id": rid,
                "source_path": r["source_path"],
                "candidate_commit": r["candidate_commit"],
                "candidate_tree": r["candidate_tree"],
                "candidate_source_sha256": r["candidate_source_sha256"],
                "source_status": r["candidate_source_status"],
                "prior_disposition": "",
                "effective_disposition": "",
                "decision_required": "true",
                "decision_reason": "inventory reconciliation record",
                "prior_review_evidence": "",
                "mapped_c90_assertions_and_terminal_events": "",
                "exact_c90_evidence_paths": "inputs/t168-inventory-reconciliation-c90dcff6.csv",
                "prior_or_supplemental_evidence": merge_evidence(
                    r.get("canonical_usage_ids", ""),
                    "proposed: " + r.get("reviewer_decision", ""),
                ),
                "applicability_limits_and_gaps": r.get("next_action", ""),
                "proposed_next_action": r.get("next_action", ""),
                "question_for_reviewer": (
                    "Confirm or reject the proposed inventory decision for "
                    "this " + r["record_type"] + " record against exact "
                    "candidate c90dcff6 / tree fac6ddcd. The proposal is "
                    "inherited context, not an acceptance."
                ),
                **{k: "" for k in REVIEWER_FIELDS},
            }
        )

    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(out)

    counts = {
        "candidate_commit": CANDIDATE,
        "candidate_tree": TREE,
        "usage_owner_decision_rows": len(decision_rows),
        "inventory_decision_rows": len(inventory),
        "total_template_rows": len(out),
        "usage_effective_dispositions": {},
        "inventory_record_types": {},
        "flagged_mapping_discrepancies": sorted(discrepancies),
        "flagged_changed_sources": sum(
            1 for r in decision_rows if r["source_status"] in ("changed", "still removed")
        ),
        "rows_with_c90_map_evidence": sum(
            1 for r in out if r["item_kind"] == "usage_owner_decision" and r["exact_c90_evidence_paths"]
        ),
        "reviewer_fields": REVIEWER_FIELDS,
    }
    for r in decision_rows:
        counts["usage_effective_dispositions"][r["effective_disposition"]] = (
            counts["usage_effective_dispositions"].get(r["effective_disposition"], 0) + 1
        )
    for r in inventory:
        counts["inventory_record_types"][r["record_type"]] = (
            counts["inventory_record_types"].get(r["record_type"], 0) + 1
        )
    OUT_COUNTS.write_text(json.dumps(counts, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT_CSV} rows={len(out)}")
    print(json.dumps({k: v for k, v in counts.items() if k != "reviewer_fields"}, indent=2))


if __name__ == "__main__":
    main()
