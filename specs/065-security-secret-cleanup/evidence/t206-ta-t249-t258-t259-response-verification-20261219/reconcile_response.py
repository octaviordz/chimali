#!/usr/bin/env python3
"""Create additive candidate-scoped T181/T207 R12 review overlays."""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
RESP = HERE / "reviewer-response"
EV = REPO / "specs/065-security-secret-cleanup/evidence"


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return reader.fieldnames or [], list(reader)


def write_csv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(REPO), *args], text=True).strip()


def main() -> None:
    # Re-run the immutable input checks immediately before producing overlays.
    subprocess.check_call(["python", str(HERE / "verify_response.py")])
    archive = HERE / "TA-review-response.zip"
    assert sha(archive) == "f4563b0fcd810c65e180c6481c503cfa167b532e559e0d32ff8dcee3268467d5"
    with zipfile.ZipFile(archive) as zf:
        assert zf.testzip() is None

    decisions: list[dict[str, str]] = []
    for fname, reg, idcol in (
        ("T249-T181.csv", "T181", "review_item_id"),
        ("T258-T181-T207.csv", "", "row_id"),
        ("T259-T181.csv", "T181", "review_item_id"),
        ("T259-T207.csv", "T207", "review_item_id"),
    ):
        _, rows = read_csv(RESP / fname)
        for source in rows:
            row = dict(source)
            register = row.get("register", reg) or reg
            row_id = row[idcol]
            decisions.append({
                "register": register,
                "row_id": row_id,
                "review_packet": fname,
                "candidate_commit": row["candidate_commit"],
                "candidate_tree": row["candidate_tree"],
                "reviewer": row.get("reviewer", ""),
                "reviewer_role": row.get("reviewer_role", ""),
                "review_date": row.get("review_date", ""),
                "eligibility_statement": row.get("independence_statement", ""),
                "candidate_disposition": row.get("disposition", ""),
                "rationale": row.get("rationale", row.get("assertion_adequacy", "")),
                "evidence": row.get("evidence_references", row.get("runtime_applicability_and_evidence", row.get("scope_and_provenance_assessment", ""))),
                "limitations": row.get("limitations", row.get("rationale_and_limitations", row.get("heap_applicability_and_evidence", ""))),
                "response_file_sha256": sha(RESP / fname),
                "response_archive_sha256": sha(archive),
                "scope_note": "Exact candidate decision only; no transfer to another candidate or register.",
            })

    assert len(decisions) == 9
    assert len({(d["register"], d["row_id"], d["candidate_commit"]) for d in decisions}) == 9
    outcsv = HERE / "r12-candidate-review-decisions.csv"
    fields = list(decisions[0])
    write_csv(outcsv, fields, decisions)

    expected_counts = {"T181": 5, "T207": 4}
    for reg, count in expected_counts.items():
        assert sum(d["register"] == reg for d in decisions) == count

    for reg, source_name in (("T181", "t181-candidate-review-ledger-r11.csv"), ("T207", "t207-candidate-review-ledger-r11.csv")):
        source = HERE / "source" / source_name
        headers, rows = read_csv(source)
        id_candidates = ("review_item_id", "usage_id")
        idcol = next(c for c in id_candidates if c in headers)
        by_id = {d["row_id"]: d for d in decisions if d["register"] == reg}
        ledger_ids = {row[idcol] for row in rows}
        assert set(by_id) <= ledger_ids, f"{reg} response contains IDs absent from R11 ledger"
        extra = [
            "r12_candidate_disposition", "r12_candidate_commit", "r12_candidate_tree",
            "r12_reviewer", "r12_review_date", "r12_response_sha256",
            "r12_rationale", "r12_evidence_and_limits", "r12_scope_note",
        ]
        out_headers = headers + [c for c in extra if c not in headers]
        out_rows: list[dict[str, str]] = []
        for row in rows:
            row = dict(row)
            row_id = row[idcol]
            d = by_id.get(row_id)
            if d:
                row.update({
                    "r12_candidate_disposition": d["candidate_disposition"],
                    "r12_candidate_commit": d["candidate_commit"],
                    "r12_candidate_tree": d["candidate_tree"],
                    "r12_reviewer": f"{d['reviewer']} — {d['reviewer_role']}",
                    "r12_review_date": d["review_date"],
                    "r12_response_sha256": d["response_file_sha256"],
                    "r12_rationale": d["rationale"],
                    "r12_evidence_and_limits": d["evidence"] + " | " + d["limitations"],
                    "r12_scope_note": d["scope_note"],
                })
            else:
                row.update({c: "" for c in extra})
            out_rows.append(row)
        outfile = HERE / f"{reg.lower()}-candidate-review-ledger-r12.csv"
        write_csv(outfile, out_headers, out_rows)
        assert len(out_rows) == len(rows)
        output_headers, output_rows = read_csv(outfile)
        assert output_headers == out_headers and len(output_rows) == len(rows)
        assert sum(bool(row.get("r12_candidate_disposition")) for row in output_rows) == len(by_id)

    report = f"""# T206 response verification and R12 reconciliation

Date: 2026-12-19

## Integrity and response validation

- Reviewer archive SHA-256: `{sha(archive)}` (expected digest matched); ZIP CRC check passed.
- Embedded `SHA256SUMS.txt` SHA-256: `112f62117a36f5627fb208b7d1dcb680253212848dc53c0635f9b2d6be15c57e` (expected digest matched); all five payload entries verified.
- `verify_response.py` passed: response headers/order, packet-owned fields, exact row IDs, all reviewer fields populated, reviewer independence statement present, accepted-with-limitations dispositions, Git commit/tree pairs, and T259 source blob bindings.
- Reviewer: T. A., AI security reviewer. Their response states no authorship of the relevant implementations/tests, discloses related prior review participation, reports owner confirmation of cross-session independence and no known actual conflict. Under the owner’s revised eligibility rule, prior assessment participation alone is not disqualifying. This is recorded as an eligibility attestation, not proof beyond the stated project records.

## Candidate-specific dispositions

| Register | Row | Candidate | Disposition | Notes |
|---|---|---|---|---|
""" + "".join(
        f"| {d['register']} | `{d['row_id']}` | `{d['candidate_commit'][:8]}` | {d['candidate_disposition']} | {d['review_packet']} |\n"
        for d in decisions
    ) + """
## Register reconciliation

Created additive R12 ledgers from the preserved R11 source copies. R11 inputs and historical counts remain unchanged. The R12 overlay records five T181 candidate decisions and four T207 candidate decisions, all Accepted with limitations. It does not replace the base R11 current disposition or transfer a decision across candidates/registers. T249 is bound to `e3fd48b`; T258 is bound to `6bc58586`; T259 is bound to `5e1a51`. In particular, the T259 decisions and prior-execution source-equivalence evidence are not promoted to the active `6bc58586` checkout.

**T181 R12 batch:** 5 accepted with limitations, 0 unresolved, 0 rejected.
**T207 R12 batch:** 4 accepted with limitations, 0 unresolved, 0 rejected.
**Combined batch:** 9 accepted with limitations, 0 unresolved, 0 rejected.

These are R12 response-batch counts, not the total T181/T207 register counts. T181 and T207 remain open under their broader criteria and external gates. T188, T189, T168, publication, release, production signing/R8, and hosted integration are not changed by this reconciliation.

## Provenance and limits retained

- T249’s two Compose cases passed on ASUS/API 35; Nokia/API 31 is supplemental. Synthetic requests/mocks, lifecycle coalescing/concurrency, real ceremony and heap/native/OS copies remain out of scope.
- T258’s host helper tests were 2/2 and class-filtered API 35 instrumentation was 1/1. The Gradle connected-device task failed before test execution; no third-party IME/autofill compliance is established.
- T259’s service/repository host reports are historical runs at `440009e7` and `c3116e95`; source equivalence is bound by Git blobs and tracked build configuration, not a fresh run at `5e1a51`. The connected-host screen test passed 1/1 on API 35 with synthetic state, not a physical Bluetooth disconnect or full navigation graph.

## Task status

The narrow evidence/review acquisition criteria for T249, T258 and T259 are met. Their checkboxes are updated in `tasks.md`; this does not close T181/T207 overall. Remaining independent review and environmental/release gates stay tracked separately.
"""
    (HERE / "verification-and-reconciliation.md").write_text(report, encoding="utf-8", newline="\n")

    # The manifest is generated last and covers every preserved input and output except itself.
    manifest = HERE / "SHA256SUMS.txt"
    entries = []
    for path in sorted(HERE.rglob("*")):
        if path.is_file() and path != manifest and "__pycache__" not in path.parts:
            entries.append(f"{sha(path)}  {path.relative_to(HERE).as_posix()}")
    manifest.write_text("\n".join(entries) + "\n", encoding="utf-8", newline="\n")
    print(f"Wrote 9-decision candidate-specific overlay; T181={expected_counts['T181']}, T207={expected_counts['T207']}; {len(entries)} files hashed.")


if __name__ == "__main__":
    main()
