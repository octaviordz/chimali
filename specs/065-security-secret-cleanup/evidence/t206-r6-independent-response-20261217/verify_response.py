#!/usr/bin/env python3
"""Verify preserved R6 response hashes, packet IDs, immutable fields and candidate bindings."""

from __future__ import annotations

import csv
import hashlib
import io
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED_ZIP = "1bf715a26bd4c9819e4fe158a0f3171a23b66f9ab414acf5bc4f7b0a7afd1a0a"
EXPECTED_MANIFEST = "f40a0cb691919ee8405d6a83ad42cb52839de1cef603cbf6234063ed56920ef3"
PACKETS = {
    "T248-reviewer-response.csv": (
        "t206-r5-technical-followup-review-a221f970-20261217.zip",
        "reviewer-response-template.csv",
        (("T181", "USAGE-U-FIDO-MLDSA-CROSS-ENGINE-RESOURCE-001"),
         ("T188", "USAGE-U-FIDO-BLE-PHYSICAL-CORPUS-CLIENT-PRIVACY-001"),
         ("T188", "USAGE-U-FIDO-CONNECTED-HOST-TRANSPORT-001")),
    ),
    "T249-reviewer-response.csv": (
        "t181-home-request-observer-compose-2da866a-20261217.zip",
        "reviewer-response.csv",
        (("T249", "USAGE-U-SEC065-FIDO-015-HOME-REQUEST-OBSERVER"),),
    ),
    "T250-reviewer-response.csv": (
        "t188-connected-host-transport-b1cded2-20261217.zip",
        "reviewer-response.csv",
        (("T250", "USAGE-U-FIDO-CONNECTED-HOST-TRANSPORT-001"),),
    ),
}


def parse_csv(data: bytes) -> list[list[str]]:
    return list(csv.reader(io.StringIO(data.decode("utf-8-sig", errors="strict"), newline="")))


def normalize_blank_tail(rows: list[list[str]]) -> list[list[str]]:
    if not rows:
        return rows
    width = len(rows[0])
    return [row[:-1] if len(row) == width + 1 and row[-1] == "" else row for row in rows]


def main() -> int:
    errors: list[str] = []
    archive = ROOT / "RB-R6-20261217.zip"
    if hashlib.sha256(archive.read_bytes()).hexdigest() != EXPECTED_ZIP:
        errors.append("review response ZIP digest mismatch")
    manifest = (ROOT / "SHA256SUMS.txt").read_bytes()
    if hashlib.sha256(manifest).hexdigest() != EXPECTED_MANIFEST:
        errors.append("review response manifest digest mismatch")
    entries = 0
    for line in manifest.decode("utf-8").splitlines():
        if not line.strip():
            continue
        expected, name = line.split("  ", 1)
        path = (ROOT / name).resolve()
        if ROOT.resolve() not in path.parents or not path.is_file():
            errors.append(f"manifest path missing or unsafe: {name}")
            continue
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            errors.append(f"manifest digest mismatch: {name}")
        entries += 1
    with zipfile.ZipFile(archive) as zf:
        bad = zf.testzip()
        if bad:
            errors.append(f"ZIP CRC failure: {bad}")
        for name in ("findings.md", "SHA256SUMS.txt", *PACKETS):
            if name not in zf.namelist():
                errors.append(f"response archive missing {name}")

    candidate_bindings = {
        "T248": ("a221f970f60c568bbf46b35ce3bb38351773e84f", "0b3ef4530e17c46d3f169801951a92052416a578"),
        "T249": ("2da866a8d65947f6431cc996828a408eca129718", "2806dd6184c2769d788df527f4c4d64a43dd46c2"),
        "T250": ("b1cded2d8976bfdf0e3d50299f869352059122f6", "1184fbb1a4a0899936b17f6b998759713de4803f"),
    }
    expected_dispositions = {
        "T248": ["Accepted with limitations", "Rejected", "Accepted with limitations"],
        "T249": ["Unresolved"],
        "T250": ["Accepted with limitations"],
    }
    actual_dispositions: dict[str, list[str]] = {}
    for response_name, (packet_name, template_name, expected_rows) in PACKETS.items():
        packet_path = ROOT.parent / packet_name
        if not packet_path.is_file():
            errors.append(f"candidate packet missing: {packet_name}")
            continue
        with zipfile.ZipFile(packet_path) as packet:
            response = normalize_blank_tail(parse_csv((ROOT / response_name).read_bytes()))
            template = normalize_blank_tail(parse_csv(packet.read(template_name)))
        header, *rows = response
        template_header, *template_rows = template
        if header != template_header:
            errors.append(f"named column order differs for {response_name}")
            continue
        if len(rows) != len(expected_rows) or len(template_rows) != len(expected_rows):
            errors.append(f"row count mismatch for {response_name}")
            continue
        for i, (row, original, key) in enumerate(zip(rows, template_rows, expected_rows, strict=True), 1):
            if len(row) != len(header) or len(original) != len(header):
                errors.append(f"column count mismatch: {response_name} row {i}")
                continue
            task_col, row_col = (0, 1) if response_name == "T248-reviewer-response.csv" else (0, 2)
            if (row[task_col], row[row_col]) != key:
                errors.append(f"exact task/row identity mismatch: {response_name} row {i}")
            reviewer_cols = set(range(2, len(header))) if response_name == "T248-reviewer-response.csv" else set(range(5, len(header)))
            for col in range(len(header)):
                if col not in reviewer_cols and row[col] != original[col]:
                    errors.append(f"packet-owned field changed: {response_name} row {i} column {header[col]}")
            if any(not row[col].strip() for col in reviewer_cols):
                errors.append(f"reviewer field blank: {response_name} row {i}")
            identity_col, role_col = (2, 3) if response_name == "T248-reviewer-response.csv" else (5, 6)
            if row[identity_col] != "R. B." or row[role_col] != "Independent security reviewer":
                errors.append(f"reviewer identity/role mismatch: {response_name} row {i}")
            if response_name == "T248-reviewer-response.csv" and row[4] != "2026-12-17":
                errors.append(f"review date mismatch: {response_name} row {i}")
            if response_name != "T248-reviewer-response.csv":
                if row[3:5] != list(candidate_bindings[key[0]]):
                    errors.append(f"candidate binding mismatch: {response_name} row {i}")
            disposition_col = 6 if response_name == "T248-reviewer-response.csv" else 8
            actual_dispositions.setdefault("T248" if response_name == "T248-reviewer-response.csv" else key[0], []).append(row[disposition_col])
    if actual_dispositions != expected_dispositions:
        errors.append(f"dispositions differ: {actual_dispositions}")
    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"PASS: response archive/CRC, {entries}/4 manifest files, five exact rows, candidate bindings, immutable named fields and dispositions")
    print("Note: T249/T250 source templates contain a trailing unnamed empty CSV column; normalized without dropping any named field.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
