from __future__ import annotations

import csv
import hashlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


binding = json.loads((HERE / "binding.json").read_text(encoding="utf-8"))
execution = json.loads((HERE / "execution.json").read_text(encoding="utf-8"))
devices = json.loads((HERE / execution["device_inventory_path"]).read_text(encoding="utf-8"))
run_id = (HERE / "run-id.txt").read_text(encoding="ascii").strip()
require(binding["schema"] == "ChimaliT168MemoryTrimCallbackEvidenceV1", "unsupported schema")
require(binding["usage_id"] == "U-APP-SESSION-TRIM-001", "usage binding mismatch")
require(binding["candidate_commit"] == "fa7073bcfef3d70b720731574c7ea66fe7136f89", "candidate commit mismatch")
require(binding["candidate_tree"] == "1d9117eb965771fea0ee58748531e1aa35fb3f4f", "candidate tree mismatch")
require(binding["canonical_capture_run_id"] == "808f6e8c-bdcd-4805-afc1-49bc325d6a03", "canonical capture mismatch")
require(binding["supplemental_run_id"] == run_id == execution["run_id"], "supplemental run mismatch")
require(execution["candidate_commit"] == binding["candidate_commit"], "execution commit mismatch")
require(execution["candidate_tree"] == binding["candidate_tree"], "execution tree mismatch")
require(execution["canonical_capture_run_id"] == binding["canonical_capture_run_id"], "execution capture mismatch")
require(execution["exit_code"] == 0, "Gradle invocation did not succeed")
device_by_serial = {device["serial"]: device for device in devices}
require({x["serial"] for x in execution["results"]} == {"2ac6876", "emulator-5554"}, "device cohort mismatch")

manifest_path = HERE / "SHA256SUMS.txt"
listed: dict[str, str] = {}
for line in manifest_path.read_text(encoding="utf-8-sig").splitlines():
    if not line.strip():
        continue
    digest, name = line.split(None, 1)
    name = name.strip().lstrip("*")
    require(len(digest) == 64, "malformed checksum entry")
    require(name not in listed, "duplicate checksum entry")
    path = (HERE / name).resolve()
    require(HERE.resolve() in path.parents and path.is_file(), f"unsafe/missing file: {name}")
    listed[name] = digest.lower()
actual = {
    path.relative_to(HERE).as_posix()
    for path in HERE.rglob("*")
    if path.is_file() and path.name != "SHA256SUMS.txt"
}
require(actual == set(listed), "checksum inventory differs from files")
for name, digest in listed.items():
    require(sha(HERE / name) == digest, f"checksum mismatch: {name}")

transcript = HERE / execution["gradle_transcript"]["path"]
require(sha(transcript) == execution["gradle_transcript"]["sha256"], "transcript digest mismatch")
output = transcript.read_text(encoding="utf-8", errors="replace")
require("BUILD SUCCESSFUL" in output, "Gradle transcript lacks successful completion")
require(":app:connectedShrunkDebugAndroidTest" in output, "expected test task absent from transcript")
require(
    any("class=com.chimali.WalletSessionMemoryPressureCallbackTest" in argument for argument in execution["arguments"]),
    "test class filter absent from invocation record",
)

expected_test = (
    f"{binding['test_class']}#{binding['test_method']}"
)
for result in execution["results"]:
    report = HERE / result["path"]
    require(sha(report) == result["sha256"], f"report digest mismatch: {result['path']}")
    root = ET.parse(report).getroot()
    for field in ("tests", "failures", "errors", "skipped"):
        require(int(root.attrib.get(field, "0")) == result[field], f"{field} mismatch: {result['path']}")
    cases = [
        f"{case.attrib.get('classname', '')}#{case.attrib.get('name', '')}"
        for case in root.iter("testcase")
    ]
    require(cases == [expected_test], f"unexpected test cases: {result['path']}")
    suites = list(root.iter("testsuite"))
    device_names = [
        prop.attrib.get("value", "")
        for suite in suites
        for prop in suite.findall("./properties/property[@name='device']")
    ]
    require(result["serial"] in device_names, f"device mismatch: {result['path']}")
    device = device_by_serial.get(result["serial"])
    require(device is not None, f"device inventory missing: {result['serial']}")
    require(int(device["sdk"]) == result["api"], f"API level mismatch: {result['serial']}")
    require(device["model"] == result["device"], f"device model mismatch: {result['serial']}")

for source in binding["source_snapshots"]:
    path = HERE / "sources" / source["path"]
    data = path.read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    require(blob == source["git_blob"], f"Git blob mismatch: {source['path']}")
    require(sha(path) == source["sha256"], f"source digest mismatch: {source['path']}")

print("PASS: checksums; candidate/capture/run bindings; source blobs; two-device callback reports; successful Gradle transcript")
