#!/usr/bin/env python3
"""Verify the candidate binding and result artifacts of the T168 macrobenchmark."""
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
M = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))


def git(*args: str) -> bytes:
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, check=False)
    if r.returncode:
        raise RuntimeError(r.stderr.decode("utf-8", errors="replace"))
    return r.stdout


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def main() -> int:
    errors: list[str] = []
    commit = M["candidate"]["commit"]
    tree = git("rev-parse", f"{commit}^{{tree}}").decode().strip()
    if tree != M["candidate"]["tree"]:
        errors.append(f"candidate tree mismatch: {tree}")

    execution = M["execution"]["commit"]
    if subprocess.run(
        ["git", "-C", str(ROOT), "merge-base", "--is-ancestor", commit, execution],
        check=False,
    ).returncode:
        errors.append("candidate is not an ancestor of execution checkout")
    changed = git("diff", "--name-only", commit, execution, "--", ":!specs/**").decode().splitlines()
    if changed or len(changed) != M["execution"]["nonSpecDiffPathCountFromCandidate"]:
        errors.append(f"unexpected non-spec source changes: {changed}")

    for binding in M["sourceBindings"]:
        try:
            raw = git("show", f"{commit}:{binding['path']}")
            if digest(raw) != binding["sha256"]:
                errors.append(f"candidate source digest mismatch: {binding['path']}")
        except RuntimeError:
            errors.append(f"candidate source missing: {binding['path']}")

    for key in ("report", "benchmarkData", "metricsText"):
        artifact = M["result"][key]
        p = HERE / artifact["path"]
        if not p.is_file() or digest(p.read_bytes()) != artifact["sha256"]:
            errors.append(f"artifact missing or digest mismatch: {artifact['path']}")
    api35 = M["api35Attempt"]
    for key in ("report", "exitCode", "metricError", "runSummary"):
        artifact = api35[key]
        p = HERE / artifact["path"]
        if not p.is_file() or digest(p.read_bytes()) != artifact["sha256"]:
            errors.append(f"API 35 failure artifact missing or digest mismatch: {artifact['path']}")
    for trace in M["result"]["perfettoTraces"]:
        p = HERE / trace["path"]
        if not p.is_file():
            errors.append(f"trace missing: {trace['path']}")
            continue
        raw = p.read_bytes()
        if len(raw) != trace["sizeBytes"] or digest(raw) != trace["sha256"]:
            errors.append(f"trace size or digest mismatch: {trace['path']}")

    report = ET.parse(HERE / M["result"]["report"]["path"]).getroot()
    suite = report.find("testsuite")
    if suite is None or suite.attrib.get("name") != "com.chimali.macrobenchmark.CredentialListScrollBenchmark":
        errors.append("JUnit suite identity mismatch")
    for scope, node in (("root", report), ("suite", suite)):
        if node is None:
            continue
        for name, expected in (("tests", 1), ("failures", 0), ("errors", 0), ("skipped", 0)):
            if int(node.attrib.get(name, "-1")) != expected:
                errors.append(f"JUnit {scope} {name} mismatch")

    data = json.loads((HERE / M["result"]["benchmarkData"]["path"]).read_text(encoding="utf-8"))
    if data["context"]["build"]["model"] != M["device"]["model"]:
        errors.append("benchmark model mismatch")
    if int(data["context"]["build"]["version"]["sdk"]) != M["device"]["apiLevel"]:
        errors.append("benchmark API mismatch")
    benchmark = data["benchmarks"][0]
    expected = M["result"]
    if benchmark["name"] != "scrollCredentialList" or benchmark["repeatIterations"] != 5:
        errors.append("benchmark name or iteration count mismatch")
    metrics = benchmark["metrics"]["frameCount"]
    if metrics["runs"] != expected["frameCount"]["runs"]:
        errors.append("frameCount iteration values mismatch")
    for k in ("median", "minimum", "maximum"):
        if metrics[k] != expected["frameCount"][k]:
            errors.append(f"frameCount {k} mismatch")
    cpu = benchmark["sampledMetrics"]["frameDurationCpuMs"]
    for k, value in expected["frameDurationCpuMs"].items():
        if cpu[k] != value:
            errors.append(f"frameDurationCpuMs {k} mismatch")

    failed_report = ET.parse(HERE / api35["report"]["path"]).getroot()
    failed_suite = failed_report.find("testsuite")
    if failed_suite is None or failed_suite.attrib.get("name") != "com.chimali.macrobenchmark.CredentialListScrollBenchmark":
        errors.append("API 35 JUnit suite identity mismatch")
    for node in (failed_report, failed_suite):
        if node is None:
            continue
        for name, expected_value in (("tests", 1), ("failures", 1), ("errors", 0), ("skipped", 0)):
            if int(node.attrib.get(name, "-1")) != expected_value:
                errors.append(f"API 35 JUnit {name} mismatch")
    metric_error = (HERE / api35["metricError"]["path"]).read_text(encoding="utf-8")
    if api35["metricError"]["contains"] not in metric_error:
        errors.append("API 35 FrameTimingMetric failure not documented")
    if (HERE / api35["exitCode"]["path"]).read_text(encoding="utf-8").strip() != "1":
        errors.append("API 35 instrumentation exit code mismatch")

    cleanup = (HERE / M["postRunPackageCheck"]).read_text(encoding="utf-8")
    for package in (M["build"]["targetPackage"], M["build"]["instrumentationPackage"]):
        if package not in cleanup or "Observed output: empty; exit code 0" not in cleanup:
            errors.append(f"post-run package absence not recorded: {package}")

    response = ROOT / M["reviewResponsePath"]
    with response.open(encoding="utf-8-sig", newline="") as stream:
        rows = {r["usage_id"]: r for r in csv.DictReader(stream)}
    review_row = rows.get(M["reviewRowId"])
    if review_row is None or review_row["reviewer_disposition"] != M["reviewerDispositionBeforeAddendum"]:
        errors.append("reviewer-owned disposition missing or changed")

    if errors:
        print(f"errors={len(errors)}")
        for error in errors:
            print("ERROR:", error)
        return 1
    print(
        "candidate=" + commit,
        "tree=" + tree,
        "device=Mi A2/API29",
        "tests=1/1 passed",
        "iterations=5",
        "traces=5 verified",
        "API35=failed no frame timing slices",
        "reviewRow=Unresolved pending reassessment",
        "errors=0",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
