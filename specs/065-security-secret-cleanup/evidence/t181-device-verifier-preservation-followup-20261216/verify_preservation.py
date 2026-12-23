#!/usr/bin/env python3
"""Fail-closed gate for R5-F01 original verifier/manifest identity."""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
from pathlib import Path

EXPECTED_ORIGINAL_VERIFIER = "18b641fd1c7f669c9ce124a42c1a34ee6caeaa80ec907f1b0a4dd76d05e1f576"
EXPECTED_ORIGINAL_MANIFEST = "bd06735046d720796e33393dfd047af65aabc7304f387f40002517a40c67cb90"
OBSERVED_CURRENT_VERIFIER = "d45e5c2fad5a59c4c8e5983e93895b2f833e75bcccb3d0272ca1687db7026388"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check_before_invocation(
    verifier_bytes: bytes,
    manifest_bytes: bytes,
    *,
    expected_verifier: str = EXPECTED_ORIGINAL_VERIFIER,
    expected_manifest: str = EXPECTED_ORIGINAL_MANIFEST,
    invoke_original=None,
) -> tuple[str, str]:
    actual_verifier = digest(verifier_bytes)
    actual_manifest = digest(manifest_bytes)
    errors = []
    if actual_verifier != expected_verifier:
        errors.append(f"original verifier digest mismatch: expected {expected_verifier}, observed {actual_verifier}")
    if actual_manifest != expected_manifest:
        errors.append(f"original manifest digest mismatch: expected {expected_manifest}, observed {actual_manifest}")
    if errors:
        raise ValueError("; ".join(errors))
    if invoke_original is not None:
        invoke_original()
    return actual_verifier, actual_manifest


def verify_packet_manifest(root: Path) -> None:
    manifest_path = root / "SHA256SUMS.txt"
    lines = manifest_path.read_text(encoding="utf-8").splitlines()
    expected: dict[str, str] = {}
    for line in lines:
        if not line:
            continue
        sha, rel = line.split("  ", 1)
        if rel in expected:
            raise ValueError(f"duplicate packet manifest path: {rel}")
        expected[rel] = sha
    actual = {
        path.relative_to(root).as_posix()
        for path in root.rglob("*")
        if path.is_file() and path.name != "SHA256SUMS.txt" and "__pycache__" not in path.parts
    }
    if actual != set(expected):
        raise ValueError("packet manifest file set mismatch")
    for rel, sha in expected.items():
        if digest((root / rel).read_bytes()) != sha:
            raise ValueError(f"packet artifact digest mismatch: {rel}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--original-packet", required=True, type=Path)
    parser.add_argument("--repository", required=True, type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    original = args.original_packet.resolve()
    repository = args.repository.resolve()
    verify_packet_manifest(root)
    observed = root / "preserved-current-verifier-d45e5c2f.py"
    preserved_manifest = root / "preserved-original-manifest.txt"
    original_verifier = original / "verify_packet.py"
    original_manifest = original / "SHA256SUMS.txt"
    if observed.read_bytes() != original_verifier.read_bytes():
        raise ValueError("preserved current verifier differs from current original-packet path")
    if preserved_manifest.read_bytes() != original_manifest.read_bytes():
        raise ValueError("preserved manifest differs from current original-packet path")
    if digest(observed.read_bytes()) != OBSERVED_CURRENT_VERIFIER:
        raise ValueError("current verifier no longer matches the recorded observed digest")
    if digest(original_manifest.read_bytes()) != EXPECTED_ORIGINAL_MANIFEST:
        raise ValueError("original evidence manifest changed")

    invoked = False

    def forbidden_invocation() -> None:
        nonlocal invoked
        invoked = True
        subprocess.check_call([sys.executable, str(original_verifier), "--repository", str(repository)])

    try:
        check_before_invocation(observed.read_bytes(), original_manifest.read_bytes(), invoke_original=forbidden_invocation)
    except ValueError as error:
        if invoked:
            raise ValueError("integrity mismatch was detected only after invoking original verifier") from error
        if "original verifier digest mismatch" not in str(error):
            raise
        print(f"PASS: R5-F01 mismatch reproduced fail-closed before original verifier invocation: {error}")
        print("STATUS: preservation unresolved; authentic previously reviewed verifier bytes unavailable")
        return 0
    raise ValueError("unexpectedly accepted original verifier; re-evaluate the recorded discrepancy")


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
