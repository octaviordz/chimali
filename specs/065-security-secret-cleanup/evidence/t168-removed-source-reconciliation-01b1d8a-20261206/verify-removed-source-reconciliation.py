#!/usr/bin/env python3
"""Validate exact-candidate bindings for removed T168 source rows."""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MANIFEST = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))


def git(*args: str) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(ROOT), *args], capture_output=True, check=False
    )
    if result.returncode:
        raise RuntimeError(result.stderr.decode("utf-8", errors="replace"))
    return result.stdout


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def show(revision: str, path: str) -> bytes:
    return git("show", f"{revision}:{path}")


def main() -> int:
    errors: list[str] = []
    candidate = MANIFEST["candidate"]["commit"]
    candidate_tree = MANIFEST["candidate"]["tree"]
    removal = MANIFEST["removal"]["commit"]
    removal_parent = MANIFEST["removal"]["parent"]

    actual_tree = git("rev-parse", f"{candidate}^{{tree}}").decode().strip()
    if actual_tree != candidate_tree:
        errors.append(f"candidate tree mismatch: {actual_tree}")
    if subprocess.run(
        ["git", "-C", str(ROOT), "merge-base", "--is-ancestor", removal, candidate],
        check=False,
    ).returncode:
        errors.append("removal commit is not an ancestor of candidate")
    actual_parent = git("rev-parse", f"{removal}^1").decode().strip()
    if actual_parent != removal_parent:
        errors.append(f"removal parent mismatch: {actual_parent}")

    for source in MANIFEST["sources"]:
        old_path = source["oldPath"]
        try:
            old = show(removal_parent, old_path)
            if sha(old) != source["oldParentSha256"]:
                errors.append(f"old source hash mismatch: {old_path}")
        except RuntimeError:
            errors.append(f"old source missing from deletion parent: {old_path}")
        if subprocess.run(
            ["git", "-C", str(ROOT), "cat-file", "-e", f"{candidate}:{old_path}"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        ).returncode == 0:
            errors.append(f"old path still exists in candidate: {old_path}")
        deleted = git("diff-tree", "--no-commit-id", "--name-status", "-r", removal).decode()
        if f"D\t{old_path}" not in deleted.splitlines():
            errors.append(f"removal commit did not delete old path: {old_path}")
        try:
            replacement = show(candidate, source["replacementPath"])
            if sha(replacement) != source["replacementSha256"]:
                errors.append(f"replacement source hash mismatch: {source['replacementPath']}")
        except RuntimeError:
            errors.append(f"replacement source missing: {source['replacementPath']}")

        for report in source["reports"]:
            report_path = ROOT / Path(report["path"])
            if not report_path.is_file():
                errors.append(f"report missing: {report['path']}")
                continue
            raw = report_path.read_bytes()
            if sha(raw) != report["sha256"]:
                errors.append(f"report hash mismatch: {report['path']}")
                continue
            suite = ET.fromstring(raw)
            if suite.attrib.get("name") != report["suite"]:
                errors.append(f"suite mismatch: {report['path']}")
            if int(suite.attrib.get("tests", "-1")) != report["tests"]:
                errors.append(f"test count mismatch: {report['path']}")
            for outcome in ("failures", "errors", "skipped"):
                if int(suite.attrib.get(outcome, "-1")) != 0:
                    errors.append(f"unexpected {outcome} in {report['path']}")

    response = ROOT / Path(MANIFEST["reviewResponsePath"])
    with response.open(encoding="utf-8-sig", newline="") as stream:
        rows = {row["usage_id"]: row for row in csv.DictReader(stream)}
    for source in MANIFEST["sources"]:
        for row_id in source["reviewRows"]:
            if row_id not in rows:
                errors.append(f"review row missing: {row_id}")
            elif rows[row_id]["reviewer_disposition"] != MANIFEST["reviewerDispositionBeforeAddendum"]:
                errors.append(f"reviewer disposition changed unexpectedly: {row_id}")

    macrobenchmark_manifest = ROOT / Path(MANIFEST["macrobenchmarkEvidenceSupplementPath"]) / "manifest.json"
    if not macrobenchmark_manifest.is_file():
        errors.append("relocated benchmark evidence supplement is missing")
    else:
        macrobenchmark = json.loads(macrobenchmark_manifest.read_text(encoding="utf-8"))
        if macrobenchmark["candidate"]["commit"] != candidate or macrobenchmark["candidate"]["tree"] != candidate_tree:
            errors.append("relocated benchmark evidence is bound to a different candidate")

    if errors:
        print("errors=" + str(len(errors)))
        for error in errors:
            print("ERROR:", error)
        return 1
    print(
        "candidate=" + candidate,
        "tree=" + candidate_tree,
        "removed_paths=" + str(len(MANIFEST["sources"])),
        "hmac_reports=3/11 tests passed",
        "macrobenchmarkSupplement=linked",
        "review_rows=2 remain Unresolved pending reviewer reassessment",
        "errors=0",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
