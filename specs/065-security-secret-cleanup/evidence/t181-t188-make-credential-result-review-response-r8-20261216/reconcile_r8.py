#!/usr/bin/env python3
"""Create additive R8 current views without changing sealed R7 ledgers."""
from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
R7 = ROOT / "specs/065-security-secret-cleanup/evidence/t181-t188-followup-a39d8801-f73e09f6-20261216"
ROW = "USAGE-U-FIDO-MAKE-CREDENTIAL-RESULT-OWNER-001"
COMMIT = "266def6be7a1f282a2e6343c93b9c1fbfc8b1982"
TREE = "a2369b7443c6e3cc43c2e6e26d56372637eec62b"
RESPONSE_SHA = "81eeef78a5a7e2acdefe3cbcb11bdaa03486dcf1841126988448b165597f6a33"

INPUTS = {
    "T181": ("t181-83-row-current-view-r7.csv", "t181-83-row-current-view-r8.csv"),
    "T188": ("t188-96-row-current-view-r7.csv", "t188-96-row-current-view-r8.csv"),
    "T207": ("t207-136id-ledger-r7.csv", "t207-136id-ledger-r8.csv"),
}


def main() -> None:
    for register, (source_name, output_name) in INPUTS.items():
        source = R7 / source_name
        with source.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            fields = list(reader.fieldnames or [])
            rows = list(reader)
        assert fields and rows, f"{register}: missing source ledger"
        prior_field = "effective_disposition_after_r7"
        assert prior_field in fields, f"{register}: missing R7 disposition"
        matches = [r for r in rows if r.get("review_item_id") == ROW]
        assert len(matches) == 1, f"{register}: expected one exact row, found {len(matches)}"
        added_fields = [
            "r8_followup_disposition",
            "r8_candidate_commit",
            "r8_candidate_tree",
            "r8_reviewer",
            "r8_review_date",
            "r8_response_file",
            "r8_response_sha256",
            "r8_rationale_limitations",
            "effective_disposition_after_r8",
        ]
        for field in added_fields:
            if field not in fields:
                fields.append(field)
        for row in rows:
            prior = row[prior_field]
            row["r8_followup_disposition"] = ""
            row["r8_candidate_commit"] = ""
            row["r8_candidate_tree"] = ""
            row["r8_reviewer"] = ""
            row["r8_review_date"] = ""
            row["r8_response_file"] = ""
            row["r8_response_sha256"] = ""
            row["r8_rationale_limitations"] = ""
            row["effective_disposition_after_r8"] = prior
            if row.get("review_item_id") == ROW:
                assert prior == "Unresolved", f"{register}: unexpected R7 prior disposition {prior}"
                row["r8_followup_disposition"] = "Accepted with limitations"
                row["r8_candidate_commit"] = COMMIT
                row["r8_candidate_tree"] = TREE
                row["r8_reviewer"] = "T. A. | Independent security reviewer"
                row["r8_review_date"] = "2026-12-16"
                row["r8_response_file"] = "T236-TA.txt"
                row["r8_response_sha256"] = RESPONSE_SHA
                row["r8_rationale_limitations"] = (
                    "Guarded copy failure erases original credential/client/attestation owners before handoff; "
                    "retained host/JVM synthetic failure report 2/2. Partial-copy composition, populated optional "
                    "attestation buffers, transport lifecycle, device, heap/native/provider/OS and production remain limited."
                )
                row["effective_disposition_after_r8"] = "Accepted with limitations"
        output = HERE / output_name
        with output.open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        print(f"WROTE {register}: {output_name} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
