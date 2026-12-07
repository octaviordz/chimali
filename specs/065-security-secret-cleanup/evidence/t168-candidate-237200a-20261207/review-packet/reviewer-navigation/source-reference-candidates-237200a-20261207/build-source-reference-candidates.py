#!/usr/bin/env python3
"""Build/verify conservative source-reference leads for candidate d16d1526."""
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


HERE = pathlib.Path(__file__).resolve().parent
EVIDENCE = HERE
PACKET = HERE.parents[1]
COMMIT = "237200aa3f4e05c346e8cb3f4be27aaff600b07a"
TREE = "a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6"
RUN_ID = "8910af3d-9b5a-425b-8361-8f276f6748b6"
CSV_NAME = "candidate-source-reference-candidates.csv"
QUEUE_NAME = "unmapped-zero-suite-review-queue.csv"
MANIFEST_NAME = "evidence-manifest.json"
SUMS_NAME = "SHA256SUMS.txt"
NAME_CROSSWALK = HERE.parent / "report-name-candidates-237200a-20261207" / "candidate-junit-report-name-candidates.csv"
FIELDS = [
    "usage_id", "candidate_source_path", "candidate_source_sha256",
    "source_declared_identifiers", "candidate_test_source_path",
    "candidate_test_source_sha256", "matched_identifiers", "suite_name",
    "suite_identity", "report_path", "report_sha256", "tests", "executed",
    "successful", "failed", "failures", "errors", "skipped", "test_case_names",
    "attribution_basis", "coverage_claim",
]
QUEUE_FIELDS = [
    "usage_id", "candidate_source_path", "candidate_source_sha256",
    "canonical_usage_symbol", "reason_code", "candidate_test_suite_names",
    "reviewer_action",
]
REVIEW_FIELDS = {
    "reviewer_assertion_adequacy", "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence", "reviewer_disposition", "reviewer_rationale",
}
SOURCE_SEGMENT = re.compile(r"/src/(?:commonTest|androidHostTest|androidUnitTest|androidDeviceTest|androidSharedTest|test|android[A-Za-z]*Test[^/]*)/")
TYPE_DECLARATION = re.compile(r"\b(?:class|object|interface|enum\s+class)\s+([A-Za-z_][A-Za-z0-9_]*)")
MEMBER_DECLARATION = re.compile(r"\b(?:fun|val|var)\s+([A-Za-z_][A-Za-z0-9_]*)")
IDENTIFIER = re.compile(r"\b[A-Za-z_][A-Za-z0-9_]*\b")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", "-C", r'D:\temp\chimali-sec065-remediation-ebbfcd', *args], stderr=subprocess.DEVNULL)


def git_blob(path: str) -> bytes | None:
    try:
        return git("show", f"{COMMIT}:{path}")
    except subprocess.CalledProcessError:
        return None


