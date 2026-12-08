#!/usr/bin/env python3
"""Verify the four post-packet T168 supplements for a focused review handoff."""
from __future__ import annotations

import csv
import hashlib
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
EVIDENCE = HERE.parent
RESPONSE = EVIDENCE / "t168-independent-review-response-9972d843-20261208"
COMMIT = "9972d843a02d1f924519e8c8f5875feb67ea22d6"
TREE = "e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b"
RESPONSE_SHA256 = "b91e8d909ebcee02a944155e695c60776b7565ee1d8c39c7e2ed9cc06861461d"
ROWS = {
    "U-APP-CLIPBOARD-DI-001": ("t168-clipboard-di-correction-9972d843-20261208", "verify.py"),
    "U-APP-DIAGNOSTIC-VAULT-R8-001": ("t168-diagnostic-vault-r8-9972d843-api29-20261208", "verify.py"),
    "U-APP-DIAG-DIRECT-SINK-TEST-001": (
        "t168-direct-logcat-diagnosticrelease-9972d843-api29-20261208",
        "verify.py",
    ),
    "U-APP-DIAG-DIRECT-SINK-DEBUG-001": (
        "t168-direct-logcat-diagnosticdebug-9972d843-api29-20261208",
        "verify.py",
    ),
}


def fail(message: str) -> None:
    raise SystemExit(f"T168 focused review addendum failed: {message}")


def main() -> None:
    repo = HERE.parents[3]
    tree = subprocess.check_output(
        ["git", "-C", str(repo), "rev-parse", f"{COMMIT}^{{tree}}"], text=True
    ).strip()
    if tree != TREE:
        fail(f"candidate tree mismatch: {tree}")

    response_file = RESPONSE / "t168-independent-review-response-completed.csv"
    if hashlib.sha256(response_file.read_bytes()).hexdigest() != RESPONSE_SHA256:
        fail("completed reviewer response changed from the reviewed artifact")
    with response_file.open(newline="", encoding="utf-8-sig") as stream:
        response = {row["usage_id"]: row for row in csv.DictReader(stream)}
    if len(response) != 348:
        fail(f"expected 348 reviewer rows, found {len(response)}")

    for usage_id, (folder, verifier) in ROWS.items():
        row = response.get(usage_id)
        if row is None or row["reviewer_disposition"] != "Unresolved":
            fail(f"expected {usage_id} to remain Unresolved in the full response")
        if row.get("supplemental_evidence_paths", "").strip():
            fail(f"full response already cites new evidence for {usage_id}; review scope changed")
        path = EVIDENCE / folder / verifier
        result = subprocess.run(
            [sys.executable, "-B", str(path)],
            cwd=repo,
            text=True,
            capture_output=True,
            check=False,
        )
        if result.returncode:
            fail(f"{usage_id} supplement verifier failed:\n{result.stdout}\n{result.stderr}")
        print(f"PASS: {usage_id}: {result.stdout.strip().splitlines()[-1]}")

    print("PASS: exact 9972 candidate/tree and unchanged full reviewer response verified")
    print("PASS: all four rows remain unresolved without the later supplement paths")
    print("PASS: all four candidate-bound supplements verify; focused review request is valid")


if __name__ == "__main__":
    main()
