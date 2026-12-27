#!/usr/bin/env python3
"""Verify the T260 clean-compile addendum folder and transfer package."""

from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
import zipfile
from pathlib import Path, PurePosixPath

ZIP_NAME = "t260-provider-state-clean-compile-addendum-d882912a-20261219.zip"
ZIP_SHA256 = "4b8b359aea5ab75937dc080e603cfd312c4deaeae358dfd8619b9c066157978f"
INNER_MANIFEST_SHA256 = "d3776ae8665e159d809a64297fbece1fd1d6c2d8080c3ef6612abd160358f88a"
SOURCE_SHA256 = "eeea25eec7bf808a9244205f5fab5761e10b59aef0c4cf9780fe3ca53613a7ab"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify_manifest(folder: Path, manifest_path: Path) -> set[str]:
    lines = manifest_path.read_text(encoding="ascii").splitlines()
    expected: dict[str, str] = {}
    for line in lines:
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if not match:
            raise SystemExit(f"FAIL: malformed manifest line: {line!r}")
        digest, relative = match.groups()
        path = PurePosixPath(relative)
        if path.is_absolute() or ".." in path.parts or relative in expected:
            raise SystemExit(f"FAIL: unsafe or duplicate manifest path: {relative}")
        target = folder.joinpath(*path.parts)
        if not target.is_file() or sha(target.read_bytes()) != digest:
            raise SystemExit(f"FAIL: missing or mismatched file: {relative}")
        expected[relative] = digest
    actual = {
        p.relative_to(folder).as_posix()
        for p in folder.rglob("*")
        if p.is_file() and p not in (manifest_path, manifest_path.with_suffix(manifest_path.suffix + ".sha256"))
    }
    if actual != set(expected):
        raise SystemExit(f"FAIL: manifest file set differs; missing={sorted(actual-set(expected))}; stale={sorted(set(expected)-actual)}")
    return set(expected)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", type=Path, required=True)
    args = parser.parse_args()
    folder = Path(__file__).resolve().parent
    manifest = folder / "SHA256SUMS.txt"
    sidecar = folder / "SHA256SUMS.txt.sha256"
    expected_manifest_sha = sidecar.read_text(encoding="ascii").split()[0]
    if sha(manifest.read_bytes()) != expected_manifest_sha:
        raise SystemExit("FAIL: evidence-folder manifest sidecar")
    names = verify_manifest(folder, manifest)

    archive = folder / ZIP_NAME
    archive_sidecar = archive.with_suffix(archive.suffix + ".sha256")
    if sha(archive.read_bytes()) != ZIP_SHA256 or archive_sidecar.read_text(encoding="ascii").split()[0] != ZIP_SHA256:
        raise SystemExit("FAIL: addendum transfer ZIP hash/sidecar")
    with zipfile.ZipFile(archive) as zf:
        if zf.testzip() is not None:
            raise SystemExit("FAIL: addendum ZIP CRC")
        inner = zf.read("SHA256SUMS.txt")
        if sha(inner) != INNER_MANIFEST_SHA256:
            raise SystemExit("FAIL: addendum payload manifest digest")
        for line in inner.decode("ascii").splitlines():
            digest, name = line.split("  ", 1)
            if sha(zf.read(name)) != digest:
                raise SystemExit(f"FAIL: addendum payload hash: {name}")
        source = zf.read("ProductionProviderRegistrationTest-d882912a.kt")
        if sha(source) != SOURCE_SHA256:
            raise SystemExit("FAIL: candidate source snapshot hash")

    verifier = folder / "verify_clean_compile.py"
    log = folder / "compile-clean-exact-d882912a-success.txt"
    subprocess.check_call([sys.executable, str(verifier), "--repository", str(args.repository.resolve()), "--log", str(log)])
    print(f"PASS: evidence-folder manifest, {len(names)} files")
    print("PASS: addendum ZIP SHA-256, CRC and eight payloads")
    print("PASS: exact candidate compile and source binding")


if __name__ == "__main__":
    main()
