#!/usr/bin/env python3
"""Verify candidate identity, reviewer blankness, and report-link integrity."""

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


def git_blob_hashes(repo: pathlib.Path, revision: str, paths: set[str]) -> dict[str, str | None]:
    """Read selected candidate blobs through one Git process, preserving missing-path state."""
    tree_data = subprocess.check_output(
        ["git", "-C", str(repo), "ls-tree", "-r", "-z", revision]
    )
    object_ids: dict[str, str] = {}
    for record in tree_data.split(b"\0"):
        if not record:
            continue
        metadata, raw_path = record.split(b"\t", 1)
        _, object_type, object_id = metadata.decode("ascii").split(" ")
        if object_type == "blob":
            object_ids[raw_path.decode("utf-8")] = object_id
    result: dict[str, str | None] = {path: None for path in paths}
    selected = sorted({object_ids[path] for path in paths if path in object_ids})
    if not selected:
        return result
    batch = subprocess.check_output(
        ["git", "-C", str(repo), "cat-file", "--batch"],
        input=("\n".join(selected) + "\n").encode("ascii"),
    )
    offset = 0
    digest_by_oid: dict[str, str] = {}
    for requested_oid in selected:
        header_end = batch.find(b"\n", offset)
        if header_end < 0:
            raise ValueError("incomplete git cat-file batch header")
        header = batch[offset:header_end].decode("ascii").split(" ")
        if len(header) != 3 or header[1] != "blob" or header[0] != requested_oid:
            raise ValueError(f"unexpected git cat-file response for {requested_oid}")
        size = int(header[2])
        content_start = header_end + 1
        content_end = content_start + size
        if content_end >= len(batch) or batch[content_end:content_end + 1] != b"\n":
            raise ValueError(f"incomplete git cat-file blob for {requested_oid}")
        digest_by_oid[requested_oid] = hashlib.sha256(batch[content_start:content_end]).hexdigest()
        offset = content_end + 1
    for path in paths:
        if path in object_ids:
            result[path] = digest_by_oid[object_ids[path]]
    return result


def candidate_test_sources(
    repo: pathlib.Path, revision: str, suite_names: set[str]
) -> dict[str, dict[str, str]]:
    """Independently map XML suite package/class names to candidate test-source blobs."""
    suite_keys: dict[tuple[str, str], list[str]] = {}
    for suite_name in suite_names:
        package, separator, simple_name = suite_name.rpartition(".")
        if separator:
            suite_keys.setdefault((package, simple_name), []).append(suite_name)
    if not suite_keys:
        return {}

    records: list[tuple[str, str, str]] = []
    for record in subprocess.check_output(
        ["git", "-C", str(repo), "ls-tree", "-r", "-z", revision]
    ).split(b"\0"):
        if not record:
            continue
        metadata, raw_path = record.split(b"\t", 1)
        _, object_type, object_id = metadata.decode("ascii").split(" ")
        if object_type != "blob":
            continue
        path = raw_path.decode("utf-8")
        source = pathlib.PurePosixPath(path)
        if source.suffix.lower() not in {".kt", ".java"}:
            continue
        if not re.search(r"(?i)(?:^|/)src/[^/]*test[^/]*/", path):
            continue
        if any(source.stem == simple_name for _, simple_name in suite_keys):
            records.append((path, source.stem, object_id))
    if not records:
        return {}

    object_ids = sorted({object_id for _, _, object_id in records})
    batch = subprocess.check_output(
        ["git", "-C", str(repo), "cat-file", "--batch"],
        input=("\n".join(object_ids) + "\n").encode("ascii"),
    )
    contents: dict[str, bytes] = {}
    offset = 0
    for requested_oid in object_ids:
        header_end = batch.find(b"\n", offset)
        if header_end < 0:
            raise ValueError("incomplete git cat-file batch header for test-source verification")
        header = batch[offset:header_end].decode("ascii").split(" ")
        if len(header) != 3 or header[0] != requested_oid or header[1] != "blob":
            raise ValueError(f"unexpected git cat-file response for test source {requested_oid}")
        size = int(header[2])
        start = header_end + 1
        end = start + size
        if end >= len(batch) or batch[end:end + 1] != b"\n":
            raise ValueError(f"incomplete git cat-file test-source blob {requested_oid}")
        contents[requested_oid] = batch[start:end]
        offset = end + 1

    result: dict[str, dict[str, str]] = {}
    for path, simple_name, object_id in records:
        package_match = re.search(
            rb"(?m)^\s*package\s+([A-Za-z0-9_.]+)", contents[object_id]
        )
        if package_match is None:
            continue
        package = package_match.group(1).decode("ascii")
        for suite_name in suite_keys.get((package, simple_name), []):
            result.setdefault(suite_name, {})[path] = hashlib.sha256(contents[object_id]).hexdigest()
    return result


