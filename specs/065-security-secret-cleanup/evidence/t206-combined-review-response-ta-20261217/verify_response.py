#!/usr/bin/env python3
"""Verify the preserved T.A. combined response and its candidate mapping."""
from __future__ import annotations

import argparse
import csv
import hashlib
import re
import subprocess
import zipfile
from pathlib import Path


EXPECTED_ZIP = "8f4188afdccf25f9fe0339acb3141899b6f3df25a34da2a766e09484023704cc"
EXPECTED_MANIFEST = "f447620640cdcd22b4e345fe5d54555ed0dd316d72a1674d8171e0ad150be560"
EXPECTED_ROWS = 18
EXPECTED_PACKET_COUNTS = {
    "A0": 2, "A1": 1, "A2": 1, "A3": 1, "A4": 1, "A5": 1,
    "A6": 1, "B": 1, "C0": 1, "C1": 1, "C2": 1, "D": 6,
}
RESPONSE_FILES = {
    "A0": "A0.csv", "A1": "A1.csv", "A2": "A2.csv", "A3": "A3.csv",
    "A4": "A4.csv", "A5": "A5.csv", "B": "B.csv", "C0": "C0.csv",
    "C1": "C1.csv", "C2": "C2.csv", "D": "D.csv",
}
EXPECTED_IDS = {
    "USAGE-U-FIDO-LOG-DIRECTORY-CONTRACT-OWNER-001": ("c3116e95f388b7ce0d68b2e5bf601cec8b851841", "9b1c1572dc87918a393752a127b42145f4f147df"),
    "USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001": ("f3a3bb755edee07b7675a44e4735eb190dfafdfb", "157ddd39b6891833ba067f95c60fe1051439de71"),
    "USAGE-U-FIDO-LEGACY-REPOSITORY-API-OWNER-001": ("c3116e95f388b7ce0d68b2e5bf601cec8b851841", "9b1c1572dc87918a393752a127b42145f4f147df"),
    "USAGE-U-FIDO-LEGACY-SERVICE-API-OWNER-001": ("440009e7017e68c83875e20f07355ad34b4d4b1b", "a24825adf4232d35f269575484993177be9f0d91"),
    "USAGE-U-FIDO-MNEMONIC-IME-POLICY-001": ("25268e5c01e96e911c8a8af69d33c8494bf1405a", "b965f7aaab3d59d7e3832423a38a7ece674b0ce9"),
    "USAGE-U-FIDO-PAIRED-HOST-MODEL-001": ("a1e48ff3e248ef841e744df1e2ea57a92aac147a", "c69607259ee8c5bad5a5cd8d989f09daf3ea61a9"),
    "USAGE-U-FIDO-BIOMETRIC-PROMPT-IDENTITY-BOUNDARY-001": ("c3116e95f388b7ce0d68b2e5bf601cec8b851841", "9b1c1572dc87918a393752a127b42145f4f147df"),
    "USAGE-U-FIDO-PAIRED-HOST-SCHEMA-001": ("440009e7017e68c83875e20f07355ad34b4d4b1b", "a24825adf4232d35f269575484993177be9f0d91"),
    "USAGE-U-VAULT-LABEL-UI-MODEL-001": ("f26bd683b16013a0422ab7e5f3fa9a56b03ce267", "b0d5e09cf743e6ded3e528678730ae52a6cc0744"),
    "USAGE-U-VAULT-LIST-RENDERING-001": ("385496a36164a3ff3090717c0052fe4b2bb017ac", "60aad80ad6ed7a84b7abf782e04749ea19b987d0"),
    "USAGE-U-FIDO-CONNECTED-HOST-SCREEN-001": ("5e1a51dcc3f596cfb893f6177d5b914079ed129f", "74bd66f8195204095968b0484127be29b6643e24"),
    "INV-REMOVAL-U-CORE-PASSKEY-DIAGNOSTIC-OWNER-001": ("5e1a51dcc3f596cfb893f6177d5b914079ed129f", "74bd66f8195204095968b0484127be29b6643e24"),
    "INV-REMOVAL-U-CORE-PASSKEY-REPOSITORY-API-001": ("5e1a51dcc3f596cfb893f6177d5b914079ed129f", "74bd66f8195204095968b0484127be29b6643e24"),
    "INV-REMOVAL-U-CORE-PASSKEY-SERVICE-API-001": ("5e1a51dcc3f596cfb893f6177d5b914079ed129f", "74bd66f8195204095968b0484127be29b6643e24"),
    "INV-REMOVAL-U-CORE-PASSKEY-USECASE-API-001": ("5e1a51dcc3f596cfb893f6177d5b914079ed129f", "74bd66f8195204095968b0484127be29b6643e24"),
    "INV-REMOVAL-U-CORE-PASSKEY-ID-DIAGNOSTIC-OWNER-001": ("5e1a51dcc3f596cfb893f6177d5b914079ed129f", "74bd66f8195204095968b0484127be29b6643e24"),
    "INV-REMOVAL-U-CORE-PASSKEY-DIAGNOSTIC-TEST-001": ("5e1a51dcc3f596cfb893f6177d5b914079ed129f", "74bd66f8195204095968b0484127be29b6643e24"),
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    archive = root / "TA-20261217.zip"
    manifest = root / "SHA256SUMS.txt"

    if sha(archive) != EXPECTED_ZIP:
        fail("review ZIP SHA-256 differs from reviewer-provided digest")
    if sha(manifest) != EXPECTED_MANIFEST:
        fail("review manifest SHA-256 differs from reviewer-provided digest")

    entries: dict[str, str] = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, filename = line.split(maxsplit=1)
        entries[filename.strip()] = digest
    if len(entries) != 14:
        fail(f"expected 14 manifest entries, found {len(entries)}")
    for filename, expected in entries.items():
        path = root / filename
        if not path.is_file() or sha(path) != expected:
            fail(f"manifest mismatch: {filename}")

    with zipfile.ZipFile(archive) as zf:
        if zf.testzip() is not None:
            fail("review ZIP CRC check failed")
        zip_members = [name for name in zf.namelist() if not name.endswith("/")]
        zip_entries = {Path(name).name for name in zip_members}
        if zip_entries != set(entries) | {"SHA256SUMS.txt"}:
            fail("ZIP members differ from manifest payload plus manifest")
        if len(zip_members) != len(zip_entries):
            fail("ZIP contains duplicate basename entries")
        member_by_name = {Path(name).name: name for name in zip_members}
        for filename, expected in entries.items():
            payload = zf.read(member_by_name[filename])
            if hashlib.sha256(payload).hexdigest() != expected:
                fail(f"ZIP payload differs from reviewer manifest: {filename}")
        if hashlib.sha256(zf.read(member_by_name["SHA256SUMS.txt"])).hexdigest() != EXPECTED_MANIFEST:
            fail("ZIP's embedded reviewer manifest differs from preserved manifest")

    with (root / "decisions.csv").open(newline="", encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != EXPECTED_ROWS:
        fail(f"expected {EXPECTED_ROWS} consolidated decisions, found {len(rows)}")
    counts: dict[str, int] = {}
    for row in rows:
        required = ("packet", "task", "review_item_id", "candidate_commit", "candidate_tree", "reviewer_name", "reviewer_role", "review_date", "independence_statement", "disposition", "rationale", "limitations")
        for field in required:
            if not row.get(field, "").strip():
                fail(f"empty {field} for {row.get('review_item_id', '<unknown>')}")
        if row["disposition"] != "Accepted with limitations":
            fail(f"unexpected disposition for {row['review_item_id']}: {row['disposition']}")
        expected = EXPECTED_IDS.get(row["review_item_id"])
        if expected is None or (row["candidate_commit"], row["candidate_tree"]) != expected:
            fail(f"unexpected candidate binding for {row['review_item_id']}")
        counts[row["packet"]] = counts.get(row["packet"], 0) + 1
        actual_tree = subprocess.check_output(
            ["git", "-C", str(args.repository), "rev-parse", f"{row['candidate_commit']}^{{tree}}"], text=True
        ).strip()
        if actual_tree != row["candidate_tree"]:
            fail(f"Git tree mismatch for {row['candidate_commit']}")
    if counts != EXPECTED_PACKET_COUNTS:
        fail(f"packet row counts differ: {counts}")
    if sum(row["task"] == "T188" for row in rows) != 17 or sum(row["task"] == "T181" for row in rows) != 1:
        fail("expected 17 T188 and 1 T181 register assessments")
    if len({(row["task"], row["review_item_id"]) for row in rows}) != EXPECTED_ROWS:
        fail("duplicate task/row assessment")

    # The consolidated map must agree with each packet-specific response CSV.
    # A6 is Markdown and is checked separately below.
    for packet, filename in RESPONSE_FILES.items():
        with (root / filename).open(newline="", encoding="utf-8-sig") as stream:
            child_rows = list(csv.DictReader(stream))
        parent_rows = [row for row in rows if row["packet"] == packet]
        if len(child_rows) != len(parent_rows):
            fail(f"{packet}: child response row count does not match decisions.csv")
        by_id = {row["review_item_id"]: row for row in parent_rows}
        for child in child_rows:
            item_id = child.get("review_item_id", "").strip()
            if not item_id or item_id not in by_id:
                fail(f"{packet}: response row has missing or unexpected ID {item_id!r}")
            parent = by_id[item_id]
            child_commit = child.get("candidate_commit", "") or child.get("reviewed_candidate_commit", "")
            child_tree = child.get("candidate_tree", "") or child.get("reviewed_candidate_tree", "")
            child_disposition = child.get("disposition", "") or child.get("reviewer_disposition", "")
            if (child_commit, child_tree, child_disposition) != (parent["candidate_commit"], parent["candidate_tree"], parent["disposition"]):
                fail(f"{packet}: candidate/disposition mismatch for {item_id}")

    a6 = (root / "A6.md").read_text(encoding="utf-8")
    a6_row = next(row for row in rows if row["packet"] == "A6")
    if a6_row["review_item_id"] not in a6 or a6_row["candidate_commit"] not in a6 or a6_row["candidate_tree"] not in a6 or a6_row["disposition"] not in a6:
        fail("A6 Markdown response differs from consolidated decision")

    preservation_manifest = root / "PRESERVATION-SHA256SUMS.txt"
    if preservation_manifest.exists():
        preserved: dict[str, str] = {}
        for line in preservation_manifest.read_text(encoding="ascii").splitlines():
            digest, filename = line.split(maxsplit=1)
            preserved[filename.strip()] = digest
        actual_files = {
            path.relative_to(root).as_posix()
            for path in root.rglob("*")
            if path.is_file() and path != preservation_manifest
        }
        if actual_files != set(preserved):
            fail("preservation manifest file set differs from evidence directory")
        for filename, expected in preserved.items():
            if sha(root / filename) != expected:
                fail(f"preservation manifest mismatch: {filename}")

    print("PASS: ZIP bytes/CRC and manifests; response files match consolidated decisions; 18 candidate-bound decisions (17 T188, 1 T181)")


if __name__ == "__main__":
    main()
