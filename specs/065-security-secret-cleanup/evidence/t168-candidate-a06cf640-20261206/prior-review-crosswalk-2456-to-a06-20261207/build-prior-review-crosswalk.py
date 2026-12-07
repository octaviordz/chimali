import csv
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[4]
EVIDENCE = ROOT / "specs/065-security-secret-cleanup/evidence"
OLD = EVIDENCE / "t168-independent-review-response-2456a225-20261206/t168-independent-review-response-completed.csv"
CURRENT = EVIDENCE / "t168-candidate-a06cf640-20261206/t168-independent-review-response-template.csv"
OUTPUT = HERE / "prior-review-crosswalk.csv"
REVIEW_FIELDS = {
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_disposition",
    "reviewer_rationale",
}
FIELDS = [
    "usage_id",
    "prior_disposition_context_only",
    "prior_candidate_source_path",
    "current_candidate_source_path",
    "prior_candidate_source_sha256",
    "current_candidate_source_sha256",
    "candidate_source_hash_changed",
    "other_packet_owned_field_differences",
    "current_candidate_review_required",
    "transfer_status",
]

with OLD.open(encoding="utf-8-sig", newline="") as stream:
    previous = {row["usage_id"]: row for row in csv.DictReader(stream)}
with CURRENT.open(encoding="utf-8-sig", newline="") as stream:
    current_rows = list(csv.DictReader(stream))

with OUTPUT.open("w", encoding="utf-8", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    for current in current_rows:
        usage_id = current["usage_id"]
        old = previous[usage_id]
        packet_fields = [field for field in current if field not in REVIEW_FIELDS]
        changed = [field for field in packet_fields if old.get(field, "") != current.get(field, "")]
        source_changed = old["candidate_source_sha256"] != current["candidate_source_sha256"]
        writer.writerow({
            "usage_id": usage_id,
            "prior_disposition_context_only": old["reviewer_disposition"],
            "prior_candidate_source_path": old["candidate_source_path"],
            "current_candidate_source_path": current["candidate_source_path"],
            "prior_candidate_source_sha256": old["candidate_source_sha256"],
            "current_candidate_source_sha256": current["candidate_source_sha256"],
            "candidate_source_hash_changed": str(source_changed).lower(),
            "other_packet_owned_field_differences": ";".join(field for field in changed if field != "candidate_source_sha256"),
            "current_candidate_review_required": "true",
            "transfer_status": "No transfer; reassess exact a06 candidate",
        })
