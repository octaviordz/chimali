#!/usr/bin/env python3
"""Link historical evidence-ID suite names to reports in the frozen candidate run.

The links are navigation evidence only. A name match does not establish that
the test assertion is adequate for the associated security usage.
"""

import argparse
import csv
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET


REVIEWER_FIELDS = (
    "reviewer_assertion_adequacy",
    "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence",
    "reviewer_disposition",
    "reviewer_rationale",
)
LINK_FIELDS = (
    "matching_suite_count",
    "matching_suite_names",
    "matching_test_method_count",
    "matching_test_method_names",
    "matching_test_source_paths",
    "matching_test_source_path_sha256",
    "matching_report_paths",
    "matching_report_sha256",
)


def git(repo: pathlib.Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), *args])


def read_candidate_sources(repo: pathlib.Path, revision: str) -> dict[str, list[tuple[str, str]]]:
    tree = git(repo, "ls-tree", "-r", "-z", revision)
    blobs: list[tuple[str, str, str]] = []
    for record in tree.split(b"\0"):
        if not record:
            continue
        metadata, raw_path = record.split(b"\t", 1)
        mode, object_type, object_id = metadata.decode("ascii").split(" ")
        path = raw_path.decode("utf-8")
        if object_type != "blob" or pathlib.PurePosixPath(path).suffix.lower() not in {".kt", ".java"}:
            continue
        if not re.search(r"(?i)(?:^|/)src/[^/]*test[^/]*/", path):
            continue
        base = pathlib.PurePosixPath(path).stem
        blobs.append((path, base, object_id))

    if not blobs:
        return {}
    batch = subprocess.check_output(
        ["git", "-C", str(repo), "cat-file", "--batch"],
        input=("\n".join(sorted({object_id for _, _, object_id in blobs})) + "\n").encode("ascii"),
    )
    content_by_oid: dict[str, bytes] = {}
    offset = 0
    for object_id in sorted({oid for _, _, oid in blobs}):
        header_end = batch.find(b"\n", offset)
        if header_end < 0:
            raise ValueError("incomplete git cat-file batch header")
        header = batch[offset:header_end].decode("ascii").split(" ")
        if len(header) != 3 or header[0] != object_id or header[1] != "blob":
            raise ValueError(f"unexpected git cat-file batch response for {object_id}")
        size = int(header[2])
        start = header_end + 1
        end = start + size
        if end >= len(batch) or batch[end:end + 1] != b"\n":
            raise ValueError(f"incomplete git cat-file blob for {object_id}")
        content_by_oid[object_id] = batch[start:end]
        offset = end + 1

    candidates: dict[str, list[tuple[str, str]]] = {}
    for path, base, object_id in blobs:
        data = content_by_oid[object_id]
        package = re.search(rb"(?m)^\s*package\s+([A-Za-z0-9_.]+)", data)
        if package:
            candidates.setdefault(base, []).append(
                (path, hashlib.sha256(data).hexdigest())
            )
    return candidates


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("candidate_dir", type=pathlib.Path)
    parser.add_argument("run_bundle", type=pathlib.Path)
    args = parser.parse_args()
    folder = args.candidate_dir.resolve(strict=True)
    bundle = args.run_bundle.resolve(strict=True)
    repo = folder.parents[3]
    summary_path = folder / "crosswalk-summary.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    revision = str(summary["candidate_commit"])
    tree = str(summary["candidate_tree"])
    actual_tree = git(repo, "rev-parse", f"{revision}^{{tree}}").decode().strip()
    if actual_tree != tree:
        raise ValueError("Candidate tree does not match the refreshed crosswalk summary")

    manifest = json.loads((bundle / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("purpose") != "Candidate" or manifest.get("git", {}).get("source_commit") != revision:
        raise ValueError("Report bundle is not bound to the candidate commit")
    if manifest.get("git", {}).get("source_tree") != tree:
        raise ValueError("Report bundle is not bound to the candidate tree")

    report_catalog: dict[str, dict[str, str]] = {}
    suites: dict[str, dict[str, set[str]]] = {}
    run_id = str(manifest["run_id"])
    for artifact in manifest.get("artifacts", []):
        relative = pathlib.PurePosixPath(str(artifact.get("path", "")))
        if relative.suffix.lower() != ".xml" or "reports/tests/" not in relative.as_posix():
            continue
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError(f"Unsafe test report path: {relative}")
        report = bundle.joinpath(*relative.parts).resolve(strict=True)
        if not report.is_relative_to(bundle):
            raise ValueError(f"Test report escaped run bundle: {relative}")
        digest = hashlib.sha256(report.read_bytes()).hexdigest()
        if digest != str(artifact.get("sha256", "")):
            raise ValueError(f"Test report hash mismatch: {relative}")
        report_path = f"candidate-run/{run_id}/{relative.as_posix()}"
        report_catalog[report_path] = {"sha256": digest, "bundle_path": relative.as_posix()}
        root = ET.parse(report).getroot()
        for suite in (node for node in root.iter() if node.tag.rsplit("}", 1)[-1] == "testsuite"):
            name = suite.attrib.get("name", "")
            if not name:
                raise ValueError(f"Test suite without a name in {relative}")
            entry = suites.setdefault(
                name,
                {"methods": set(), "reports": set(), "test_count": 0, "failures": 0, "errors": 0, "skipped": 0},
            )
            entry["reports"].add(report_path)
            entry["test_count"] += int(suite.attrib.get("tests", "0"))
            entry["failures"] += int(suite.attrib.get("failures", "0"))
            entry["errors"] += int(suite.attrib.get("errors", "0"))
            entry["skipped"] += int(suite.attrib.get("skipped", "0"))
            entry["methods"].update(
                f"{name}#{test.attrib['name']}"
                for test in suite
                if test.tag.rsplit("}", 1)[-1] == "testcase" and test.attrib.get("name")
            )

    source_by_name = read_candidate_sources(repo, revision)
    for suite_name in suites:
        parts = suite_name.split(".")
        simple_name = parts[-1]
        expected_package = ".".join(parts[:-1])
        suite_sources = {
            path: digest
            for path, digest in source_by_name.get(simple_name, [])
            if re.search(
                rb"(?m)^\s*package\s+" + re.escape(expected_package.encode("ascii")) + rb"\b",
                git(repo, "show", f"{revision}:{path}"),
            )
        }
        suites[suite_name]["sources"] = suite_sources

    suite_index_fields = [
        "suite_name",
        "tests",
        "failures",
        "errors",
        "skipped",
        "test_methods",
        "test_source_paths",
        "test_source_path_sha256",
        "report_paths",
        "report_sha256",
    ]
    suite_index_rows = []
    for suite_name, data in sorted(suites.items()):
        report_pairs = sorted((path, report_catalog[path]["sha256"]) for path in data["reports"])
        source_pairs = sorted(f"{path}={digest}" for path, digest in data.get("sources", {}).items())
        suite_index_rows.append(
            {
                "suite_name": suite_name,
                "tests": data["test_count"],
                "failures": data["failures"],
                "errors": data["errors"],
                "skipped": data["skipped"],
                "test_methods": " | ".join(sorted(data["methods"])),
                "test_source_paths": " | ".join(pair.rsplit("=", 1)[0] for pair in source_pairs),
                "test_source_path_sha256": " | ".join(source_pairs),
                "report_paths": " | ".join(path for path, _ in report_pairs),
                "report_sha256": " | ".join(digest for _, digest in report_pairs),
            }
        )
    with (folder / "candidate-test-suite-index.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=suite_index_fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(suite_index_rows)

    csv_path = folder / "t168-independent-review-response-template.csv"
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        rows = list(reader)
        fields = list(reader.fieldnames or [])
    if len(rows) != 347:
        raise ValueError(f"Expected 347 reviewer rows, found {len(rows)}")
    for field in LINK_FIELDS:
        if field not in fields:
            raise ValueError(f"Response template lacks expected mapping field: {field}")
    for row in rows:
        if any((row.get(field) or "").strip() for field in REVIEWER_FIELDS):
            raise ValueError(f"Refusing to alter reviewer-entered data for {row.get('usage_id')}")
        references = [item.strip() for item in row.get("canonical_evidence_ids", "").split(";") if item.strip()]
        matched_suites = {}
        matched_tokens = set()
        for suite_name, data in suites.items():
            simple_name = suite_name.split(".")[-1]
            pattern = re.compile(
                r"(?i)(?<![A-Za-z0-9_])" + re.escape(simple_name) + r"(?:Test|Tests)?(?![A-Za-z0-9_])"
            )
            tokens = [reference for reference in references if pattern.search(reference)]
            if tokens:
                matched_suites[suite_name] = data
                matched_tokens.update(tokens)

        methods = sorted({method for data in matched_suites.values() for method in data["methods"]})
        source_pairs = sorted(
            {
                f"{path}={digest}"
                for data in matched_suites.values()
                for path, digest in data.get("sources", {}).items()
            }
        )
        report_pairs = sorted(
            {
                (path, report_catalog[path]["sha256"])
                for data in matched_suites.values()
                for path in data["reports"]
            }
        )
        row["matching_suite_count"] = str(len(matched_suites))
        row["matching_suite_names"] = " | ".join(sorted(matched_suites))
        row["matching_test_method_count"] = str(len(methods))
        row["matching_test_method_names"] = " | ".join(methods)
        row["matching_test_source_paths"] = " | ".join(path for path, _ in (pair.split("=", 1) for pair in source_pairs))
        row["matching_test_source_path_sha256"] = " | ".join(source_pairs)
        row["matching_report_paths"] = " | ".join(path for path, _ in report_pairs)
        row["matching_report_sha256"] = " | ".join(digest for _, digest in report_pairs)
        row["matching_evidence_id_name_tokens"] = " | ".join(sorted(matched_tokens))
        row["mapped_report_tests"] = str(sum(data["test_count"] for data in matched_suites.values()))

    for new_field in ("matching_evidence_id_name_tokens", "mapped_report_tests"):
        if new_field not in fields:
            fields.append(new_field)
    with csv_path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    mapped_rows = [row for row in rows if int(row["matching_suite_count"] or "0") > 0]
    result = {
        "candidate_commit": revision,
        "candidate_tree": tree,
        "run_id": run_id,
        "report_artifacts": len(report_catalog),
        "unique_test_suites": len(suites),
        "review_rows": len(rows),
        "rows_with_evidence_id_suite_name_match": len(mapped_rows),
        "rows_without_name_match": len(rows) - len(mapped_rows),
        "suite_links": sum(int(row["matching_suite_count"] or "0") for row in rows),
        "suite_index_rows": len(suite_index_rows),
        "suite_index_source_mapped_suites": sum(bool(row["test_source_path_sha256"]) for row in suite_index_rows),
        "unique_candidate_test_sources": len({pair.split("=", 1)[0] for row in rows for pair in row["matching_test_source_path_sha256"].split(" | ") if pair}),
        "rows_with_candidate_test_source_hashes": sum(bool(row["matching_test_source_path_sha256"]) for row in rows),
        "mapping_method": "Exact suite simple-name token match within the row's historical evidence_ids; navigation evidence only, not assertion adequacy.",
        "reviewer_fields_changed": False,
    }
    (folder / "candidate-report-crosswalk-summary.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:  # command-line diagnostics
        print(f"candidate report-link reconciliation failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
