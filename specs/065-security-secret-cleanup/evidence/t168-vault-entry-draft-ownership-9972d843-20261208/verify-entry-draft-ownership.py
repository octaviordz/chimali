#!/usr/bin/env python3
"""Verify the candidate-bound typed vault draft ownership supplement."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
CANDIDATE = "9972d843a02d1f924519e8c8f5875feb67ea22d6"
TREE = "e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b"


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    metadata = json.loads((HERE / "run.json").read_text(encoding="utf-8"))
    assert git("rev-parse", f"{CANDIDATE}^{{tree}}") == TREE
    assert metadata["candidate"] == {"commit": CANDIDATE, "tree": TREE}
    assert git("merge-base", "--is-ancestor", CANDIDATE, metadata["execution"]["commit"]) == ""
    changed = git("diff", "--name-only", f"{CANDIDATE}..{metadata['execution']['commit']}", "--", "feature/vault")
    assert not changed, f"feature/vault changed after candidate: {changed}"

    for binding in metadata["sourceBindings"]:
        actual = git("rev-parse", f"{CANDIDATE}:{binding['path']}")
        assert actual == binding["gitBlob"], f"source binding mismatch: {binding['path']}"

    report = HERE / metadata["execution"]["report"]["path"]
    assert sha(report) == metadata["execution"]["report"]["sha256"]
    suite = ET.parse(report).getroot()
    assert suite.attrib["name"] == "com.chimali.feature.vault.ui.MutableDraftFieldTest"
    assert suite.attrib["tests"] == "4"
    assert suite.attrib["failures"] == suite.attrib["errors"] == suite.attrib["skipped"] == "0"
    assert any(
        case.attrib.get("name") == "typedDraftsOwnAllMainFieldsAndRedactDiagnostics"
        for case in suite.findall("testcase")
    )

    sums = HERE / "SHA256SUMS.txt"
    for line in sums.read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        assert sha(HERE / name) == expected, f"checksum mismatch: {name}"
    print("T168 vault entry draft ownership supplement verified: candidate/tree/source bindings, 4/4 report, and checksums pass.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, KeyError, OSError, subprocess.CalledProcessError, ET.ParseError) as error:
        print(f"verification failed: {error}", file=sys.stderr)
        raise SystemExit(1)
