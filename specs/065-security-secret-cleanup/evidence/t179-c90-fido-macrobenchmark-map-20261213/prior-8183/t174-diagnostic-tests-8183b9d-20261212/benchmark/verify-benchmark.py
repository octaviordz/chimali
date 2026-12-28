#!/usr/bin/env python3
"""Verify the exact-candidate API 29 benchmark pass and API 35 failure evidence."""
import json
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
api29 = HERE / "api29-mi-a2"
api35 = HERE / "api35-aosp-atd"

root = ET.parse(api29 / "result.xml").getroot()
assert tuple(int(root.attrib[k]) for k in ("tests", "failures", "errors", "skipped")) == (1, 0, 0, 0), root.attrib
suite = next(iter(root.iter("testsuite")))
assert float(suite.attrib["time"]) > 0
payload = json.loads((api29 / "benchmarkData.json").read_text(encoding="utf-8"))
assert payload["context"]["build"]["model"] == "Mi A2"
assert payload["context"]["build"]["version"]["sdk"] == 29
benchmark = payload["benchmarks"][0]
assert benchmark["name"] == "scrollCredentialList"
metrics = benchmark["metrics"]
assert metrics["frameCount"]["median"] == 172.0
assert len(metrics["frameCount"]["runs"]) == 5
sampled = benchmark["sampledMetrics"]["frameDurationCpuMs"]
assert round(sampled["P50"], 3) == 10.506
assert round(sampled["P90"], 3) == 24.626
assert round(sampled["P95"], 3) == 28.719
assert round(sampled["P99"], 3) == 250.030
assert len(list(api29.glob("*.perfetto-trace"))) == 5

root = ET.parse(api35 / "result.xml").getroot()
assert tuple(int(root.attrib[k]) for k in ("tests", "failures", "errors", "skipped")) == (1, 1, 0, 0), root.attrib
failure = root.find(".//failure")
assert failure is not None and "Observed no expect/actual slices in trace" in (failure.text or "")
summary = (api35 / "benchmark-summary.txt").read_text(encoding="utf-8")
assert "Observed no expect/actual slices in trace" in summary
assert not list(api35.glob("*.perfetto-trace")), "API 35 failed trace must not be represented as retained evidence"
print("PASS: API 29 1/1 and five trace metrics verified; API 35 1/1 failure and no-metrics limitation verified")
