#!/usr/bin/env python3
"""Build the T185 136-ID reconciliation ledger.

Joins the sealed T180 independent-review response (136 rows) with the T181
tracking CSV (83 unresolved usage-owner rows) and partitions every row into
the Phase-33 ledger buckets. Read-only: writes only into this directory.
"""
import csv
import hashlib
import os

BASE = os.path.dirname(os.path.abspath(__file__))
EVID = os.path.dirname(BASE)
RESPONSE = os.path.join(
    EVID, "t180-independent-review-response-c90dcff6-20261213",
    "review-response-completed.csv",
)
TRACKING = os.path.join(
    EVID, "t181-unresolved-review-triage-20261213", "t181-tracking.csv",
)
OUT = os.path.join(BASE, "t185-136id-ledger.csv")

REMOVAL_LIMITS = (
    "Accepted with limitations (2026-12-13 removal reassessment): scoped removal "
    "claims only; searches do not prove absence of reflection-constructed names, "
    "generated artifacts outside the committed tree, or untested-variant behavior; "
    "build evidence does not establish release/R8 or heap/provider cleanup. "
    "Source: t181-unresolved-review-triage-20261213/reviewer-response-20261213-removal-rows.md"
)


def partition(tr):
    """Map a tracking row to its Phase-33 ledger partition."""
    s = tr["review_status"]
    if s == "accepted_with_limitations":
        return "focused_removal_decision"
    if s == "open_pending_reassessment":
        return "r3" if "emulator-api35" in tr["new_evidence_path"] else "r2"
    if s == "open":
        return "external_gate"
    return "precondition_gap"


def main():
    with open(RESPONSE, encoding="utf-8-sig", newline="") as f:
        response = list(csv.DictReader(f))
    with open(TRACKING, encoding="utf-8-sig", newline="") as f:
        tracking = {r["usage_id"]: r for r in csv.DictReader(f)}

    assert len(response) == 136, len(response)
    assert len(tracking) == 83, len(tracking)

    # Every tracking row must correspond to an Unresolved usage_owner row.
    resp_by_usage = {}
    for r in response:
        if r["item_kind"] == "usage_owner_decision":
            resp_by_usage.setdefault(r["usage_id"], []).append(r)
    for uid, tr in tracking.items():
        assert uid in resp_by_usage, uid
        assert len(resp_by_usage[uid]) == 1, uid
        assert resp_by_usage[uid][0]["reviewer_disposition"] == "Unresolved", uid

    fieldnames = [
        "review_item_id", "item_kind", "usage_id", "record_type", "record_id",
        "source_path", "original_reviewer_disposition", "ledger_partition",
        "tracking_review_status", "tracking_disposition", "new_evidence_path",
        "gap_category", "applicability_limits_and_gaps",
        "reviewer_runtime_applicability_and_evidence",
        "reviewer_heap_applicability_and_evidence", "reviewer_limitations",
        "notes",
    ]
    out_rows = []
    for r in response:
        kind = r["item_kind"]
        uid = r["usage_id"]
        tr = tracking.get(uid)
        if kind == "usage_owner_decision" and tr is not None:
            part = partition(tr)
            status = tr["review_status"]
            disp = tr["disposition"]
            ev = tr["new_evidence_path"]
            gap = tr["gap_category"]
            limits = tr["reviewer_stated_gap"]
            notes = ""
            if part == "focused_removal_decision":
                notes = REMOVAL_LIMITS
        elif kind == "usage_owner_decision":
            part = "accepted_owner"
            status = disp = ev = gap = ""
            limits = r["applicability_limits_and_gaps"]
            notes = ""
        else:  # inventory_addition / inventory_removal
            part = "accepted_inventory"
            status = disp = ev = gap = ""
            limits = r["applicability_limits_and_gaps"]
            notes = "inventory record; usage_id may repeat across records"
        out_rows.append({
            "review_item_id": r["review_item_id"],
            "item_kind": kind,
            "usage_id": uid,
            "record_type": r["record_type"],
            "record_id": r["record_id"],
            "source_path": r["source_path"],
            "original_reviewer_disposition": r["reviewer_disposition"],
            "ledger_partition": part,
            "tracking_review_status": status,
            "tracking_disposition": disp,
            "new_evidence_path": ev,
            "gap_category": gap,
            "applicability_limits_and_gaps": limits,
            "reviewer_runtime_applicability_and_evidence":
                r["reviewer_runtime_applicability_and_evidence"],
            "reviewer_heap_applicability_and_evidence":
                r["reviewer_heap_applicability_and_evidence"],
            "reviewer_limitations": r["reviewer_limitations"],
            "notes": notes,
        })

    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(out_rows)

    # Partition summary printed for the README.
    from collections import Counter
    c = Counter(r["ledger_partition"] for r in out_rows)
    print(dict(c))
    unresolved_parts = Counter(
        r["ledger_partition"] for r in out_rows
        if r["original_reviewer_disposition"] == "Unresolved"
    )
    print("unresolved partition:", dict(unresolved_parts), sum(unresolved_parts.values()))
    acc = Counter(
        (r["item_kind"], r["ledger_partition"]) for r in out_rows
        if r["original_reviewer_disposition"] == "Accepted with limitations"
    )
    print("accepted:", dict(acc), sum(acc.values()))


if __name__ == "__main__":
    main()
