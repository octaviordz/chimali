#!/usr/bin/env python3
"""Fail-closed integrity check for the T168 e3ea020 reviewer packet."""

from __future__ import annotations

import csv
import hashlib
import json
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET


PACKET = pathlib.Path(__file__).resolve().parent
ROOT = PACKET.parents[3]
CANDIDATE = "e3ea020ad9e2610af0a0d21e9754615f0ec18751"
TREE = "53b4aa7e157181780fe75cd285e9dd16c8838448"
EXPECTED_REMOVED = {
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessor.kt",
    "feature/fido2/src/macrobenchmark/kotlin/com/chimali/fido2/performance/CredentialListScrollBenchmark.kt",
}
REVIEW_FIELDS = (
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_disposition",
    "reviewer_rationale",
)
NEW_USAGE = "U-APP-DIAGNOSTIC-VAULT-R8-001"
NEW_PATH = "app/proguard-rules-diagnostic-vault.pro"


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(ROOT), *args], stderr=subprocess.DEVNULL)


def fail(message: str) -> None:
    raise ValueError(message)


def main() -> int:
    errors: list[str] = []
    resolved = git("rev-parse", CANDIDATE).decode().strip()
    tree = git("rev-parse", f"{CANDIDATE}^{{tree}}").decode().strip()
    if resolved != CANDIDATE or tree != TREE:
        errors.append(f"candidate identity mismatch: {resolved}/{tree}")

    inventory_path = PACKET / "t168-candidate-source-inventory-e3ea020.json"
    inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
    if inventory.get("commit") != CANDIDATE or inventory.get("tree") != TREE:
        errors.append("source inventory candidate identity mismatch")
    if len(inventory.get("files", [])) != 732 or len(inventory.get("usages", [])) != 638:
        errors.append("source inventory count mismatch")

    blob_cache: dict[str, bytes | None] = {}

    def candidate_blob(path: str) -> bytes | None:
        if path not in blob_cache:
            try:
                blob_cache[path] = git("show", f"{CANDIDATE}:{path}")
            except subprocess.CalledProcessError:
                blob_cache[path] = None
        return blob_cache[path]

    for item in inventory.get("files", []):
        data = candidate_blob(item["path"])
        if data is None or hashlib.sha256(data).hexdigest() != item.get("sha256"):
            errors.append(f"inventory source hash mismatch: {item['path']}")

    csv_path = PACKET / "t168-independent-review-response-template.csv"
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 348 or len({row["usage_id"] for row in rows}) != 348:
        errors.append("review template count or usage IDs are invalid")
    removed: set[str] = set()
    for row in rows:
        data = candidate_blob(row["candidate_source_path"])
        if data is None:
            removed.add(row["candidate_source_path"])
            if row["candidate_source_sha256"]:
                errors.append(f"removed source has a nonblank candidate hash: {row['usage_id']}")
        elif hashlib.sha256(data).hexdigest() != row["candidate_source_sha256"]:
            errors.append(f"review source hash mismatch: {row['usage_id']}")
        if any(row.get(field, "").strip() for field in REVIEW_FIELDS):
            errors.append(f"reviewer field unexpectedly populated: {row['usage_id']}")
    if removed != EXPECTED_REMOVED:
        errors.append(f"unexpected removed-source set: {sorted(removed)}")

    new_row = next((row for row in rows if row["usage_id"] == NEW_USAGE), None)
    if new_row is None or new_row["candidate_source_path"] != NEW_PATH:
        errors.append("candidate-only diagnostic R8 row is missing")
    elif new_row["candidate_source_sha256"] != hashlib.sha256(candidate_blob(NEW_PATH) or b"").hexdigest():
        errors.append("candidate-only diagnostic R8 source hash mismatch")

    summary = json.loads((PACKET / "crosswalk-summary.json").read_text(encoding="utf-8"))
    if summary.get("candidate_commit") != CANDIDATE or summary.get("candidate_tree") != TREE:
        errors.append("crosswalk summary identity mismatch")
    if summary.get("rows") != 348 or summary.get("source_removed") != 2 or summary.get("source_added") != 1:
        errors.append("crosswalk summary counts mismatch")

    expected_reports = {
        "diagnosticrelease-vault-wiring-20261203/mi-a2-api29-results.xml",
        "diagnosticrelease-vault-wiring-20261203/api35-atd-results.xml",
    }
    for relative in expected_reports:
        xml_path = PACKET / relative
        try:
            root = ET.parse(xml_path).getroot()
            if (root.attrib.get("tests"), root.attrib.get("failures"), root.attrib.get("errors"), root.attrib.get("skipped")) != (
                "5",
                "0",
                "0",
                "0",
            ):
                errors.append(f"test result counts mismatch: {relative}")
        except (OSError, ET.ParseError) as exc:
            errors.append(f"test report unreadable: {relative}: {exc}")

    manifest = PACKET / "SHA256SUMS.txt"
    listed: set[str] = set()
    for line in manifest.read_text(encoding="ascii").splitlines():
        digest, relative = line.split("  ", 1)
        listed.add(relative)
        path = PACKET / pathlib.PurePosixPath(relative)
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            errors.append(f"packet manifest mismatch: {relative}")
    actual = {
        path.relative_to(PACKET).as_posix()
        for path in PACKET.rglob("*")
        if path.is_file() and path != manifest
    }
    if actual != listed:
        errors.append(f"packet manifest file set mismatch: missing={sorted(actual-listed)} extra={sorted(listed-actual)}")

    if errors:
        print("ERRORS:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(
        f"candidate={CANDIDATE} tree={TREE} inventory=732 files/638 usages "
        f"review_rows=348 removed_paths=2 reviewer_fields=blank diagnostic_reports=2 manifest_entries={len(listed)} errors=0"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, KeyError, json.JSONDecodeError, subprocess.CalledProcessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)