def read_csv(path: pathlib.Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def suite_sources() -> dict[str, list[tuple[str, bytes]]]:
    names = git("ls-tree", "-r", "--name-only", COMMIT).decode("utf-8").splitlines()
    manifest = json.loads((PACKET / "candidate-run" / "manifest.json").read_text(encoding="utf-8"))
    suites_by_name: dict[str, list[dict[str, object]]] = {}
    for suite in manifest["suites"]:
        suites_by_name.setdefault(str(suite["suite_name"]), []).append(suite)

    found: dict[str, list[tuple[str, bytes]]] = {}
    for path in names:
        if not SOURCE_SEGMENT.search("/" + path) or not path.endswith((".kt", ".java")):
            continue
        data = git_blob(path)
        if data is None:
            continue
        source = data.decode("utf-8", "replace")
        package = re.search(r"^\s*package\s+([\w.]+)", source, re.MULTILINE)
        if not package:
            continue
        for class_name in TYPE_DECLARATION.findall(source):
            fq_name = f"{package.group(1)}.{class_name}"
            # The exact captured suite must resolve to this one source declaration.
            if len(suites_by_name.get(fq_name, [])) == 1:
                found.setdefault(fq_name, []).append((path, data))
    return {name: items for name, items in found.items() if len(items) == 1}


def build_expected() -> tuple[list[dict[str, str]], list[dict[str, str]], dict[str, object]]:
    if git("rev-parse", f"{COMMIT}^{{tree}}").decode().strip() != TREE:
        raise ValueError("candidate tree identity mismatch")

    template_path = PACKET / "t168-independent-review-response-template.csv"
    template = read_csv(template_path)
    if len(template) != 348:
        raise ValueError("expected the untouched 348-row reviewer template")
    if any(any(row.get(column, "") for column in REVIEW_FIELDS) for row in template):
        raise ValueError("reviewer-owned template fields are no longer blank")

    run_manifest_path = PACKET / "candidate-run" / "manifest.json"
    run = json.loads(run_manifest_path.read_text(encoding="utf-8"))
    if run.get("run_id") != RUN_ID or run.get("purpose") != "Candidate":
        raise ValueError("candidate capture run identity mismatch")
    if (run.get("git", {}).get("source_commit") != COMMIT or
            run.get("git", {}).get("source_tree") != TREE):
        raise ValueError("candidate capture is not bound to the expected commit/tree")

    artifacts = {item["path"]: item["sha256"] for item in run["artifacts"]}
    suites = {str(item["suite_name"]): item for item in run["suites"]}
    test_sources = suite_sources()
    existing_name_rows = read_csv(NAME_CROSSWALK)
    existing_name_ids = {row["usage_id"] for row in existing_name_rows}
    rows: list[dict[str, str]] = []
    queue: list[dict[str, str]] = []

    def record_unmapped(usage: dict[str, str], reason: str, suite_names: list[str] | None = None) -> None:
        queue.append({
            "usage_id": usage["usage_id"],
            "candidate_source_path": usage["candidate_source_path"],
            "candidate_source_sha256": usage["candidate_source_sha256"],
            "canonical_usage_symbol": usage.get("canonical_usage_symbol", ""),
            "reason_code": reason,
            "candidate_test_suite_names": json.dumps(sorted(suite_names or []), separators=(",", ":")),
            "reviewer_action": "Inspect candidate source and applicable evidence manually; keep Unresolved unless separately supported.",
        })

    for usage in template:
        if usage.get("matching_suite_count") != "0" or usage["usage_id"] in existing_name_ids:
            continue
        source_path = usage["candidate_source_path"]
        source_bytes = git_blob(source_path)
        if source_bytes is None:
            record_unmapped(usage, "source-removed-from-candidate")
            continue
        if sha(source_bytes) != usage["candidate_source_sha256"]:
            record_unmapped(usage, "candidate-source-hash-mismatch")
            continue
        source_text = source_bytes.decode("utf-8", "replace")
        type_declarations = set(TYPE_DECLARATION.findall(source_text))
        member_declarations = set(MEMBER_DECLARATION.findall(source_text))
        declarations = sorted(type_declarations | member_declarations)
        symbol_identifiers = set(IDENTIFIER.findall(usage.get("canonical_usage_symbol", "")))
        relevant = set(declarations) & symbol_identifiers
        if not relevant:
            record_unmapped(usage, "no-declared-identifier-in-inventory-symbol")
            continue

        test_matches: list[tuple[str, str, bytes, dict[str, object], list[str]]] = []
        raw_suite_names: list[str] = []
        for fq_name, sources in test_sources.items():
            suite = suites[fq_name]
            test_path, test_bytes = sources[0]
            test_text = test_bytes.decode("utf-8", "replace")
            # A self-mapping is useful only when the inventoried source is that test file.
            matched = sorted(name for name in relevant if re.search(rf"\b{re.escape(name)}\b", test_text))
            if matched:
                raw_suite_names.append(fq_name)
            # For a separate test file, require the source's named type to be
            # referenced as an anchor; a generic member name alone (e.g.
            # `observe`) is too weak. Self-mapping is allowed only when the
            # inventoried source is itself the captured test source.
            anchored_declaration = any(
                (name in type_declarations or
                 (name in member_declarations and name[:1].isupper()))
                and re.search(rf"\b{re.escape(name)}\b", test_text)
                for name in relevant
            )
            if matched and (anchored_declaration or test_path == source_path):
                test_matches.append((fq_name, test_path, test_bytes, suite, matched))

        if len(test_matches) != 1:
            if len(test_matches) > 1:
                reason = "multiple-unique-captured-test-source-matches"
            elif raw_suite_names:
                reason = "only-unanchored-generic-member-reference"
            else:
                reason = "no-captured-test-source-reference"
            record_unmapped(usage, reason, raw_suite_names)
            continue
        fq_name, test_path, test_bytes, suite, matched = test_matches[0]
        report_path = "reports/tests/" + str(suite["suite_identity"]).split("|", 1)[0]
        expected_report_hash = artifacts.get(report_path)
        report_file = PACKET / "candidate-run" / report_path
        if not expected_report_hash or not report_file.is_file():
            raise ValueError(f"captured JUnit report is missing for unique source-reference match: {report_path}")
        report_bytes = report_file.read_bytes()
        if sha(report_bytes) != expected_report_hash:
            raise ValueError(f"captured JUnit report digest mismatch: {report_path}")
        xml = ET.fromstring(report_bytes)
        # Some Gradle XML files aggregate multiple test classes. The capture
        # manifest records one suite per class, so compare only that class's
        # testcase nodes rather than the XML document-level aggregate totals.
        class_cases = [case for case in xml.iter("testcase") if case.attrib.get("classname") == fq_name]
        observed = {
            "tests": len(class_cases),
            "failures": sum(case.find("failure") is not None for case in class_cases),
            "errors": sum(case.find("error") is not None for case in class_cases),
            "skipped": sum(case.find("skipped") is not None for case in class_cases),
        }
        observed["executed"] = observed["tests"] - observed["skipped"]
        observed["successful"] = observed["executed"] - observed["failures"] - observed["errors"]
        for key, actual in observed.items():
            if actual != int(suite.get(key, -1)):
                raise ValueError(f"JUnit testcase counters disagree with captured manifest: {report_path} [{fq_name}] ({key})")
        test_cases = [f"{fq_name}#{case.attrib.get('name', '')}" for case in class_cases]

        rows.append({
            "usage_id": usage["usage_id"],
            "candidate_source_path": source_path,
            "candidate_source_sha256": usage["candidate_source_sha256"],
            "source_declared_identifiers": json.dumps(declarations, separators=(",", ":")),
            "candidate_test_source_path": test_path,
            "candidate_test_source_sha256": sha(test_bytes),
            "matched_identifiers": json.dumps(matched, separators=(",", ":")),
            "suite_name": fq_name,
            "suite_identity": str(suite["suite_identity"]),
            "report_path": report_path,
            "report_sha256": expected_report_hash,
            "tests": str(suite["tests"]),
            "executed": str(suite["executed"]),
            "successful": str(suite["successful"]),
            "failed": str(suite["failed"]),
            "failures": str(suite["failures"]),
            "errors": str(suite["errors"]),
            "skipped": str(suite["skipped"]),
            "test_case_names": json.dumps(test_cases, ensure_ascii=False, separators=(",", ":")),
            "attribution_basis": "exact candidate source declaration identifier also occurs in one unique captured test source; source/test/report hashes and JUnit counters verified",
            "coverage_claim": "None; identifier co-occurrence is navigation only and independent reviewer must inspect assertion relevance, behavior, and platform scope",
        })

    rows.sort(key=lambda row: (row["usage_id"], row["suite_name"]))
    queue.sort(key=lambda row: row["usage_id"])
    zero_suite_ids = {row["usage_id"] for row in template if row.get("matching_suite_count") == "0"}
    source_reference_ids = {row["usage_id"] for row in rows}
    queue_ids = {row["usage_id"] for row in queue}
    if len(existing_name_ids) != len(existing_name_rows) or not existing_name_ids <= zero_suite_ids:
        raise ValueError("filename crosswalk IDs are duplicated or outside the zero-suite row set")
    if len(source_reference_ids) != len(rows) or len(queue_ids) != len(queue):
        raise ValueError("source-reference leads or unmapped queue contain duplicate usage IDs")
    if (existing_name_ids & source_reference_ids or existing_name_ids & queue_ids or
            source_reference_ids & queue_ids or existing_name_ids | source_reference_ids | queue_ids != zero_suite_ids):
        raise ValueError("filename leads, source-reference leads, and unmapped queue do not partition zero-suite rows")
    zero_suite_count = len(zero_suite_ids)
    meta: dict[str, object] = {
        "candidate_commit": COMMIT,
        "candidate_tree": TREE,
        "capture_run_id": RUN_ID,
        "artifact_type": "exact-candidate source-reference navigation leads; no coverage conclusion",
        "template_sha256": sha(template_path.read_bytes()),
        "template_rows": len(template),
        "zero_suite_rows": zero_suite_count,
        "prior_filename_crosswalk_rows": len(existing_name_rows),
        "new_unique_source_reference_rows": len(rows),
        "still_unmapped_zero_suite_rows": zero_suite_count - len(existing_name_rows) - len(rows),
        "unmapped_review_queue_rows": len(queue),
        "unmapped_reason_counts": {
            reason: sum(item["reason_code"] == reason for item in queue)
            for reason in sorted({item["reason_code"] for item in queue})
        },
        "reviewer_fields_changed": 0,
        "limitations": [
            "An identifier occurring in a test source does not establish that the test exercises the security assertion.",
            "A captured JUnit report proves only report presence and the listed testcase results.",
            "Reviewer-owned fields and original candidate packet remain unchanged.",
        ],
        "prior_filename_crosswalk_sha256": sha(NAME_CROSSWALK.read_bytes()),
        "artifacts": {},
    }
    return rows, queue, meta


def write_artifacts(rows: list[dict[str, str]], queue: list[dict[str, str]], meta: dict[str, object]) -> None:
    csv_path = HERE / CSV_NAME
    with csv_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    queue_path = HERE / QUEUE_NAME
    with queue_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=QUEUE_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(queue)

    reason_summary = "; ".join(
        f"`{reason}`: {count}" for reason, count in meta["unmapped_reason_counts"].items()
    )

    readme = f"""# Candidate source-reference navigation leads — `d16d1526`

This supplemental index identifies **{len(rows)} new candidate links** among the **{meta['zero_suite_rows']}** reviewer rows whose canonical template has `matching_suite_count=0`, after excluding the {meta['prior_filename_crosswalk_rows']} rows already covered by the filename crosswalk. It leaves {meta['still_unmapped_zero_suite_rows']} zero-suite rows without a unique source-reference lead. Those remaining rows appear in `{QUEUE_NAME}` with a generator-derived reason code and a reviewer action. Reason counts: {reason_summary}.

Each row binds a source declaration, one unique captured test class that contains the same exact identifier, that test-source hash, the candidate-run JUnit report digest/counters, and its testcase names. This is an author-generated navigation aid only. Identifier co-occurrence does **not** establish an exercised assertion, security coverage, or a reviewer disposition. Some candidates may be irrelevant or incidental; the reviewer must inspect the actual source and testcase body and retain Unresolved where the test does not support the row.

Candidate: `{COMMIT}` / tree `{TREE}`; exact capture `{RUN_ID}`. The original 348-row candidate response template remains unchanged and all reviewer-owned cells remain blank. This supplement does not transfer or modify any previous-candidate review.

The reason codes explain only why this generator did not emit a unique lead: they are not security findings or inapplicability decisions. Run `python build-source-reference-candidates.py` to verify. Use `--refresh` only to regenerate both CSVs, metadata, instructions, and checksums from the exact candidate and sealed reports.
"""
    (HERE / "README.md").write_text(readme, encoding="utf-8", newline="\n")

    request = f"""# Reviewer reassessment request — source-reference leads for `d16d1526`

Please use these rows only as navigation leads while completing the original 348-row review in `{PACKET.name}/t168-independent-review-response-template.csv`. The source-reference index adds {len(rows)} new leads among 272 rows with no canonical suite mapping, after excluding {meta['prior_filename_crosswalk_rows']} filename-crosswalk rows. It does not change any reviewer-owned field or establish security coverage.

For the remaining {meta['still_unmapped_zero_suite_rows']} zero-suite rows, use `{QUEUE_NAME}` to see the exact generator reason and expected manual review action. These reasons do not establish inapplicability or support any disposition.

For each lead, verify the source and test hashes, inspect the referenced declaration and exact testcase implementation, and decide whether that testcase supports the specific inventory assertion and its platform. Do not infer relevance from identifier co-occurrence, test pass status, or report presence. A negative or incidental reference should be disregarded; missing or inadequate evidence remains Unresolved. The report digest and counters are bound to candidate capture `{RUN_ID}`. The original candidate and its blank template must remain untouched.

Return the full 348-row disposition and overall review in a separate sibling response folder, not in this aid. Include any row-specific rationale and the final response artifact digests. The current overall T168 state remains Pending.
"""
    (HERE / "reviewer-reassessment-request.md").write_text(request, encoding="utf-8", newline="\n")

    meta["artifacts"] = {
        CSV_NAME: sha(csv_path.read_bytes()),
        QUEUE_NAME: sha(queue_path.read_bytes()),
        "README.md": sha((HERE / "README.md").read_bytes()),
        "reviewer-reassessment-request.md": sha((HERE / "reviewer-reassessment-request.md").read_bytes()),
    }
    (HERE / MANIFEST_NAME).write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8", newline="\n")
    sum_names = ["README.md", "reviewer-reassessment-request.md", pathlib.Path(__file__).name, CSV_NAME, QUEUE_NAME, MANIFEST_NAME]
    (HERE / SUMS_NAME).write_text(
        "\n".join(f"{sha((HERE / name).read_bytes())}  {name}" for name in sum_names) + "\n",
        encoding="ascii",
        newline="\n",
    )


def verify_artifacts(rows: list[dict[str, str]], queue: list[dict[str, str]], meta: dict[str, object]) -> None:
    actual_rows = read_csv(HERE / CSV_NAME)
    if actual_rows != rows:
        raise ValueError("source-reference crosswalk differs from regenerated candidate-bound results")
    if read_csv(HERE / QUEUE_NAME) != queue:
        raise ValueError("unmapped review queue differs from regenerated candidate-bound partition")
    readme = (HERE / "README.md").read_text(encoding="utf-8")
    request = (HERE / "reviewer-reassessment-request.md").read_text(encoding="utf-8")
    if (str(meta["new_unique_source_reference_rows"]) not in readme or
            QUEUE_NAME not in readme or "does **not** establish" not in readme):
        raise ValueError("README is missing the generated row count or navigation-only limitation")
    if ("does not change any reviewer-owned field" not in request or "remains Unresolved" not in request or
            QUEUE_NAME not in request):
        raise ValueError("reviewer request omits the navigation-only/fail-closed direction")
    meta["artifacts"] = {
        CSV_NAME: sha((HERE / CSV_NAME).read_bytes()),
        QUEUE_NAME: sha((HERE / QUEUE_NAME).read_bytes()),
        "README.md": sha((HERE / "README.md").read_bytes()),
        "reviewer-reassessment-request.md": sha((HERE / "reviewer-reassessment-request.md").read_bytes()),
    }
    if json.loads((HERE / MANIFEST_NAME).read_text(encoding="utf-8")) != meta:
        raise ValueError("evidence manifest differs from regenerated identities/counts/digests")
    sums = {}
    for line in (HERE / SUMS_NAME).read_text(encoding="ascii").splitlines():
        digest, name = line.split("  ", 1)
        sums[name] = digest
    expected_names = {"README.md", "reviewer-reassessment-request.md", pathlib.Path(__file__).name, CSV_NAME, QUEUE_NAME, MANIFEST_NAME}
    if set(sums) != expected_names:
        raise ValueError("SHA256SUMS.txt does not cover the exact artifact set")
    for name, expected in sums.items():
        if sha((HERE / name).read_bytes()) != expected:
            raise ValueError(f"checksum mismatch: {name}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()
    rows, queue, meta = build_expected()
    if args.refresh:
        write_artifacts(rows, queue, meta)
    else:
        verify_artifacts(rows, queue, meta)
    print(
        f"candidate={COMMIT[:8]} run={RUN_ID} zero_suite_rows={meta['zero_suite_rows']} "
        f"filename_leads={meta['prior_filename_crosswalk_rows']} "
        f"source_reference_leads={len(rows)} unmapped_queue={len(queue)} "
        f"remaining_unmapped={meta['still_unmapped_zero_suite_rows']} "
        "reviewer_fields_changed=0 coverage_claims=0"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError, ET.ParseError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
