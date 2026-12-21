#!/usr/bin/env python3
"""Verify the T260 interim reviewer handoff folder and sibling ZIP."""
from __future__ import annotations

import hashlib
import zipfile
from pathlib import Path


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_manifest(path: Path) -> dict[str, str]:
    entries: dict[str, str] = {}
    for line in path.read_text(encoding="ascii").splitlines():
        expected, name = line.split("  ", 1)
        if name in entries:
            raise ValueError(f"duplicate manifest member: {name}")
        entries[name] = expected.lower()
    return entries


def main() -> None:
    folder = Path(__file__).resolve().parent
    packet = folder.parent / "t206-ta-t260-followup-review-packet-20261219.zip"
    sidecar = packet.with_suffix(packet.suffix + ".sha256")

    expected_files = read_manifest(folder / "SHA256SUMS.txt")
    actual_files = {
        path.name: sha(path.read_bytes())
        for path in folder.iterdir()
        if path.is_file() and path.name != "SHA256SUMS.txt"
    }
    if actual_files != expected_files:
        raise ValueError("folder file set or SHA-256 does not match SHA256SUMS.txt")

    expected_zip, named_zip = sidecar.read_text(encoding="ascii").strip().split("  ", 1)
    if named_zip != packet.name or sha(packet.read_bytes()) != expected_zip.lower():
        raise ValueError("transfer ZIP digest does not match its sidecar")
    with zipfile.ZipFile(packet) as archive:
        if archive.testzip() is not None:
            raise ValueError("transfer ZIP CRC failure")
        members = {Path(name).name: sha(archive.read(name)) for name in archive.namelist()}
    packet_files = {**expected_files, "SHA256SUMS.txt": sha((folder / "SHA256SUMS.txt").read_bytes())}
    if members != packet_files:
        raise ValueError("transfer ZIP member set or content differs from the verified folder")

    print(f"PASS folder manifest and transfer SHA-256; folder payloads={len(expected_files)}")
    print(f"PASS ZIP CRC and exact member/content match; archive members={len(members)}")
    print(f"TRANSFER_SHA256={expected_zip.lower()}")


if __name__ == "__main__":
    main()
