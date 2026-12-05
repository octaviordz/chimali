#!/usr/bin/env python3
"""Verify every supplemental inventory source hash against its exact Git candidate."""

import hashlib
import json
import pathlib
import subprocess
import sys


ROOT = pathlib.Path(__file__).resolve().parents[4]
INVENTORY = pathlib.Path(__file__).with_name("t168-candidate-source-inventory-2cf0a99.json")


def main() -> int:
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
    commit = inventory["commit"]
    tree = subprocess.check_output(
        ["git", "-C", str(ROOT), "rev-parse", f"{commit}^{{tree}}"], text=True
    ).strip()
    errors = []
    if tree != inventory["tree"]:
        errors.append("candidate tree does not match inventory identity")
    paths = [item["path"] for item in inventory["files"]]
    if len(paths) != len(set(paths)):
        errors.append("duplicate inventory paths")
    path_set = set(paths)
    for usage in inventory["usages"]:
        if usage["inventory_file"] not in path_set:
            errors.append(f"usage path missing from inventory: {usage['usage_id']}")
    if "macrobenchmark" not in inventory["modules"]:
        errors.append("macrobenchmark module is missing")
    if any(path.startswith("feature/fido2/src/macrobenchmark/") for path in paths):
        errors.append("historical macrobenchmark path remains")

    file_by_path = {item["path"]: item for item in inventory["files"]}
    expected_rationale_fragments = {
        "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/LocalProfileLifecycleTest.kt": "seven passing LocalProfileLifecycleTest cases on API 35 ATD",
        "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/PrfKeyDerivationZeroingTest.kt": "PrfExtensionOutput.clear()",
    }
    for path, fragment in expected_rationale_fragments.items():
        if fragment not in file_by_path.get(path, {}).get("rationale", ""):
            errors.append(f"candidate-specific source rationale missing or inaccurate: {path}")

    usage_by_id = {item["usage_id"]: item for item in inventory["usages"]}
    expected_usage_status = {
        "U-FIDO-LOCAL-PROFILE-DB-TEST-001": "all seven LocalProfileLifecycleTest cases passing",
        "U-FIDO-PRF-DERIVATION-TEST-OWNER-001": "single synthetic cleanup test passing",
    }
    for usage_id, fragment in expected_usage_status.items():
        usage = usage_by_id.get(usage_id, {})
        if commit not in usage.get("revision", "") or fragment not in usage.get("status", ""):
            errors.append(f"candidate-specific usage reassessment missing or stale: {usage_id}")

    requests = "".join(f"{commit}:{path}\n" for path in paths).encode("utf-8")
    proc = subprocess.run(
        ["git", "-C", str(ROOT), "cat-file", "--batch"],
        input=requests,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if proc.returncode:
        errors.append(proc.stderr.decode("utf-8", errors="replace"))
    else:
        data = proc.stdout
        cursor = 0
        for entry in inventory["files"]:
            end = data.find(b"\n", cursor)
            if end < 0:
                errors.append("truncated cat-file header")
                break
            header = data[cursor:end].decode("ascii", errors="replace").split()
            cursor = end + 1
            if len(header) != 3 or header[1] != "blob":
                errors.append(f"missing candidate blob: {entry['path']}")
                break
            size = int(header[2])
            blob = data[cursor : cursor + size]
            cursor += size
            if cursor >= len(data) or data[cursor : cursor + 1] != b"\n":
                errors.append(f"truncated blob: {entry['path']}")
                break
            cursor += 1
            digest = hashlib.sha256(blob).hexdigest()
            if digest != entry["sha256"]:
                errors.append(f"source hash mismatch: {entry['path']}")

    print(
        f"candidate={commit} tree={tree} files={len(paths)} usages={len(inventory['usages'])} errors={len(errors)}"
    )
    for error in errors:
        print(error, file=sys.stderr)
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())

