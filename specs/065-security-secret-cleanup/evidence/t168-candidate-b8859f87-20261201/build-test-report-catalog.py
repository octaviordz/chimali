#!/usr/bin/env python3
"""Build a hash-verified index of candidate test XML reports."""

import argparse
import csv
import hashlib
import json
import pathlib
import sys
import xml.etree.ElementTree as ET


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("run_bundle", type=pathlib.Path)
    parser.add_argument("output_csv", type=pathlib.Path)
    args = parser.parse_args()
    bundle = args.run_bundle.resolve(strict=True)
    manifest = json.loads((bundle / "manifest.json").read_text(encoding="utf-8"))
    records = []
    errors = []

    for artifact in manifest.get("artifacts", []):
        relative = pathlib.PurePosixPath(str(artifact.get("path", "")))
        if relative.suffix.lower() != ".xml" or not (
            "reports/tests" in relative.as_posix() or "test-results" in relative.parts
        ):
            continue
        if relative.is_absolute() or ".." in relative.parts:
            errors.append(f"unsafe artifact path: {relative}")
            continue
        path = bundle.joinpath(*relative.parts).resolve(strict=False)
        if not path.is_relative_to(bundle):
            errors.append(f"artifact escaped run bundle: {relative}")
            continue
        if not path.is_file():
            errors.append(f"missing report: {relative}")
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != str(artifact.get("sha256", "")):
            errors.append(f"manifest digest mismatch: {relative}")
            continue
        try:
            root = ET.parse(path).getroot()
        except ET.ParseError as exc:
            errors.append(f"invalid XML report {relative}: {exc}")
            continue

        suites = [element for element in root.iter() if element.tag.rsplit("}", 1)[-1] == "testsuite"]
        if root.tag.rsplit("}", 1)[-1] == "testsuite" and root not in suites:
            suites.insert(0, root)
        def total(attribute: str) -> int:
            return sum(int(suite.attrib.get(attribute, "0")) for suite in suites)

        suite_names = sorted({suite.attrib.get("name", "") for suite in suites if suite.attrib.get("name")})
        devices = sorted(
            {
                element.attrib.get("value", "")
                for element in root.iter()
                if element.tag.rsplit("}", 1)[-1] == "property"
                and element.attrib.get("name") == "device"
                and element.attrib.get("value")
            }
        )
        records.append(
            {
                "artifact_path": relative.as_posix(),
                "sha256": digest,
                "suite_count": len(suites),
                "suite_names": "; ".join(suite_names),
                "tests": total("tests"),
                "failures": total("failures"),
                "errors": total("errors"),
                "skipped": total("skipped"),
                "devices": "; ".join(devices),
            }
        )

    fields = [
        "artifact_path",
        "sha256",
        "suite_count",
        "suite_names",
        "tests",
        "failures",
        "errors",
        "skipped",
        "devices",
    ]
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    with args.output_csv.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(sorted(records, key=lambda row: row["artifact_path"]))

    print(
        f"run_id={manifest.get('run_id')} candidate={manifest.get('git', {}).get('source_commit')} "
        f"reports={len(records)} tests={sum(row['tests'] for row in records)} "
        f"failures={sum(row['failures'] for row in records)} errors={sum(row['errors'] for row in records)} "
        f"skipped={sum(row['skipped'] for row in records)} errors_in_catalog={len(errors)}"
    )
    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
