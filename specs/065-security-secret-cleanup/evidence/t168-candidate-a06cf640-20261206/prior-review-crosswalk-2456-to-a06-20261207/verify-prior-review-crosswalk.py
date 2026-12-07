import csv
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[4]
EVIDENCE = ROOT / "specs/065-security-secret-cleanup/evidence"
OLD = EVIDENCE / "t168-independent-review-response-2456a225-20261206/t168-independent-review-response-completed.csv"
CURRENT = EVIDENCE / "t168-candidate-a06cf640-20261206/t168-independent-review-response-template.csv"
OUTPUT = HERE / "prior-review-crosswalk.csv"
SUMS = HERE / "SHA256SUMS.txt"
REVIEW_FIELDS = {
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_disposition",
    "reviewer_rationale",
}

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(ROOT), *args], stderr=subprocess.DEVNULL).decode().strip()

def rows(path: pathlib.Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def main() -> None:
    old_digest = "ab9933f27e92e23947b3cf7e4af2cb1545dae43a5ea7b07fd6a2893f0d1ff224"
    if sha(OLD.read_bytes()) != old_digest:
        raise ValueError("historical reviewer response digest changed")
    if git("rev-parse", "2456a2254ef597ccd63e5e34af9626a04c869720^{tree}") != "a546944d4dbb5a92c428271ab05e4ab98bbc108f":
        raise ValueError("historical candidate identity mismatch")
    if git("rev-parse", "a06cf6400fae57c991cbf2a4be97ded66fce269f^{tree}") != "aeed8e59a53375f9da513773564584bb4ac2cd26":
        raise ValueError("current candidate identity mismatch")
    old = {row["usage_id"]: row for row in rows(OLD)}
    current_rows = rows(CURRENT)
    if len(old) != 348 or len(current_rows) != 348:
        raise ValueError("expected 348 rows per candidate")
    if len({row["usage_id"] for row in current_rows}) != 348 or set(old) != {row["usage_id"] for row in current_rows}:
        raise ValueError("usage ID sets differ or are not unique")
    crosswalk = rows(OUTPUT)
    if len(crosswalk) != 348:
        raise ValueError("crosswalk row count mismatch")
    source_changed = []
    packet_owned_diff_rows = []
    current_by_id = {row["usage_id"]: row for row in current_rows}
    crosswalk_by_id = {row["usage_id"]: row for row in crosswalk}
    for usage_id, now in current_by_id.items():
        before = old[usage_id]
        mapped = crosswalk_by_id[usage_id]
        if any(now.get(field, "").strip() for field in REVIEW_FIELDS):
            raise ValueError(f"current candidate reviewer field unexpectedly populated: {usage_id}")
        packet_fields = [field for field in now if field not in REVIEW_FIELDS]
        diffs = [field for field in packet_fields if before.get(field, "") != now.get(field, "")]
        if mapped["prior_disposition_context_only"] != before["reviewer_disposition"]:
            raise ValueError(f"prior disposition mapping mismatch: {usage_id}")
        if mapped["current_candidate_review_required"] != "true" or mapped["transfer_status"] != "No transfer; reassess exact a06 candidate":
            raise ValueError(f"crosswalk implies disposition transfer: {usage_id}")
        if mapped["candidate_source_hash_changed"] != str(before["candidate_source_sha256"] != now["candidate_source_sha256"]).lower():
            raise ValueError(f"source-change indicator mismatch: {usage_id}")
        if mapped["other_packet_owned_field_differences"] != ";".join(field for field in diffs if field != "candidate_source_sha256"):
            raise ValueError(f"packet-field difference mapping mismatch: {usage_id}")
        if before["candidate_source_sha256"] != now["candidate_source_sha256"]:
            source_changed.append(usage_id)
        if diffs:
            packet_owned_diff_rows.append(usage_id)
    if source_changed != ["U-APP-MNEMONIC-LEAK-TEST-001"]:
        raise ValueError("unexpected source-hash delta between candidates")
    with (EVIDENCE / "t168-candidate-a06cf640-20261206" / "inventory-rationale-corrections.csv").open(encoding="utf-8-sig", newline="") as stream:
        rationale_corrections = list(csv.DictReader(stream))
    rationale_ids = {row["usage_id"] for row in rationale_corrections}
    report_mapping_audit = json.loads((EVIDENCE / "t168-candidate-a06cf640-20261206" / "candidate-review-report-mapping-refresh.json").read_text(encoding="utf-8"))
    report_mapping_ids = set(report_mapping_audit.get("current_mappings", {}))
    if report_mapping_audit.get("candidate_commit") != "a06cf6400fae57c991cbf2a4be97ded66fce269f" or report_mapping_audit.get("reviewer_fields_changed") != 0:
        raise ValueError("candidate report-mapping refresh identity or reviewer-field guarantee mismatch")
    if set(packet_owned_diff_rows) != rationale_ids | set(source_changed) | report_mapping_ids:
        raise ValueError("crosswalk does not match the audited inventory corrections, source delta, and report-mapping refresh")
    entries = {}
    for line in SUMS.read_text(encoding="ascii").splitlines():
        digest, name = line.split("  ", 1)
        entries[name] = digest
    expected = {path.name for path in HERE.iterdir() if path.is_file() and path.name != SUMS.name}
    if set(entries) != expected:
        raise ValueError("crosswalk checksum file set mismatch")
    for name, digest in entries.items():
        if sha((HERE / name).read_bytes()) != digest:
            raise ValueError(f"crosswalk checksum mismatch: {name}")
    print(f"PASS: historical response hash, both candidate identities, all 348 rows, {len(packet_owned_diff_rows)} changed packet rows, 25 inventory corrections, {len(report_mapping_ids)} current report mappings, current blank reviewer cells, no-transfer requirement, and crosswalk checksums")

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError, csv.Error) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