def split_values(value: str) -> list[str]:
    return [item.strip() for item in value.split(" | ") if item.strip()]


def main() -> int:
    folder = pathlib.Path(__file__).resolve().parent
    root = folder.parents[3]
    errors: list[str] = []
    manifest = folder / "SHA256SUMS.txt"
    manifest_paths: set[str] = set()
    for line in manifest.read_text(encoding="ascii").splitlines():
        try:
            expected, name = line.split("  ", 1)
            relative = pathlib.PurePosixPath(name.replace("\\", "/"))
            windows_relative = pathlib.PureWindowsPath(name)
            if relative.is_absolute() or windows_relative.is_absolute() or ".." in relative.parts:
                errors.append(f"unsafe manifest path: {name}")
                continue
            normalized_name = relative.as_posix()
            if normalized_name in manifest_paths:
                errors.append(f"duplicate manifest entry: {normalized_name}")
                continue
            manifest_paths.add(normalized_name)
            path = folder.joinpath(*relative.parts).resolve(strict=True)
            if not path.is_relative_to(folder):
                errors.append(f"manifest path escapes packet: {name}")
                continue
            actual = hashlib.sha256(path.read_bytes()).hexdigest()
            if actual != expected:
                errors.append(f"digest mismatch: {name}")
        except Exception as exc:
            errors.append(f"invalid manifest entry: {line}: {exc}")

    actual_packet_paths: set[str] = set()
    for path in folder.rglob("*"):
        if path == manifest:
            continue
        if path.is_symlink():
            errors.append(f"symbolic link is not allowed in packet: {path.relative_to(folder)}")
            continue
        if path.is_file():
            resolved = path.resolve()
            if not resolved.is_relative_to(folder):
                errors.append(f"packet file escapes packet directory: {path.relative_to(folder)}")
                continue
            actual_packet_paths.add(path.relative_to(folder).as_posix())
    if manifest_paths != actual_packet_paths:
        missing = sorted(actual_packet_paths - manifest_paths)
        absent = sorted(manifest_paths - actual_packet_paths)
        if missing:
            errors.append(f"unmanifested packet files: {', '.join(missing[:10])}")
        if absent:
            errors.append(f"manifest entries absent from packet: {', '.join(absent[:10])}")

    crosswalk = json.loads((folder / "crosswalk-summary.json").read_text(encoding="utf-8"))
    revision = str(crosswalk["candidate_commit"])
    tree = subprocess.check_output(
        ["git", "-C", str(root), "rev-parse", f"{revision}^{{tree}}"], text=True
    ).strip()
    if crosswalk.get("candidate_tree") != tree:
        errors.append("candidate identity differs from the refreshed crosswalk summary")

    report_summary = json.loads(
        (folder / "candidate-report-crosswalk-summary.json").read_text(encoding="utf-8")
    )
    run_id = str(report_summary["run_id"])
    bundle = folder / "candidate-run" / run_id
    run_manifest = json.loads((bundle / "manifest.json").read_text(encoding="utf-8"))
    if run_manifest.get("git", {}).get("source_commit") != revision:
        errors.append("test report bundle source commit differs from candidate")
    if run_manifest.get("git", {}).get("source_tree") != tree:
        errors.append("test report bundle source tree differs from candidate")
    if run_manifest.get("run_id") != run_id:
        errors.append("report crosswalk run ID differs from bundle manifest")

    artifact_hashes: dict[str, str] = {}
    test_suites: dict[str, dict[str, object]] = {}
    all_suite_names: set[str] = set()
    for artifact in run_manifest.get("artifacts", []):
        relative = pathlib.PurePosixPath(str(artifact.get("path", "")))
        if relative.suffix.lower() != ".xml" or "reports/tests/" not in relative.as_posix():
            continue
        path = bundle.joinpath(*relative.parts).resolve(strict=False)
        if relative.is_absolute() or ".." in relative.parts or not path.is_relative_to(bundle):
            errors.append(f"unsafe report artifact path: {relative}")
            continue
        if not path.is_file():
            errors.append(f"missing test report: {relative}")
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != str(artifact.get("sha256", "")):
            errors.append(f"run manifest test-report digest mismatch: {relative}")
            continue
        report_path = f"candidate-run/{run_id}/{relative.as_posix()}"
        artifact_hashes[report_path] = digest
        try:
            xml_root = ET.parse(path).getroot()
        except ET.ParseError as exc:
            errors.append(f"invalid test XML {relative}: {exc}")
            continue
        for suite in (node for node in xml_root.iter() if node.tag.rsplit("}", 1)[-1] == "testsuite"):
            name = suite.attrib.get("name", "")
            if not name:
                errors.append(f"unnamed suite in report {relative}")
                continue
            all_suite_names.add(name)
            counts = test_suites.setdefault(
                name,
                {
                    "tests": 0,
                    "failures": 0,
                    "errors": 0,
                    "skipped": 0,
                    "methods": set(),
                    "reports": set(),
                },
            )
            counts["tests"] = int(counts["tests"]) + int(suite.attrib.get("tests", "0"))
            for count_name in ("failures", "errors", "skipped"):
                counts[count_name] = int(counts[count_name]) + int(suite.attrib.get(count_name, "0"))
            counts["reports"].add(report_path)
            counts["methods"].update(
                f"{name}#{test.attrib['name']}"
                for test in suite
                if test.tag.rsplit("}", 1)[-1] == "testcase" and test.attrib.get("name")
            )

    with (folder / "candidate-test-report-catalog.csv").open(encoding="utf-8-sig", newline="") as stream:
        catalog_rows = list(csv.DictReader(stream))
    catalog_hashes: dict[str, str] = {}
    for row in catalog_rows:
        relative = pathlib.PurePosixPath(row["artifact_path"])
        full_path = f"candidate-run/{run_id}/{relative.as_posix()}"
        catalog_hashes[full_path] = row["sha256"]
        if artifact_hashes.get(full_path) != row["sha256"]:
            errors.append(f"report catalog entry does not match the run manifest: {full_path}")
        catalog_suites = {name.strip() for name in row["suite_names"].split(";") if name.strip()}
        if not catalog_suites.issubset(all_suite_names):
            errors.append(f"report catalog names suites absent from XML: {full_path}")
    if len(catalog_hashes) != len(artifact_hashes):
        errors.append("report catalog does not cover the candidate test XML artifact set")

    with (folder / "t168-independent-review-response-template.csv").open(
        encoding="utf-8-sig", newline=""
    ) as stream:
        reader = csv.DictReader(stream)
        rows = list(reader)
        fields = set(reader.fieldnames or [])
    if len(rows) != 347:
        errors.append(f"expected 347 reviewer rows, found {len(rows)}")
    required_link_fields = {
        "matching_suite_count",
        "matching_suite_names",
        "matching_test_method_count",
        "matching_test_method_names",
        "matching_test_source_paths",
        "matching_test_source_path_sha256",
        "matching_report_paths",
        "matching_report_sha256",
        "matching_evidence_id_name_tokens",
        "mapped_report_tests",
    }
    if not required_link_fields.issubset(fields):
        errors.append("review template is missing report-link mapping fields")

    suite_index_path = folder / "candidate-test-suite-index.csv"
    if not suite_index_path.is_file():
        errors.append("candidate test-suite index is missing")
        suite_index_rows = []
    else:
        with suite_index_path.open(encoding="utf-8-sig", newline="") as stream:
            suite_index_rows = list(csv.DictReader(stream))
    suite_index_names = [row.get("suite_name", "") for row in suite_index_rows]
    if len(suite_index_names) != len(set(suite_index_names)):
        errors.append("candidate test-suite index contains duplicate suite names")
    if set(suite_index_names) != all_suite_names:
        errors.append("candidate test-suite index does not cover the exact XML suite set")

    source_paths_to_check: set[str] = set()
    for row in rows:
        source_paths_to_check.add(row["candidate_source_path"].replace("\\", "/"))
        for pair in split_values(row.get("matching_test_source_path_sha256", "")):
            try:
                source_path, _ = pair.rsplit("=", 1)
                source_paths_to_check.add(source_path)
            except ValueError:
                errors.append(f"invalid test-source hash entry for {row.get('usage_id')}: {pair}")
    suite_index_source_rows = 0
    suite_index_required = {
        "suite_name", "tests", "failures", "errors", "skipped", "test_methods",
        "test_source_paths", "test_source_path_sha256", "report_paths", "report_sha256",
    }
    if suite_index_rows and not suite_index_required.issubset(suite_index_rows[0]):
        errors.append("candidate test-suite index is missing required fields")
    for row in suite_index_rows:
        source_pairs = split_values(row.get("test_source_path_sha256", ""))
        for pair in source_pairs:
            try:
                source_path, _ = pair.rsplit("=", 1)
                source_paths_to_check.add(source_path)
            except ValueError:
                errors.append(f"invalid test-source hash entry in suite index: {pair}")
    candidate_blob_hashes = git_blob_hashes(root, revision, source_paths_to_check)
    expected_suite_sources = candidate_test_sources(root, revision, all_suite_names)

    for row in suite_index_rows:
        name = row.get("suite_name", "")
        expected = test_suites.get(name)
        if expected is None:
            continue
        try:
            actual_counts = {
                key: int(row.get(key, ""))
                for key in ("tests", "failures", "errors", "skipped")
            }
        except ValueError:
            errors.append(f"invalid suite count in suite index: {name}")
            continue
        expected_counts = {key: int(expected[key]) for key in ("tests", "failures", "errors", "skipped")}
        if actual_counts != expected_counts:
            errors.append(f"suite counts differ from XML reports: {name}")
        if set(split_values(row.get("test_methods", ""))) != expected["methods"]:
            errors.append(f"suite methods differ from XML reports: {name}")
        report_paths = split_values(row.get("report_paths", ""))
        report_hashes = split_values(row.get("report_sha256", ""))
        if len(report_paths) != len(report_hashes) or set(report_paths) != expected["reports"]:
            errors.append(f"suite report references differ from XML reports: {name}")
        for path, digest in zip(report_paths, report_hashes):
            if artifact_hashes.get(path) != digest:
                errors.append(f"suite report hash mismatch in index: {name}: {path}")
        source_paths = split_values(row.get("test_source_paths", ""))
        source_hashes: dict[str, str] = {}
        for pair in split_values(row.get("test_source_path_sha256", "")):
            try:
                path, digest = pair.rsplit("=", 1)
                source_hashes[path] = digest
            except ValueError:
                errors.append(f"invalid suite test-source hash entry: {name}: {pair}")
        if sorted(source_paths) != sorted(source_hashes):
            errors.append(f"suite test-source paths and hashes differ: {name}")
        for path, digest in source_hashes.items():
            if candidate_blob_hashes.get(path) != digest:
                errors.append(f"suite test-source hash is not bound to candidate: {name}: {path}")
        if source_hashes != expected_suite_sources.get(name, {}):
            errors.append(f"suite test-source mapping does not match candidate package/class: {name}")
        if source_hashes:
            suite_index_source_rows += 1

    removed = 0
    mapped_rows = 0
    suite_links = 0
    source_rows = 0
    unique_test_sources: set[str] = set()
    for row in rows:
        source_path = row["candidate_source_path"].replace("\\", "/")
        candidate_digest = candidate_blob_hashes.get(source_path)
        if candidate_digest is None:
            removed += 1
            if row["candidate_source_sha256"]:
                errors.append(f"removed path has a source hash: {source_path}")
            continue
        if candidate_digest != row["candidate_source_sha256"]:
            errors.append(f"candidate source blob digest mismatch: {source_path}")
        if any((row.get(field) or "").strip() for field in REVIEWER_FIELDS):
            errors.append(f"reviewer field unexpectedly populated: {row['usage_id']}")

        suite_names = split_values(row.get("matching_suite_names", ""))
        methods = split_values(row.get("matching_test_method_names", ""))
        report_paths = split_values(row.get("matching_report_paths", ""))
        report_hashes = split_values(row.get("matching_report_sha256", ""))
        source_paths = split_values(row.get("matching_test_source_paths", ""))
        source_pairs = split_values(row.get("matching_test_source_path_sha256", ""))
        try:
            suite_count = int(row.get("matching_suite_count", "0"))
            method_count = int(row.get("matching_test_method_count", "0"))
            mapped_tests = int(row.get("mapped_report_tests", "0"))
        except ValueError:
            errors.append(f"invalid report-link count for {row['usage_id']}")
            continue
        if suite_count != len(suite_names) or method_count != len(methods):
            errors.append(f"report-link counts do not match lists for {row['usage_id']}")
        if not set(suite_names).issubset(all_suite_names):
            errors.append(f"linked suite is absent from candidate run for {row['usage_id']}")
        if len(report_paths) != len(report_hashes):
            errors.append(f"report paths/hashes differ in count for {row['usage_id']}")
        for path, digest in zip(report_paths, report_hashes):
            if catalog_hashes.get(path) != digest:
                errors.append(f"report link is not hash-bound to catalog for {row['usage_id']}: {path}")
        parsed_sources: dict[str, str] = {}
        for pair in source_pairs:
            try:
                path, digest = pair.rsplit("=", 1)
            except ValueError:
                errors.append(f"invalid test-source hash entry for {row['usage_id']}: {pair}")
                continue
            parsed_sources[path] = digest
            candidate_test_digest = candidate_blob_hashes.get(path)
            if candidate_test_digest is None:
                errors.append(f"test source missing from candidate for {row['usage_id']}: {path}")
            elif candidate_test_digest != digest:
                errors.append(f"test-source hash mismatch for {row['usage_id']}: {path}")
        if sorted(parsed_sources) != sorted(source_paths):
            errors.append(f"test-source paths/hashes differ for {row['usage_id']}")
        tokens = split_values(row.get("matching_evidence_id_name_tokens", ""))
        raw_evidence = row.get("canonical_evidence_ids", "")
        if any(token not in raw_evidence for token in tokens):
            errors.append(f"report-link token is absent from canonical evidence IDs for {row['usage_id']}")
        expected_tests = sum(test_suites.get(name, {}).get("tests", 0) for name in suite_names)
        if mapped_tests != expected_tests:
            errors.append(f"mapped report-test count differs for {row['usage_id']}")
        if suite_names:
            mapped_rows += 1
            suite_links += suite_count
        if source_pairs:
            source_rows += 1
            unique_test_sources.update(parsed_sources)

    if removed != int(crosswalk.get("source_removed", -1)):
        errors.append("removed-path count differs from crosswalk summary")
    if report_summary.get("candidate_commit") != revision or report_summary.get("candidate_tree") != tree:
        errors.append("report crosswalk candidate identity mismatch")
    if report_summary.get("run_id") != run_id:
        errors.append("report crosswalk run identity mismatch")
    if report_summary.get("review_rows") != len(rows):
        errors.append("report crosswalk row count mismatch")
    if report_summary.get("rows_with_evidence_id_suite_name_match") != mapped_rows:
        errors.append("report crosswalk mapped-row count mismatch")
    if report_summary.get("rows_without_name_match") != len(rows) - mapped_rows:
        errors.append("report crosswalk unmatched-row count mismatch")
    if report_summary.get("suite_links") != suite_links:
        errors.append("report crosswalk suite-link count mismatch")
    if report_summary.get("unique_candidate_test_sources") != len(unique_test_sources):
        errors.append("report crosswalk unique test-source count mismatch")
    if report_summary.get("rows_with_candidate_test_source_hashes") != source_rows:
        errors.append("report crosswalk source-hash row count mismatch")
    if report_summary.get("suite_index_rows") != len(suite_index_rows):
        errors.append("report crosswalk suite-index row count mismatch")
    if report_summary.get("suite_index_source_mapped_suites") != suite_index_source_rows:
        errors.append("report crosswalk suite-index source count mismatch")
    if report_summary.get("reviewer_fields_changed") is not False:
        errors.append("report-link reconciliation changed reviewer fields")

    print(
        f"rows={len(rows)} removed={removed} report_links={mapped_rows}/{len(rows)} "
        f"test_sources={len(unique_test_sources)} candidate={revision} tree={tree} errors={len(errors)}"
    )
    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
