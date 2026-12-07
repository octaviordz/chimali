#!/usr/bin/env python3
"""Refresh or verify candidate-bound report mappings in the T168 review template."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

PACKET = pathlib.Path(__file__).resolve().parent
REPO = PACKET.parents[3]
COMMIT = "a06cf6400fae57c991cbf2a4be97ded66fce269f"
TREE = "aeed8e59a53375f9da513773564584bb4ac2cd26"
RUN_ID = "4fb9a9c4-3022-42bf-a643-c39ee818afc4"
TEMPLATE = PACKET / "t168-independent-review-response-template.csv"
INVENTORY = PACKET / "t168-candidate-source-inventory-a06cf640.json"
MANIFEST = PACKET / "candidate-run" / "manifest.json"
AUDIT = PACKET / "candidate-review-report-mapping-refresh.json"
REVIEW_FIELDS = (
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_disposition",
    "reviewer_rationale",
)
DELIMITER = " | "
SUITE_RENAMES = {
    "com.chimali.fido2.data.crypto.HmacSecretProcessorZeroingTest":
    "com.chimali.fido2.data.crypto.CredentialBoundHmacDeriverZeroingTest",
}
SOURCE_RENAMES = {
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessorZeroingTest.kt":
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/CredentialBoundHmacDeriverZeroingTest.kt",
}
SUPPLEMENTAL_ROWS = {
    "U-APP-DIAGNOSTIC-VAULT-R8-001": (
        "clipboard-di-api29-api35-20261207/clipboard-di-api29-mia2.xml",
        "clipboard-di-api29-api35-20261207/clipboard-di-api35-atd.xml",
    ),
}


def digest(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def split_values(value: str | None) -> list[str]:
    if not value:
        return []
    return [part.strip() for part in re.split(r"\s+\|\s+|\s*;\s*", value) if part.strip()]


def xml_testcases(path: pathlib.Path, suite_name: str) -> list[tuple[str, str]]:
    root = ET.parse(path).getroot()
    matches = [node for node in root.iter("testsuite") if node.get("name") == suite_name]
    if not matches and root.tag == "testsuite" and root.get("name") == suite_name:
        matches = [root]
    if not matches:
        raise ValueError(f"report does not contain suite {suite_name}: {path}")
    cases: list[tuple[str, str]] = []
    for suite in matches:
        for case in suite.findall("testcase"):
            classname = case.get("classname") or suite_name
            cases.append((classname, case.get("name", "")))
    return cases


def expected_mapping(row: dict[str, str], suites: dict[str, dict], artifacts: dict[str, str]) -> dict[str, str]:
    original_names = split_values(row.get("matching_suite_names"))
    suite_names = [SUITE_RENAMES.get(name, name) for name in original_names]
    report_entries: list[tuple[str, str, str]] = []
    methods: list[str] = []

    if row["usage_id"] in SUPPLEMENTAL_ROWS:
        if suite_names != ["com.chimali.di.VaultPasskeyWiringTest"]:
            raise ValueError(f"unexpected DI suite identity in row {row['usage_id']}")
        for relative in SUPPLEMENTAL_ROWS[row["usage_id"]]:
            path = PACKET / relative
            if not path.is_file():
                raise ValueError(f"missing candidate-bound supplemental report: {relative}")
            report_entries.append((relative, digest(path), relative))
            methods.extend(f"{classname}#{name}()" for classname, name in xml_testcases(path, suite_names[0]))
    else:
        for suite_name in suite_names:
            suite = suites.get(suite_name)
            if suite is None:
                raise ValueError(f"suite is not present in the exact candidate capture: {row['usage_id']} / {suite_name}")
            relative_capture_path = suite.get("suite_identity", "").split("|", 1)[0]
            artifact_path = f"reports/tests/{relative_capture_path}"
            expected_hash = artifacts.get(artifact_path)
            path = PACKET / "candidate-run" / artifact_path
            if not expected_hash or not path.is_file() or digest(path) != expected_hash:
                raise ValueError(f"exact candidate report is missing or mismatched: {artifact_path}")
            report_entries.append((artifact_path, expected_hash, artifact_path))
            methods.extend(f"{classname}#{name}()" for classname, name in xml_testcases(path, suite_name))

    suite_names = list(dict.fromkeys(suite_names))
    source_paths = [SOURCE_RENAMES.get(path, path) for path in split_values(row.get("matching_test_source_paths"))]
    source_entries: list[tuple[str, str]] = []
    for path in source_paths:
        result = subprocess.run(
            ["git", "-C", str(REPO), "show", f"{COMMIT}:{path}"],
            check=False,
            capture_output=True,
        )
        if result.returncode != 0:
            raise ValueError(f"candidate test source is missing from the exact candidate: {row['usage_id']} / {path}")
        source_entries.append((path, hashlib.sha256(result.stdout).hexdigest()))
    source_entries = list(dict.fromkeys(source_entries))
    if not source_entries:
        raise ValueError(f"suite mapping has no exact-candidate test source: {row['usage_id']}")
    report_entries = list(dict.fromkeys((path, report_hash, path) for path, report_hash, _ in report_entries))
    methods = list(dict.fromkeys(methods))
    return {
        "matching_suite_count": str(len(suite_names)),
        "matching_suite_names": DELIMITER.join(suite_names),
        "matching_test_method_count": str(len(methods)),
        "matching_test_method_names": DELIMITER.join(methods),
        "matching_test_source_paths": DELIMITER.join(path for path, _ in source_entries),
        "matching_test_source_path_sha256": DELIMITER.join(f"{path}={source_hash}" for path, source_hash in source_entries),
        "matching_report_paths": DELIMITER.join(path for path, _, _ in report_entries),
        "matching_report_sha256": DELIMITER.join(report_hash for _, report_hash, _ in report_entries),
    }


def load_context() -> tuple[list[dict[str, str]], list[str], dict[str, dict], dict[str, str]]:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("run_id") != RUN_ID or manifest.get("git", {}).get("source_commit") != COMMIT:
        raise ValueError("capture manifest does not match the sealed a06 candidate and run")
    suites: dict[str, dict] = {}
    for suite in manifest.get("suites", []):
        if suite["suite_name"] in suites:
            raise ValueError(f"duplicate suite name in candidate manifest: {suite['suite_name']}")
        suites[suite["suite_name"]] = suite
    artifacts = {item["path"]: item["sha256"] for item in manifest.get("artifacts", [])}
    with TEMPLATE.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        rows = list(reader)
        fields = list(reader.fieldnames or [])
    return rows, fields, suites, artifacts


def compute(rows: list[dict[str, str]], suites: dict[str, dict], artifacts: dict[str, str]) -> tuple[dict[str, dict[str, str]], dict[str, dict[str, str]]]:
    expected: dict[str, dict[str, str]] = {}
    previous: dict[str, dict[str, str]] = {}
    fields = (
        "matching_suite_count", "matching_suite_names", "matching_test_method_count",
        "matching_test_method_names", "matching_test_source_paths",
        "matching_test_source_path_sha256", "matching_report_paths", "matching_report_sha256",
    )
    for row in rows:
        if any((row.get(field) or "").strip() for field in REVIEW_FIELDS):
            raise ValueError(f"reviewer-owned fields must remain blank while refreshing: {row['usage_id']}")
        old_names = split_values(row.get("matching_suite_names"))
        if not old_names:
            if row.get("matching_suite_count", "0") not in ("", "0"):
                raise ValueError(f"suite count without a suite mapping: {row['usage_id']}")
            continue
        mapped_row = dict(row)
        if row["usage_id"] in SUPPLEMENTAL_ROWS:
            # These two reports are candidate-bound API 29/API 35 runs; the
            # optional capture-time device report is not a retained artifact.
            mapped_row["matching_suite_names"] = DELIMITER.join(SUITE_RENAMES.get(n, n) for n in old_names)
        expected_values = expected_mapping(mapped_row, suites, artifacts)
        expected[row["usage_id"]] = expected_values
        previous[row["usage_id"]] = {field: row.get(field, "") for field in fields}
    return expected, previous


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true", help="rewrite only candidate-owned report mapping columns")
    args = parser.parse_args()
    try:
        rows, fields, suites, artifacts = load_context()
        expected, previous = compute(rows, suites, artifacts)
        errors: list[str] = []
        if args.refresh:
            for row in rows:
                mapping = expected.get(row["usage_id"])
                if mapping:
                    row.update(mapping)
            with TEMPLATE.open("w", encoding="utf-8-sig", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)
            AUDIT.write_text(json.dumps({
                "schema": "chimali.t168.review-report-mapping-refresh.v1",
                "candidate_commit": COMMIT,
                "candidate_tree": TREE,
                "capture_run_id": RUN_ID,
                "mapped_rows": len(expected),
                "reviewer_fields_changed": 0,
                "candidate_suite_renames": SUITE_RENAMES,
                "supplemental_report_rows": list(SUPPLEMENTAL_ROWS),
                "previous_mappings": previous,
                "current_mappings": expected,
            }, indent=2) + "\n", encoding="utf-8")
        else:
            if not AUDIT.is_file():
                errors.append("report mapping refresh audit is missing")
            for row in rows:
                expected_values = expected.get(row["usage_id"])
                if expected_values and any(row.get(k, "") != v for k, v in expected_values.items()):
                    errors.append(f"candidate report mapping is stale: {row['usage_id']}")
            if AUDIT.is_file():
                audit = json.loads(AUDIT.read_text(encoding="utf-8"))
                if (audit.get("candidate_commit") != COMMIT or audit.get("candidate_tree") != TREE or
                        audit.get("capture_run_id") != RUN_ID or audit.get("reviewer_fields_changed") != 0 or
                        audit.get("mapped_rows") != len(expected)):
                    errors.append("report mapping refresh audit identity or totals mismatch")
                if audit.get("current_mappings") != expected:
                    errors.append("report mapping audit does not match the current template")
        if errors:
            for error in errors:
                print(error, file=sys.stderr)
            return 1
        print(f"PASS: exact candidate {COMMIT[:8]}, run {RUN_ID[:8]}, {len(expected)} rows mapped to current reports; reviewer fields unchanged")
        return 0
    except Exception as exc:  # fail closed for a reviewer packet integrity check
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
