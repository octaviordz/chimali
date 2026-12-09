#!/usr/bin/env python3
"""Verify packet references and the two candidate-bound runtime supplements."""

from __future__ import annotations

import hashlib
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
EXPECTED = {
    "../t168-memory-trim-callback-fa7073bc-20261209/SHA256SUMS.txt":
        "6c48f89d735a85992f0901a91e73fda7fb165e9067e3c016cce3af6f7975c12d",
    "../t168-password-copy-fa7073bc-20261209/SHA256SUMS.txt":
        "eec4ee78ad03cb60561313f6350019ee1309712b60cb7ee5d5e6b24013d71add",
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_manifest() -> int:
    manifest = ROOT / "SHA256SUMS.txt"
    if not manifest.is_file():
        raise ValueError("SHA256SUMS.txt is missing")
    count = 0
    for number, line in enumerate(manifest.read_text(encoding="utf-8").splitlines(), 1):
        expected, relative = line.split(" *", 1)
        path = (ROOT / relative).resolve()
        if ROOT.resolve() not in path.parents or not path.is_file():
            raise ValueError(f"manifest path missing or outside packet on line {number}: {relative}")
        if digest(path) != expected:
            raise ValueError(f"packet digest mismatch: {relative}")
        count += 1
    if not count:
        raise ValueError("SHA256SUMS.txt contains no files")
    return count


def main() -> None:
    count = check_manifest()
    for relative, expected in EXPECTED.items():
        path = (ROOT / relative).resolve()
        if not path.is_file() or digest(path) != expected:
            raise ValueError(f"referenced supplement manifest mismatch: {relative}")
    for supplement in ("t168-memory-trim-callback-fa7073bc-20261209", "t168-password-copy-fa7073bc-20261209"):
        result = subprocess.run(
            [sys.executable, "-B", "verify.py"],
            cwd=ROOT.parent / supplement,
            check=False,
            capture_output=True,
            text=True,
        )
        if result.returncode:
            raise ValueError(f"{supplement} verifier failed: {result.stdout}{result.stderr}")
        print(result.stdout.strip())
    print(f"PASS: {count} packet files and both referenced evidence supplements verified.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
