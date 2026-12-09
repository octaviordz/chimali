import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
PACKET = HERE.parent
REPO = Path(r"D:\temp\chimali-sec065-remediation-ebbfcd")


def fail(message):
    raise SystemExit("FAIL: " + message)


def main():
    report = json.loads((HERE / "observation.json").read_text(encoding="utf-8-sig"))
    binding = json.loads((PACKET / "candidate-binding.json").read_text(encoding="utf-8-sig"))
    if report["candidateCommit"] != binding["candidate_commit"] or report["candidateTree"] != binding["candidate_tree"]:
        fail("candidate binding mismatch")
    actual_tree = subprocess.check_output(
        ["git", "-C", str(REPO), "rev-parse", binding["candidate_commit"] + "^{tree}"], text=True
    ).strip()
    if actual_tree != binding["candidate_tree"]:
        fail("candidate tree no longer resolves")
    if report["captureRun"] != binding["capture_run_id"] or report["trustedHarness"] != binding["trusted_harness_commit"]:
        fail("capture or harness binding mismatch")
    if (
        report["apkPackage"] != "com.chimali.diagnosticdebug"
        or report["apkApplicationId"] != report["apkPackage"]
        or report["apkBinaryRetained"] is not False
        or report["apkSha256"] != report["apkSha256RecheckedAfterDeviceRuns"]
        or not re.fullmatch(r"[0-9a-f]{64}", report["apkSha256"])
        or "BUILD SUCCESSFUL" not in report["buildResult"]
    ):
        fail("isolated APK identity or digest is invalid")
    if "No UI prompt" not in report["scope"] or "No UI prompt" not in (HERE / "README.md").read_text(encoding="utf-8"):
        fail("runtime scope limitations are missing")

    devices = {row["api"]: row for row in report["deviceRuns"]}
    if set(devices) != {29, 35}:
        fail("expected API 29 and API 35 runs")
    expected_grants = {
        29: {"android.permission.ACCESS_COARSE_LOCATION", "android.permission.ACCESS_FINE_LOCATION"},
        35: {
            "android.permission.BLUETOOTH_ADVERTISE",
            "android.permission.BLUETOOTH_CONNECT",
            "android.permission.BLUETOOTH_SCAN",
            "android.permission.POST_NOTIFICATIONS",
        },
    }
    for api, expected in expected_grants.items():
        row = devices[api]
        if row["freshInstall"] is not True or row["installOutput"] != "Performing Streamed Install\r\nSuccess":
            fail(f"API {api}: installation was not fresh and successful")
        grants = {item["permission"]: item for item in row["grantAttempts"]}
        if set(grants) != expected or any(item["exitCode"] != 0 for item in grants.values()):
            fail(f"API {api}: permission grants missing or failed")
        after = "\n".join(row["permissionRecordsAfter"])
        for permission in expected:
            if f"{permission}: granted=true" not in after:
                fail(f"API {api}: no granted=true record for {permission}")
        if row["uninstallExitCode"] != 0 or row["packagePresentAfterUninstall"] is not False:
            fail(f"API {api}: isolated package cleanup was not verified")
    api35_before = "\n".join(devices[35]["permissionRecordsBefore"])
    for permission in expected_grants[35]:
        if f"{permission}: granted=false" not in api35_before:
            fail(f"API 35: fresh-install denial missing for {permission}")
    api29_records = "\n".join(devices[29]["permissionRecordsAfter"])
    if "android.permission.ACCESS_FINE_LOCATION: granted=true" not in api29_records:
        fail("API 29: fine-location grant record missing")
    if "android.permission.ACCESS_COARSE_LOCATION: granted=true" not in api29_records:
        fail("API 29: coarse-location grant record missing")

    print("PASS: c716 identity; API 29/API 35 fresh install and explicit grant records; both isolated packages removed")


if __name__ == "__main__":
    main()
