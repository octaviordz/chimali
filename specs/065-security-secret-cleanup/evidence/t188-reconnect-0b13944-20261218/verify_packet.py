#!/usr/bin/env python3
"""Verify the T188 reconnect follow-up packet against its exact Git candidate."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import subprocess
from pathlib import Path


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def git_bytes(repo: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), *args])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    meta = json.loads((root / "candidate.json").read_text(encoding="utf-8"))
    commit = meta["candidate_commit"]
    assert git(args.repository, "rev-parse", commit) == commit
    assert git(args.repository, "rev-parse", f"{commit}^{{tree}}") == meta["candidate_tree"]
    assert git(args.repository, "rev-parse", f"{commit}^") == meta["parent_commit"]
    bindings = list(csv.DictReader((root / "source-bindings.csv").open(encoding="utf-8-sig", newline="")))
    assert len(bindings) == 6
    for row in bindings:
        path = row["path"]
        snapshot = root / "source" / Path(path)
        assert git(args.repository, "rev-parse", f"{commit}:{path}") == row["git_blob"], path
        assert sha256(snapshot) == row["sha256"], path
        assert git_bytes(args.repository, "show", f"{commit}:{path}") == snapshot.read_bytes(), path
    apk = root / meta["build"]["apk"]
    assert apk.stat().st_size == meta["build"]["apk_bytes"]
    assert sha256(apk) == meta["build"]["apk_sha256"]
    client = (root / "scanner-nokia-api31.txt").read_text(encoding="utf-8")
    peer = (root / "peer-motorola-api33.txt").read_text(encoding="utf-8")
    assert "OK (1 test)" in client and "Time: 40.765" in client
    assert "OK (1 test)" in peer and "Time: 240.277" in peer
    assert "cycles=50" in (root / "nokia-filtered-logcat.txt").read_text(encoding="utf-8")
    peer_log = (root / "filtered-device-logcat.txt").read_text(encoding="utf-8")
    assert "successfulConnections=1" in peer_log
    assert "successfulDisconnectCallbacks=1" in peer_log
    assert "failedStatusCallbacks=0" in peer_log
    assert "Nokia 5.4" in (root / "device-preflight.txt").read_text(encoding="utf-8")
    assert "moto g stylus 5G (2022)" in (root / "device-preflight.txt").read_text(encoding="utf-8")
    postflight = (root / "device-postflight.txt").read_text(encoding="utf-8")
    assert postflight.count("package:/") == 0
    assert "Nokia 5.4\n31\n0" in postflight
    assert "moto g stylus 5G (2022)\n33\n1" in postflight
    sums = root / "SHA256SUMS.txt"
    for line in sums.read_text(encoding="utf-8").splitlines():
        expected, rel = line.split("  ", 1)
        assert sha256(root / rel) == expected, rel
    print("PASS: exact candidate/tree/parent; 6 source blobs; APK; client 50-cycle and peer 1/1 results; device restoration; packet hashes")


if __name__ == "__main__":
    main()
