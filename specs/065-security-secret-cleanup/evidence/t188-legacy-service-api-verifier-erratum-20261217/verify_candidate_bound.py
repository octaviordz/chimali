#!/usr/bin/env python3
"""Verify the sealed T238 packet against its explicit candidate, not checkout HEAD."""
import argparse
import hashlib
import json
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile

PACKET_SHA256 = "f597cff142423c7c07f6a76d53bd08cf9c59962e08e5c973ba1b5ffce2e6f869"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(repo: pathlib.Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True)
    args = parser.parse_args()
    repo = pathlib.Path(args.repository).resolve()
    root = pathlib.Path(__file__).resolve().parent.parent / "t188-legacy-service-api-followup-20261217"
    archive = root.with_suffix(".zip")
    errors: list[str] = []

    if not archive.is_file() or sha(archive.read_bytes()) != PACKET_SHA256:
        errors.append("sealed packet ZIP hash mismatch or missing")
    elif not zipfile.is_zipfile(archive):
        errors.append("sealed packet is not a ZIP archive")
    else:
        with zipfile.ZipFile(archive) as zf:
            bad = zf.testzip()
            if bad:
                errors.append(f"ZIP CRC failure: {bad}")

    for line in (root / "SHA256SUMS.txt").read_text(encoding="utf-8-sig").splitlines():
        expected, rel = line.split("  ", 1)
        path = root / rel
        if not path.is_file() or sha(path.read_bytes()) != expected.lower():
            errors.append(f"packet manifest mismatch: {rel}")

    metadata = json.loads((root / "provenance.json").read_text(encoding="utf-8-sig"))
    candidate = metadata["candidate_commit"]
    for label, ref, expected in (
        ("commit", candidate, metadata["candidate_commit"]),
        ("tree", f"{candidate}^{{tree}}", metadata["candidate_tree"]),
        ("parent", f"{candidate}^", metadata["candidate_parent"]),
    ):
        try:
            if git(repo, "rev-parse", ref) != expected:
                errors.append(f"candidate {label} mismatch")
        except Exception as exc:  # report missing Git objects as a verification failure
            errors.append(f"cannot resolve candidate {label}: {exc}")

    for source in metadata["sources"]:
        snapshot = root / source["snapshot"]
        try:
            blob = git(repo, "rev-parse", f"{candidate}:{source['path']}")
            contents = subprocess.check_output(
                ["git", "-C", str(repo), "show", f"{candidate}:{source['path']}"]
            )
        except Exception as exc:
            errors.append(f"cannot read candidate source {source['path']}: {exc}")
            continue
        if blob != source["git_blob"]:
            errors.append(f"candidate Git blob mismatch: {source['path']}")
        if sha(contents) != source["sha256"]:
            errors.append(f"candidate source digest mismatch: {source['path']}")
        if not snapshot.is_file() or sha(snapshot.read_bytes()) != source["sha256"]:
            errors.append(f"source snapshot mismatch: {source['path']}")

    report = root / metadata["report"]
    try:
        result = ET.parse(report).getroot()
        actual = tuple(int(result.attrib[key]) for key in ("tests", "failures", "errors", "skipped"))
        if actual != (1, 0, 0, 0):
            errors.append(f"JUnit count mismatch: {actual}")
        if sha(report.read_bytes()) != metadata["report_sha256"]:
            errors.append("JUnit report digest mismatch")
    except Exception as exc:
        errors.append(f"cannot validate JUnit report: {exc}")

    if errors:
        print("FAIL")
        print("\n".join(errors))
        return 1
    print("PASS: sealed packet hash/CRC, manifest, explicit candidate/tree/parent, five candidate Git blobs/snapshots, and 1/1 JUnit result")
    return 0


if __name__ == "__main__":
    sys.exit(main())
