#!/usr/bin/env python3
"""Verify R.B.'s T242 response against the preserved handoff and candidate."""
from __future__ import annotations

import csv
import hashlib
import io
import subprocess
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT.parent
TRANSFER = EVIDENCE / "t206-t242-independent-review-transfer-20261217"
REPOSITORY = ROOT.parents[3]
EXPECTED = {
    "RB-T242-20261217.zip": "2c5723f0c09c2fa3e68adb8d4855ddad46e076e8f9f3a95757b718c2d2abefcd",
    "review-response-template.csv": "afe42f62ed23786455dca3a5ff58389beca06388a86f0e8a822f0129602e4a73",
    "review.md": "510d5bec891d369bbc42e63163ec07bd32f547962bca0e46e157e3c7cb90c05a",
    "SHA256SUMS.txt": "2ebdc5d97ca4f2c5a062ad51338da143a56accac93ec3fc0a122ce409e1b7506",
}
EXPECTED_COMMIT = "a1e48ff3e248ef841e744df1e2ea57a92aac147a"
EXPECTED_TREE = "c69607259ee8c5bad5a5cd8d989f09daf3ea61a9"
EXPECTED_PARENT = "3bd71ccc3762bb93deb7cd1f6723ad8152c3a30e"
ITEM = "USAGE-U-FIDO-PAIRED-HOST-MODEL-001"
EXPECTED_PRIOR_A5 = "b22c46b70c0524a8b4899eb7f7a1f085d50f553545f720bee7d2cc7cb78ff1c3"
PACKET_FIELDS = ("review_item_id", "candidate_commit", "candidate_tree")
REVIEW_FIELDS = ("reviewer", "reviewer_role", "review_date", "independence_statement", "disposition", "rationale", "limitations")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def csv_rows(data: bytes) -> tuple[list[str], list[dict[str, str]]]:
    stream = io.StringIO(data.decode("utf-8-sig"), newline="")
    reader = csv.DictReader(stream)
    return reader.fieldnames or [], list(reader)


def main() -> None:
    for name, expected in EXPECTED.items():
        if sha((ROOT / name).read_bytes()) != expected:
            fail(f"response artifact hash mismatch: {name}")
    manifest_entries: dict[str, str] = {}
    for line in (ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8-sig").splitlines():
        if line.strip():
            value, name = line.split(maxsplit=1)
            manifest_entries[name.strip()] = value.lower()
    if set(manifest_entries) != {"review-response-template.csv", "review.md"}:
        fail("response manifest members differ")
    for name, expected in manifest_entries.items():
        if sha((ROOT / name).read_bytes()) != expected:
            fail(f"response manifest mismatch: {name}")

    archive = ROOT / "RB-T242-20261217.zip"
    with zipfile.ZipFile(archive) as response_zip:
        if response_zip.testzip() is not None:
            fail("response ZIP CRC failure")
        expected_members = {"review-response-template.csv", "review.md", "SHA256SUMS.txt"}
        if set(response_zip.namelist()) != expected_members:
            fail("unexpected response ZIP members")
        for name in expected_members:
            if response_zip.read(name) != (ROOT / name).read_bytes():
                fail(f"response ZIP payload differs from preserved file: {name}")

    sealed_packet = TRANSFER / "t242-sealed-child-packet.zip"
    with zipfile.ZipFile(sealed_packet) as packet_zip:
        if packet_zip.testzip() is not None:
            fail("sealed child packet CRC failure")
        template_fields, template_rows = csv_rows(packet_zip.read("review-response-template.csv"))
    response_fields, response_rows = csv_rows((ROOT / "review-response-template.csv").read_bytes())
    if response_fields != template_fields or len(response_rows) != 1 or len(template_rows) != 1:
        fail("response schema or row count differs from sealed template")
    if tuple(response_fields) != (*PACKET_FIELDS, *REVIEW_FIELDS):
        fail("unexpected packet/reviewer column order")
    packet_row, response_row = template_rows[0], response_rows[0]
    for field in PACKET_FIELDS:
        if response_row[field] != packet_row[field]:
            fail(f"packet-owned field changed: {field}")
    if packet_row["review_item_id"] != ITEM or response_row["review_item_id"] != ITEM:
        fail("unexpected T242 row ID")
    if response_row["candidate_commit"] != EXPECTED_COMMIT or response_row["candidate_tree"] != EXPECTED_TREE:
        fail("response candidate binding differs")
    if any(not response_row[field].strip() for field in REVIEW_FIELDS):
        fail("reviewer-owned field is blank")
    if response_row["disposition"] != "Accepted with limitations":
        fail("unexpected disposition")
    statement = response_row["independence_statement"].lower()
    if not all(token in statement for token in ("neither authored nor participated", "original t188 response", "prior f5 t188 assessment", "previous t242 supplemental assessments")):
        fail("reviewer eligibility statement is incomplete")
    if "without relying" not in statement or "owner" not in statement:
        fail("reviewer independence basis is incomplete")

    tree = subprocess.check_output(["git", "-C", str(REPOSITORY), "rev-parse", f"{EXPECTED_COMMIT}^{{tree}}"], text=True).strip()
    parent = subprocess.check_output(["git", "-C", str(REPOSITORY), "rev-parse", f"{EXPECTED_COMMIT}^"], text=True).strip()
    if tree != EXPECTED_TREE or parent != EXPECTED_PARENT:
        fail("candidate tree or parent mismatch")
    subprocess.run(["python", str(TRANSFER / "verify_transfer.py")], check=True)
    subprocess.run(["python", str(EVIDENCE / "t188-paired-device-model-redaction-followup-20261217" / "verify_packet.py"), "--repository", str(REPOSITORY)], check=True)

    prior_a5 = EVIDENCE / "t206-combined-review-response-ta-20261217" / "A5.csv"
    if sha(prior_a5.read_bytes()) != EXPECTED_PRIOR_A5:
        fail("historical T.A. A5 response hash changed")
    with prior_a5.open(newline="", encoding="utf-8-sig") as stream:
        old = list(csv.DictReader(stream))
    if len(old) != 1 or "Supplemental only" not in old[0]["independence_statement"]:
        fail("historical T.A. A5 response was changed or unexpected")
    print("PASS: R.B. response hashes/manifest/CRC; exact template columns and immutable fields; independent eligibility statement; T242 candidate/tree/parent; sealed transfer and child packet; prior A5 preserved")


if __name__ == "__main__":
    main()
