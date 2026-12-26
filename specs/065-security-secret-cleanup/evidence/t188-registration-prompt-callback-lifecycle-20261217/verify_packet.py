#!/usr/bin/env python3
"""Verify the T241 review packet against its sealed candidate Git objects."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path


def git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True, type=Path)
    parser.add_argument("--archive", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    repo = args.repository.resolve()
    manifest = root / "SHA256SUMS.txt"
    expected: dict[str, str] = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, rel = line.split("  ", 1)
        expected[rel.replace("\\", "/")] = digest
    actual = {
        p.relative_to(root).as_posix()
        for p in root.rglob("*")
        if p.is_file() and p != manifest
    }
    if set(expected) != actual:
        raise SystemExit(f"manifest file set mismatch: missing={sorted(actual-set(expected))}, extra={sorted(set(expected)-actual)}")
    for rel, digest in expected.items():
        actual_digest = hashlib.sha256((root / rel).read_bytes()).hexdigest()
        if actual_digest != digest:
            raise SystemExit(f"SHA-256 mismatch: {rel}")

    binding = json.loads((root / "candidate-source-manifest.json").read_text(encoding="utf-8-sig"))
    commit = binding["candidate_commit"]
    if git(repo, "rev-parse", commit) != commit:
        raise SystemExit("candidate commit does not resolve exactly")
    tree = git(repo, "rev-parse", f"{commit}^{{tree}}")
    parent = git(repo, "rev-parse", f"{commit}^")
    if tree != binding["candidate_tree"] or parent != binding["parent_commit"]:
        raise SystemExit("candidate tree or parent mismatch")
    for source in binding["sources"]:
        repo_bytes = subprocess.check_output(["git", "-C", str(repo), "show", f"{commit}:{source['repository_path']}"])
        snapshot = (root / source["snapshot_path"]).read_bytes()
        blob = subprocess.check_output(["git", "-C", str(repo), "hash-object", "--stdin"], input=repo_bytes, text=False).decode().strip()
        if repo_bytes != snapshot or blob != source["git_blob_sha1"]:
            raise SystemExit(f"candidate source mismatch: {source['repository_path']}")
    compile_log = (root / "compile-device-test.log").read_text(encoding="utf-8", errors="replace")
    if "BUILD SUCCESSFUL" not in compile_log or ":feature:fido2:compileAndroidDeviceTest" not in compile_log:
        raise SystemExit("focused device-test compile evidence is missing or unsuccessful")
    if args.archive:
        with zipfile.ZipFile(args.archive) as zf:
            bad = zf.testzip()
            if bad:
                raise SystemExit(f"ZIP CRC failure at {bad}")
    print(json.dumps({"PASS": True, "files": len(expected), "candidate": commit, "tree": tree, "sources": len(binding["sources"]), "compile": "passed", "device_test": "not run"}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
