#!/usr/bin/env python3
"""Verify T.A.'s eligibility addendum against the preserved response."""
from __future__ import annotations

import argparse
import csv
import hashlib
import subprocess
import zipfile
from pathlib import Path

EXPECTED_ZIP = "6d84c01746843abb4b703aeb275de5d7872c40b78c281948e8f6d64a5a891123"
EXPECTED_MANIFEST = "febc1f7a3588994f4979f46b024f145c73d06a2d418193e0ba4712f3ef49a2c2"
EXPECTED_T242 = "USAGE-U-FIDO-PAIRED-HOST-MODEL-001"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    original = root.parent / "t206-combined-review-response-ta-20261217"
    archive = root / "TA-eligibility-20261217.zip"
    manifest = root / "SHA256SUMS.txt"
    if digest(archive) != EXPECTED_ZIP:
        fail("addendum ZIP hash mismatch")
    if digest(manifest) != EXPECTED_MANIFEST:
        fail("addendum manifest hash mismatch")

    entries: dict[str, str] = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        if line.strip():
            value, name = line.split(maxsplit=1)
            entries[name.strip()] = value.lower()
    if set(entries) != {"addendum.md", "eligibility.csv"}:
        fail("unexpected addendum manifest entries")
    for name, expected in entries.items():
        if digest(root / name) != expected:
            fail(f"addendum payload mismatch: {name}")

    with zipfile.ZipFile(archive) as zf:
        if zf.testzip() is not None:
            fail("addendum ZIP CRC check failed")
        if set(zf.namelist()) != {"addendum.md", "eligibility.csv", "SHA256SUMS.txt"}:
            fail("unexpected addendum ZIP members")
        for name, expected in entries.items():
            if hashlib.sha256(zf.read(name)).hexdigest() != expected:
                fail(f"ZIP payload differs from manifest: {name}")
        if hashlib.sha256(zf.read("SHA256SUMS.txt")).hexdigest() != EXPECTED_MANIFEST:
            fail("embedded addendum manifest differs")

    # Revalidate the preserved original response before applying an overlay.
    subprocess.run(
        ["python", str(original / "verify_response.py"), "--repository", str(args.repository)],
        check=True,
    )
    decisions = read_csv(original / "decisions.csv")
    eligibility = read_csv(root / "eligibility.csv")
    if len(decisions) != 18 or len(eligibility) != 18:
        fail("expected 18 original decisions and 18 eligibility rows")
    fields = ("packet", "task", "review_item_id", "candidate_commit", "candidate_tree", "disposition")
    original_map = {tuple(row[field] for field in fields): row for row in decisions}
    eligibility_map = {tuple(row[field] for field in fields): row for row in eligibility}
    if len(original_map) != 18 or set(original_map) != set(eligibility_map):
        fail("eligibility rows do not match original decision IDs and candidate bindings")
    eligible = [row for row in eligibility if row["eligibility"] == "Eligible subject to intake verification"]
    supplemental = [row for row in eligibility if row["eligibility"] == "Supplemental only"]
    if len(eligible) != 17 or len(supplemental) != 1:
        fail(f"expected 17 eligible and one supplemental row; got {len(eligible)} / {len(supplemental)}")
    if len([row for row in eligible if row["task"] == "T188"]) != 16 or len([row for row in eligible if row["task"] == "T181"]) != 1:
        fail("eligible tally must be 16 T188 and one T181")
    if len(supplemental) != 1 or supplemental[0]["review_item_id"] != EXPECTED_T242 or supplemental[0]["packet"] != "A5":
        fail("T242/A5 must remain supplemental")

    for row in eligibility:
        tree = subprocess.check_output(
            ["git", "-C", str(args.repository), "rev-parse", f"{row['candidate_commit']}^{{tree}}"], text=True
        ).strip()
        if tree != row["candidate_tree"]:
            fail(f"candidate/tree mismatch: {row['candidate_commit']}")
    addendum = (root / "addendum.md").read_text(encoding="utf-8")
    if "The project owner confirmed cross-session independence in this conversation" not in addendum:
        fail("owner cross-session attestation not recorded in addendum")
    print("PASS: addendum ZIP/CRC/manifest; preserved original response; 18 exact row/candidate bindings; 17 eligible (16 T188, 1 T181); A5/T242 supplemental")


if __name__ == "__main__":
    main()
