#!/usr/bin/env python3
"""Verify the T173 focused Android instrumentation reports."""
import hashlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEVICE = HERE / "device"
EXPECTED = {
    "user-verification": ("UserVerificationServiceDeviceTest", 2),
    "authentication-prompt": ("AuthenticationPromptScreenTest", 7),
    "registration-prompt": ("RegistrationPromptScreenTest", 8),
}
DEVICES = {
    "TEST-Mi A2 - 10.xml": "Xiaomi Mi A2 / API 29 physical",
    "TEST-Nokia 5.4 - 12.xml": "Nokia 5.4 / API 33 physical",
    "TEST-sec065_candidate3b_aosp35(AVD) - 15.xml": "Android Test ATD / API 35 emulator",
}

def main():
    manifest = {"schema": "t173-fido-device-tests-v1", "runs": {}}
    for folder, (suite_name, expected_count) in EXPECTED.items():
        reports = []
        for name, device in DEVICES.items():
            path = DEVICE / folder / name
            if not path.is_file():
                raise SystemExit(f"missing report: {path}")
            root = ET.parse(path).getroot()
            if int(root.attrib.get("tests", -1)) != expected_count or any(int(root.attrib.get(k, 0)) for k in ("failures", "errors", "skipped")):
                raise SystemExit(f"unexpected test result: {path.name}: {root.attrib}")
            if not any(t.attrib.get("classname", "").endswith(suite_name) for t in root.iter("testcase")):
                raise SystemExit(f"suite mismatch in {path}")
            reports.append({"file": f"device/{folder}/{name}", "device": device, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "tests": expected_count, "failures": 0, "errors": 0, "skipped": 0})
        manifest["runs"][folder] = {"suite": suite_name, "reports": reports, "totalTests": expected_count * len(DEVICES)}
    (HERE / "device-test-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print("PASS: three focused suites on API 29/33/35; 51 cases; zero failures, errors or skips")

if __name__ == "__main__":
    main()
