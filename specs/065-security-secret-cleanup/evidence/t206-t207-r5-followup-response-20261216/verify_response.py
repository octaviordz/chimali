#!/usr/bin/env python3
"""Verify received R5 follow-up artifacts and derived register overlays."""

from __future__ import annotations

import argparse
import csv
import hashlib
import subprocess
import sys
from pathlib import Path

EXPECTED = {
    "TA.txt": "0c8a6a654310647eff037fb60004391e8339111b317e10787d029ce31aee8f72",
    "r5-followup-response.csv": "d308e48918b2bcf3fe9449cdf14dd5e6b1b03023bdefdc1324b0fb330b0e6ec6",
    "credential-id-response.csv": "bbc0e33aed81f11ea496af82aa22098096e5637b7484e188c8b88a309de784b0",
}
EXPECTED_OVERLAY_IDS = {
    "R5-01-SOURCE-SHA256-ERRATUM",
    "USAGE-U-APP-FIDO-LOG-ORDER-001",
    "USAGE-U-FIDO-INITIALIZER-WRITER-CONFIG-001",
    "USAGE-U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001",
    "U-FIDO-TEST-CREDENTIAL-ID-BUFFER-CLEANUP-001",
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_manifest(root: Path) -> None:
    manifest = root / "SHA256SUMS.txt"
    listed: dict[str, str] = {}
    for line in manifest.read_text(encoding="utf-8-sig").splitlines():
        if line.strip():
            digest, rel = line.split("  ", 1)
            if rel in listed:
                raise ValueError(f"duplicate manifest entry: {rel}")
            listed[rel] = digest.lower()
    actual = {
        path.relative_to(root).as_posix()
        for path in root.rglob("*")
        if path.is_file() and path.name != "SHA256SUMS.txt" and "__pycache__" not in path.parts
    }
    if set(listed) != actual:
        raise ValueError("response folder manifest does not cover the exact file set")
    for rel, expected in listed.items():
        if sha(root / rel) != expected:
            raise ValueError(f"response folder manifest mismatch: {rel}")
    for name, expected in EXPECTED.items():
        if sha(root / name) != expected:
            raise ValueError(f"reviewer-provided canonical digest mismatch: {name}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True, type=Path)
    parser.add_argument("--r4-ledgers", required=True, type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    verify_manifest(root)
    with (root / "review-overlay.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 5 or {row["review_item_id"] for row in rows} != EXPECTED_OVERLAY_IDS:
        raise ValueError("review overlay does not contain the exact five reviewed items")
    if any(row["reviewer"] != "T. A." or row["reviewer_role"] != "Independent security reviewer" or row["review_date"] != "2026-12-16" for row in rows):
        raise ValueError("reviewer identity/role/date mismatch")
    subprocess.check_call([
        sys.executable,
        str(root / "apply_and_verify_response.py"),
        "--repository", str(args.repository.resolve()),
        "--r4-ledgers", str(args.r4_ledgers.resolve()),
    ])
    print("PASS: received response digests, exact row set, identities, candidate trees, and additive ledgers verified")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
