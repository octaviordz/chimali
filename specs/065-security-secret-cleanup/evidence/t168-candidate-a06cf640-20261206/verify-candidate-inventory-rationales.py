import csv
import json
import pathlib
import subprocess
import sys

PACKET = pathlib.Path(__file__).resolve().parent
ROOT = PACKET.parents[3]
BASE_COMMIT = "eb625a7bd3a3e16a32fc7d3d3b64d08b694daeb4"
REVIEW_FIELDS = {
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_disposition",
    "reviewer_rationale",
}

def read_csv(data: bytes) -> list[dict[str, str]]:
    import io
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig", errors="strict"))))

def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(ROOT), *args], stderr=subprocess.DEVNULL).decode().strip()

def main() -> None:
    inventory = json.loads((PACKET / "t168-candidate-source-inventory-a06cf640.json").read_text(encoding="utf-8"))
    csv_path = PACKET / "t168-independent-review-response-template.csv"
    rows = read_csv(csv_path.read_bytes())
    files = {item["path"]: item for item in inventory["files"]}
    usages = {item["usage_id"]: item for item in inventory["usages"]}
    if len(rows) != 348 or len({row["usage_id"] for row in rows}) != 348:
        raise ValueError("expected 348 unique reviewer rows")
    if any(row.get(field, "").strip() for row in rows for field in REVIEW_FIELDS):
        raise ValueError("reviewer-owned template fields must remain blank")
    for row in rows:
        usage = usages.get(row["usage_id"])
        if usage is None:
            if row["usage_id"] != "U-APP-DIAGNOSTIC-VAULT-R8-001":
                raise ValueError(f"unexpected candidate-only inventory usage: {row['usage_id']}")
            if row["canonical_inventory_source_set"] != "e3 candidate-only build-configuration extension":
                raise ValueError("candidate-only build configuration scope is inaccurate")
            continue
        file = files.get(usage["inventory_file"])
        if file is None:
            raise ValueError(f"inventory file missing: {row['usage_id']}")
        if row["canonical_inventory_file_rationale"] != file["rationale"]:
            raise ValueError(f"template rationale is stale for {row['usage_id']}")
    local = next(row for row in rows if row["usage_id"] == "U-FIDO-LOCAL-PROFILE-DB-TEST-001")
    if "API 29" not in local["canonical_usage_status"] or "API 35" not in local["canonical_usage_status"]:
        raise ValueError("LocalProfile status omits one of the supplemental device cohorts")
    if "local-profile-device-api29-api35-20261207" not in local["canonical_evidence_ids"]:
        raise ValueError("LocalProfile evidence does not link its exact-candidate supplement")
    base_template = subprocess.check_output([
        "git", "-C", str(ROOT), "show",
        f"{BASE_COMMIT}:specs/065-security-secret-cleanup/evidence/t168-candidate-a06cf640-20261206/t168-independent-review-response-template.csv",
    ])
    before = {row["usage_id"]: row for row in read_csv(base_template)}
    audit_path = PACKET / "inventory-rationale-corrections.csv"
    with audit_path.open(encoding="utf-8-sig", newline="") as stream:
        audit = list(csv.DictReader(stream))
    actual = {row["usage_id"]: row for row in rows}
    expected_changes = []
    for usage_id, row in actual.items():
        old = before[usage_id]
        changed = [field for field in ("canonical_inventory_file_rationale", "canonical_usage_status", "canonical_evidence_ids") if old.get(field, "") != row.get(field, "")]
        if changed:
            expected_changes.append((usage_id, ";".join(changed)))
    recorded = {(row["usage_id"], row["fields_changed"]) for row in audit}
    if set(expected_changes) != recorded or len(audit) != len(expected_changes):
        raise ValueError("inventory rationale correction audit does not match the refreshed template")
    if len(audit) != 25:
        raise ValueError(f"expected 25 candidate inventory rationale/status reconciliations; found {len(audit)}")
    if audit_path.stat().st_size == 0:
        raise ValueError("inventory correction audit is empty")
    print("PASS: 348 blank reviewer rows map to the candidate inventory; 25 stale rationales/status references reconciled and audited")

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError, csv.Error) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
