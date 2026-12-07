#!/usr/bin/env python3
"""Reconcile review-template rationales with the exact-candidate inventory snapshot."""
import csv
import json
import pathlib
import subprocess

PACKET = pathlib.Path(__file__).resolve().parent
ROOT = PACKET.parents[3]
COMMIT = "a06cf6400fae57c991cbf2a4be97ded66fce269f"
TREE = "aeed8e59a53375f9da513773564584bb4ac2cd26"
BASE_COMMIT = "eb625a7bd3a3e16a32fc7d3d3b64d08b694daeb4"
INVENTORY_PATH = PACKET / "t168-candidate-source-inventory-a06cf640.json"
CSV_PATH = PACKET / "t168-independent-review-response-template.csv"
AUDIT_PATH = PACKET / "inventory-rationale-corrections.csv"
SUPPLEMENT = "evidence/t168-candidate-a06cf640-20261206/local-profile-device-api29-api35-20261207"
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

def write_csv(path: pathlib.Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

if subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", f"{COMMIT}^{{tree}}"], text=True).strip() != TREE:
    raise SystemExit("candidate identity mismatch")

inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))
if (inventory.get("commit"), inventory.get("tree")) != (COMMIT, TREE):
    raise SystemExit("candidate inventory identity mismatch")
current_rows = read_csv(CSV_PATH.read_bytes())
base_bytes = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{BASE_COMMIT}:specs/065-security-secret-cleanup/evidence/t168-candidate-a06cf640-20261206/t168-independent-review-response-template.csv"])
base_rows = read_csv(base_bytes)
if len(current_rows) != 348 or len(base_rows) != 348:
    raise SystemExit("expected 348 current and baseline review rows")
if any(row.get(field, "").strip() for row in current_rows for field in REVIEW_FIELDS):
    raise SystemExit("refusing to change a template with reviewer-owned data")

files = {entry["path"]: entry for entry in inventory["files"]}
usages = {entry["usage_id"]: entry for entry in inventory["usages"]}
local_id = "U-FIDO-LOCAL-PROFILE-DB-TEST-001"
local_usage = usages[local_id]
old_local = {key: local_usage.get(key) for key in ("revision", "ownership_transfer", "acquisition_terminal_events", "evidence_ids", "status")}
local_evidence = [
    f"{SUPPLEMENT}/README.md",
    f"{SUPPLEMENT}/api29-local-profile-lifecycle.xml",
    f"{SUPPLEMENT}/api35-local-profile-lifecycle.xml",
    f"{SUPPLEMENT}/local-profile-evidence-manifest.json",
]
new_rationale = (
    "LocalProfileLifecycleTest uses isolated synthetic recovery/database files, Android Keystore-backed wrapping, "
    "and synthetic credential material. The a06 supplemental device reports pass seven cases on physical Mi A2/API 29 "
    "and API 35 ATD; see the exact-source evidence folder. This is Android device-test evidence, not production app "
    "R8/signing or proof of heap, native/provider, database page/WAL, or physical-media erasure."
)
files[local_usage["inventory_file"]]["rationale"] = new_rationale
local_usage["revision"] = f"Candidate {COMMIT} / tree {TREE}; supplemental connectedAndroidDeviceTest build {BASE_COMMIT}; reports on API 29 Mi A2 and API 35 ATD"
local_usage["ownership_transfer"] = (
    "The device test owns synthetic recovery/database files and provider sessions; Android Keystore and SQLite3MultipleCiphers "
    "own their respective key operations. The a06 supplement verifies seven test cases on each device; provider/native memory "
    "and persistent-storage erasure remain outside this evidence."
)
local_usage["acquisition_terminal_events"] = [
    "Test finally blocks clear provider sessions, close database drivers, and remove test-owned files and aliases; afterward the FIDO2 test packages were absent on both devices. Internal platform/provider copies are not observed."
]
local_usage["evidence_ids"] = local_evidence
local_usage["status"] = (
    "Exact-source supplemental reports pass 7/7 on physical API 29 and API 35 ATD for synthetic recovery/database and "
    "selected session/signing lifecycle behavior. Not production R8, app ceremony, heap/native/provider, database page/WAL, "
    "or physical-media erasure evidence."
)
local_usage["date"] = "2026-12-07"
history = local_usage.setdefault("revision_history", [])
if not any(item.get("preserved_on") == "a06 exact-source LocalProfile device follow-up" for item in history):
    history.append({
        "preserved_revision": "Candidate 2cf0a99fd0a6cd834fa78d54af3f46afd49a9fce / exact capture d7160b74-d02b-4149-8a40-a119394ddae7",
        "revision": f"Candidate {COMMIT} / supplemental device evidence",
        "status": "API 29 Mi A2 and API 35 ATD reports pass seven cases each; synthetic device-test scope only.",
        "evidence_ids": local_evidence,
        "preserved_on": "a06 exact-source LocalProfile device follow-up",
    })

baseline_by_id = {row["usage_id"]: row for row in base_rows}
audit_rows: list[dict[str, str]] = []
for row in current_rows:
    usage = usages.get(row["usage_id"])
    if usage:
        file = files.get(usage["inventory_file"])
        if not file:
            raise SystemExit(f"candidate inventory file missing for {row['usage_id']}")
        row["canonical_inventory_file_rationale"] = file["rationale"]
    if row["usage_id"] == local_id:
        row["canonical_usage_status"] = local_usage["status"]
        row["canonical_evidence_ids"] = "; ".join(local_evidence)
    before = baseline_by_id[row["usage_id"]]
    changed_fields = [
        field for field in ("canonical_inventory_file_rationale", "canonical_usage_status", "canonical_evidence_ids")
        if before.get(field, "") != row.get(field, "")
    ]
    if changed_fields:
        audit_rows.append({
            "usage_id": row["usage_id"],
            "candidate_source_path": row["candidate_source_path"],
            "canonical_inventory_file": usage["inventory_file"] if usage else "candidate-only build-configuration extension",
            "fields_changed": ";".join(changed_fields),
            "previous_file_rationale": before.get("canonical_inventory_file_rationale", ""),
            "updated_file_rationale": row.get("canonical_inventory_file_rationale", ""),
            "previous_usage_status": before.get("canonical_usage_status", ""),
            "updated_usage_status": row.get("canonical_usage_status", ""),
            "previous_evidence_ids": before.get("canonical_evidence_ids", ""),
            "updated_evidence_ids": row.get("canonical_evidence_ids", ""),
        })

if any(row.get(field, "").strip() for row in current_rows for field in REVIEW_FIELDS):
    raise SystemExit("reviewer-owned cells changed unexpectedly")
INVENTORY_PATH.write_text(json.dumps(inventory, indent=2) + "\n", encoding="utf-8")
write_csv(CSV_PATH, current_rows, list(current_rows[0]))
write_csv(AUDIT_PATH, audit_rows, list(audit_rows[0]))
print(f"rationale/status corrections={len(audit_rows)} template rows={len(current_rows)} reviewer fields remain blank")
