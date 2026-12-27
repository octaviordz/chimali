#!/usr/bin/env python3
"""Verify Speckit task checkboxes against exact candidate-bound review rows."""
from __future__ import annotations

import csv
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPEC = ROOT.parents[1]
EVIDENCE = SPEC / "evidence"
REPOSITORY = ROOT.parents[3]
TASK_IDS = {
    238: ("USAGE-U-FIDO-LEGACY-SERVICE-API-OWNER-001", "A3", "440009e7017e68c83875e20f07355ad34b4d4b1b", "a24825adf4232d35f269575484993177be9f0d91"),
    239: ("USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001", "A1", "f3a3bb755edee07b7675a44e4735eb190dfafdfb", "157ddd39b6891833ba067f95c60fe1051439de71"),
    240: ("USAGE-U-FIDO-MNEMONIC-IME-POLICY-001", "A4", "25268e5c01e96e911c8a8af69d33c8494bf1405a", "b965f7aaab3d59d7e3832423a38a7ece674b0ce9"),
    243: ("USAGE-U-FIDO-LEGACY-REPOSITORY-API-OWNER-001", "A2", "c3116e95f388b7ce0d68b2e5bf601cec8b851841", "9b1c1572dc87918a393752a127b42145f4f147df"),
    244: ("USAGE-U-VAULT-LABEL-UI-MODEL-001", "C0", "f26bd683b16013a0422ab7e5f3fa9a56b03ce267", "b0d5e09cf743e6ded3e528678730ae52a6cc0744"),
    245: ("USAGE-U-VAULT-LIST-RENDERING-001", "C1", "385496a36164a3ff3090717c0052fe4b2bb017ac", "60aad80ad6ed7a84b7abf782e04749ea19b987d0"),
    246: ("USAGE-U-FIDO-CONNECTED-HOST-SCREEN-001", "C2", "5e1a51dcc3f596cfb893f6177d5b914079ed129f", "74bd66f8195204095968b0484127be29b6643e24"),
}


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def main() -> None:
    eligibility = rows(ROOT / "eligibility.csv")
    tasks_text = (SPEC / "tasks.md").read_text(encoding="utf-8")
    records: list[dict[str, str]] = []
    for task, (item_id, packet, commit, tree) in TASK_IDS.items():
        found = [row for row in eligibility if row["packet"] == packet and row["review_item_id"] == item_id]
        if len(found) != 1:
            raise SystemExit(f"FAIL: T{task} expected one matching eligibility row")
        row = found[0]
        if row["candidate_commit"] != commit or row["candidate_tree"] != tree:
            raise SystemExit(f"FAIL: T{task} candidate binding mismatch")
        if row["eligibility"] != "Eligible subject to intake verification" or row["disposition"] != "Accepted with limitations":
            raise SystemExit(f"FAIL: T{task} disposition/eligibility mismatch")
        actual_tree = subprocess.check_output(["git", "-C", str(REPOSITORY), "rev-parse", f"{commit}^{{tree}}"], text=True).strip()
        if actual_tree != tree:
            raise SystemExit(f"FAIL: T{task} Git tree mismatch")
        match = re.search(rf"^- \[([ Xx])\] T{task}\b[^\n]*$", tasks_text, flags=re.MULTILINE)
        if not match or match.group(1).upper() != "X":
            raise SystemExit(f"FAIL: T{task} task checkbox is not complete")
        records.append({"task": f"T{task}", "packet": packet, "review_item_id": item_id, "candidate_commit": commit, "candidate_tree": tree, "reviewer_disposition": row["disposition"], "formal_eligibility": "Verified"})

    # T247 is six separate removal decisions in the sealed crosswalk.
    removal = rows(EVIDENCE / "t188-passkey-removal-successor-crosswalk-5e1a51d-20261217" / "successor-crosswalk.csv")
    expected_ids = {r["review_item_id"] for r in removal}
    d_rows = [r for r in eligibility if r["packet"] == "D" and r["task"] == "T188"]
    if len(removal) != 6 or len(d_rows) != 6 or {r["review_item_id"] for r in d_rows} != expected_ids:
        raise SystemExit("FAIL: T247 six removal IDs do not match eligibility overlay")
    if any(r["eligibility"] != "Eligible subject to intake verification" or r["disposition"] != "Accepted with limitations" for r in d_rows):
        raise SystemExit("FAIL: one or more T247 removal dispositions are not formally eligible")
    t247_line = re.search(r"^- \[([ Xx])\] T247\b[^\n]*$", tasks_text, flags=re.MULTILINE)
    if not t247_line or t247_line.group(1).upper() != "X":
        raise SystemExit("FAIL: T247 task checkbox is not complete")
    for row in d_rows:
        records.append({"task": "T247", "packet": "D", "review_item_id": row["review_item_id"], "candidate_commit": row["candidate_commit"], "candidate_tree": row["candidate_tree"], "reviewer_disposition": row["disposition"], "formal_eligibility": "Verified"})

    t242_line = re.search(r"^- \[([ Xx])\] T242\b[^\n]*$", tasks_text, flags=re.MULTILINE)
    if not t242_line or t242_line.group(1).upper() != "X":
        raise SystemExit("FAIL: T242 task checkbox is not complete")
    rb_response = rows(EVIDENCE / "t242-independent-review-response-rb-20261217" / "t242-candidate-specific-overlay.csv")
    if len(rb_response) != 1 or rb_response[0]["task"] != "T242" or rb_response[0]["disposition"] != "Accepted with limitations":
        raise SystemExit("FAIL: R.B. T242 response is not reconciled")
    records.append({"task": "T242", "packet": "R.B.", "review_item_id": rb_response[0]["review_item_id"], "candidate_commit": rb_response[0]["candidate_commit"], "candidate_tree": rb_response[0]["candidate_tree"], "reviewer_disposition": rb_response[0]["disposition"], "formal_eligibility": "Verified"})

    t241_line = re.search(r"^- \[([ Xx])\] T241\b[^\n]*$", tasks_text, flags=re.MULTILINE)
    if not t241_line or t241_line.group(1).upper() != " ":
        raise SystemExit("FAIL: T241 should remain open pending its distinct task review")
    out = ROOT / "task-review-reconciliation.csv"
    with out.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    (ROOT / "TASK-REVIEW-RECONCILIATION.md").write_text(
        "# T181/T188 task review reconciliation\n\n"
        "Verified against the T206 eligibility overlay, the current task checkboxes, exact candidate Git trees, the T247 successor crosswalk and R.B.'s T242 response.\n\n"
        "- Completed by exact T.A. decisions: T238, T239, T240, T243, T244, T245, T246 and T247 (six distinct removal rows).\n"
        "- Completed separately by R.B.: T242 at `a1e48ff3` / `c6960725`.\n"
        "- T241 remains open: it is a different task-level callback lifecycle review and is not included among the T.A. eligible T188 row decisions.\n"
        "- All dispositions are Accepted with limitations at their listed candidates. No result carries across candidate or register boundaries.\n"
        "- The T247 six IDs exactly match the sealed `successor-crosswalk.csv`.\n",
        encoding="utf-8")
    print(f"PASS: reconciled {len(records)} review rows across T238-240, T242-247; T241 correctly remains open")


if __name__ == "__main__":
    main()
