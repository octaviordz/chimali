#!/usr/bin/env python3
"""Verify T.A.'s preserved R5 supplemental response without granting formal credit."""
from __future__ import annotations

import csv
import hashlib
import io
import zipfile
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[3]
OUTER = ROOT / "TA-dispatch-R5-20261217.zip"
EXPECTED_OUTER = "dc9c15209544327d5871ee458cc38a89e635347eeeedcd8db5516de7a43fc30a"
EXPECTED_CANDIDATE = "5e1a51dcc3f596cfb893f6177d5b914079ed129f"
EXPECTED_TREE = "74bd66f8195204095968b0484127be29b6643e24"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def parse_manifest(data: bytes) -> dict[str, str]:
    result: dict[str, str] = {}
    for line in data.decode("utf-8-sig").splitlines():
        if not line.strip():
            continue
        digest, name = line.split(None, 1)
        name = name.lstrip("* ")
        if name in result:
            raise SystemExit(f"FAIL: duplicate manifest path {name}")
        result[name] = digest
    return result


def csv_rows(data: bytes) -> tuple[list[str], list[dict[str, str]]]:
    reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""))
    return list(reader.fieldnames or []), list(reader)


if sha(OUTER.read_bytes()) != EXPECTED_OUTER:
    raise SystemExit("FAIL: outer response ZIP SHA-256")

outer_names = {
    "index.csv",
    "README.md",
    "SHA256SUMS.txt",
    "T181-current3.zip",
    "T181-fixture.zip",
    "T181-host4.zip",
    "T181-host8.zip",
    "T188-delta18.zip",
}
with zipfile.ZipFile(OUTER) as outer:
    if outer.testzip():
        raise SystemExit("FAIL: outer response ZIP CRC")
    if set(outer.namelist()) != outer_names:
        raise SystemExit("FAIL: outer response ZIP membership")
    outer_data = {name: outer.read(name) for name in outer_names}

manifest_data = (ROOT / "SHA256SUMS.txt").read_bytes()
if manifest_data != outer_data["SHA256SUMS.txt"]:
    raise SystemExit("FAIL: preserved outer manifest differs from ZIP member")
manifest = parse_manifest(manifest_data)
if set(manifest) != outer_names - {"SHA256SUMS.txt"}:
    raise SystemExit("FAIL: outer manifest member set")
for name, expected in manifest.items():
    if sha(outer_data[name]) != expected:
        raise SystemExit(f"FAIL: outer manifest digest for {name}")
    local = ROOT / name
    if local.read_bytes() != outer_data[name]:
        raise SystemExit(f"FAIL: preserved nested archive differs from outer ZIP: {name}")

packet_templates = {
    "T181-host8.zip": (REPO / "specs/065-security-secret-cleanup/evidence/t181-host-row-evidence-5e1a51-20261217/t181-current-row-context-r4.csv", None),
    "T181-host4.zip": (REPO / "specs/065-security-secret-cleanup/evidence/t181-host-evidence-supplement-5e1a51-20261217/t181-row-context-r4.csv", None),
    "T181-fixture.zip": (REPO / "specs/065-security-secret-cleanup/evidence/t181-simulated-assessment-current-source-review-5e1a51-20261217/current-t181-row-r4.csv", None),
    "T181-current3.zip": (REPO / "specs/065-security-secret-cleanup/evidence/t181-host-source-equivalence-current-run-5e1a51-20261217/review-response-template.csv", 4),
    "T188-delta18.zip": (REPO / "specs/065-security-secret-cleanup/evidence/t188-unresolved-rows-review-5e1a51-20261217/review-response-template.csv", 3),
}

