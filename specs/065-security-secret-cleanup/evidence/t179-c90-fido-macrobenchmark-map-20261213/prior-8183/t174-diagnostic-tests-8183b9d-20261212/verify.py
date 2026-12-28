#!/usr/bin/env python3
"""Verify isolated diagnostic sink test reports and source mapping for T174."""
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEVICES = {
    "TEST-Mi A2 - 10.xml": "Xiaomi Mi A2 / API 29 physical",
    "TEST-Nokia 5.4 - 12.xml": "Nokia 5.4 / API 33 physical",
    "TEST-sec065_candidate3b_aosp35(AVD) - 15.xml": "Android Test ATD / API 35 emulator",
}

def main():
    results = {}
    for variant in ("diagnosticDebug", "diagnosticRelease"):
        reports = []
        for filename, device in DEVICES.items():
            path = HERE / variant / filename
            root = ET.parse(path).getroot()
            if (int(root.attrib.get("tests", -1)), int(root.attrib.get("failures", 0)), int(root.attrib.get("errors", 0)), int(root.attrib.get("skipped", 0))) != (1, 0, 0, 0):
                raise SystemExit(f"unexpected result: {variant}/{filename}: {root.attrib}")
            suite = next(iter(root.iter("testsuite")), None)
            if suite is None or not suite.attrib.get("name", "").endswith("DirectFidoPerformanceLogcatPrivacyTest"):
                raise SystemExit(f"wrong test suite: {variant}/{filename}")
            reports.append({"file": f"{variant}/{filename}", "device": device, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "tests": 1, "failures": 0, "errors": 0, "skipped": 0})
        results[variant] = {"reports": reports, "totals": {"tests": len(reports), "failures": 0, "errors": 0, "skipped": 0}}
    overlay = []
    for filename, device in DEVICES.items():
        path = HERE / "overlay" / filename
        root = ET.parse(path).getroot()
        if (int(root.attrib.get("tests", -1)), int(root.attrib.get("failures", 0)), int(root.attrib.get("errors", 0)), int(root.attrib.get("skipped", 0))) != (2, 0, 0, 0):
            raise SystemExit(f"unexpected overlay result: {filename}: {root.attrib}")
        overlay.append({"file": f"overlay/{filename}", "device": DEVICES[filename], "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "tests": 2, "failures": 0, "errors": 0, "skipped": 0})
    results["shrunkDebugOverlay"] = {"suite": "AppShellWithOverlayTest", "reports": overlay, "totals": {"tests": 6, "failures": 0, "errors": 0, "skipped": 0}}
    host = []
    for path in sorted((HERE / "host").glob("TEST-*.xml")):
        root = ET.parse(path).getroot()
        host.append({"file": f"host/{path.name}", "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "tests": int(root.attrib.get("tests", 0)), "failures": int(root.attrib.get("failures", 0)), "errors": int(root.attrib.get("errors", 0)), "skipped": int(root.attrib.get("skipped", 0))})
    totals = {k: sum(row[k] for row in host) for k in ("tests", "failures", "errors", "skipped")}
    if (len(host), totals) != (4, {"tests": 14, "failures": 0, "errors": 0, "skipped": 0}):
        raise SystemExit(f"unexpected app host suite results: {len(host)} reports {totals}")
    results["shrunkDebugHost"] = {"suite": "testShrunkDebugUnitTest", "reports": host, "totals": totals}
    subprocess.check_call(["python", "-B", str(HERE.parents[0] / "t174-reconcile.py")], cwd=HERE.parents[3])
    (HERE / "manifest.json").write_text(json.dumps({"schema":"t174-diagnostic-tests-v1", "candidate":"8183b9d82ccbdf10c6b9038c3122b7ab11a9538c", "tree":"67efb19350ce8e2a4756e737172fd591515b3507", "runs":results}, indent=2)+"\n", encoding="utf-8")
    print("PASS: diagnostic sink 6/6, overlay 6/6, shrunkDebug host 14/14; all reports bound by SHA-256")

if __name__ == "__main__":
    main()