all_rows: list[dict[str, str]] = []
identities: set[tuple[str, str]] = set()
counts: Counter[tuple[str, str]] = Counter()
for archive_name, (template_path, immutable_count) in packet_templates.items():
    with zipfile.ZipFile(ROOT / archive_name) as response_zip:
        if response_zip.testzip():
            raise SystemExit(f"FAIL: nested response ZIP CRC: {archive_name}")
        if set(response_zip.namelist()) != {"findings.md", "response.csv", "SHA256SUMS.txt"}:
            raise SystemExit(f"FAIL: nested response ZIP membership: {archive_name}")
        members = {name: response_zip.read(name) for name in response_zip.namelist()}
    nested_manifest = parse_manifest(members["SHA256SUMS.txt"])
    if set(nested_manifest) != {"findings.md", "response.csv"}:
        raise SystemExit(f"FAIL: nested manifest member set: {archive_name}")
    for name, expected in nested_manifest.items():
        if sha(members[name]) != expected:
            raise SystemExit(f"FAIL: nested manifest digest {archive_name}/{name}")

    fields, rows = csv_rows(members["response.csv"])
    template_fields, template_rows = csv_rows(template_path.read_bytes())
    if not rows or not template_rows:
        raise SystemExit(f"FAIL: empty response/template: {archive_name}")
    if len(rows) != len(template_rows):
        raise SystemExit(f"FAIL: row count differs from template: {archive_name}")
    if fields[: len(template_fields)] != template_fields:
        raise SystemExit(f"FAIL: packet-owned column order changed: {archive_name}")
    immutable_fields = template_fields if immutable_count is None else template_fields[:immutable_count]
    by_id = {row["review_item_id"]: row for row in template_rows}
    if len(by_id) != len(template_rows):
        raise SystemExit(f"FAIL: duplicate template IDs: {archive_name}")
    for row in rows:
        row_id = row.get("review_item_id", "")
        original = by_id.get(row_id)
        if original is None:
            raise SystemExit(f"FAIL: unexpected response ID {row_id}: {archive_name}")
        if any(row.get(field, "") != original.get(field, "") for field in immutable_fields):
            raise SystemExit(f"FAIL: packet-owned values changed for {row_id}")
        if row.get("candidate_commit") != EXPECTED_CANDIDATE or row.get("candidate_tree") != EXPECTED_TREE:
            raise SystemExit(f"FAIL: candidate binding for {row_id}")
        if row.get("review_date") != "2026-12-17":
            raise SystemExit(f"FAIL: review date for {row_id}")
        disposition = row.get("reviewer_disposition", row.get("disposition", ""))
        if disposition not in {"Accepted with limitations", "Unresolved", "Rejected"}:
            raise SystemExit(f"FAIL: disposition missing/invalid for {row_id}")
        identity = row.get("independence_statement", "")
        if "Supplemental only" not in identity:
            raise SystemExit(f"FAIL: supplemental-only status absent for {row_id}")
        reviewer_fields = fields[len(immutable_fields):]
        if any(not row.get(field, "").strip() for field in reviewer_fields):
            raise SystemExit(f"FAIL: blank reviewer-owned field for {row_id}")
        register = row.get("register", "") or ("T181" if archive_name.startswith("T181-") else "T188")
        counts[(register, disposition)] += 1
        identities.add((register, row_id))
        all_rows.append(row)

if len(all_rows) != 34 or len(identities) != 34:
    raise SystemExit(f"FAIL: response does not contain 34 unique register/row identities: {len(all_rows)} rows, {len(identities)} identities")
if counts[("T181", "Accepted with limitations")] != 16:
    raise SystemExit(f"FAIL: T181 disposition tally {counts}")
if counts[("T188", "Accepted with limitations")] != 7 or counts[("T188", "Unresolved")] != 11:
    raise SystemExit(f"FAIL: T188 disposition tally {counts}")
if sha(outer_data["README.md"]) != "aea0796572e40ace296cc9add17f1e40e2170dc7346e22bc7a0e3ec308ca0425":
    raise SystemExit("FAIL: outer README digest")

print("PASS: outer ZIP/hash/CRC/manifest; five nested ZIPs/hash/CRC/manifests; 34 unique IDs; packet-owned fields/order; exact candidate/tree; T181 16 accepted-with-limitations; T188 7 accepted-with-limitations + 11 unresolved; supplemental-only status preserved")
