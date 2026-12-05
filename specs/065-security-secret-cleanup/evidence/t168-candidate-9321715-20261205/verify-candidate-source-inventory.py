#!/usr/bin/env python3
"""Fail-closed source hash and usage-link verification for candidate 9321715."""

import hashlib
import json
import pathlib
import subprocess
import sys


PACKET = pathlib.Path(__file__).resolve().parent
REPO = PACKET.parents[3]
INVENTORY = PACKET / "t168-candidate-source-inventory-9321715.json"
COMMIT = "93217150a2639b59cfc425922eb9e28996c28bf0"
TREE = "ff52d8c8c27220b4bf4e83778bf36a0fea4824b5"


def main() -> int:
    data = json.loads(INVENTORY.read_text(encoding="utf-8"))
    errors: list[str] = []
    actual_tree = subprocess.check_output(
        ["git", "-C", str(REPO), "rev-parse", f"{COMMIT}^{{tree}}"], text=True
    ).strip()
    if data.get("commit") != COMMIT or data.get("tree") != TREE or actual_tree != TREE:
        errors.append("candidate inventory commit/tree identity mismatch")

    files = data.get("files", [])
    usages = data.get("usages", [])
    paths = [entry.get("path", "") for entry in files]
    if len(files) != 731 or len(usages) != 637:
        errors.append(f"unexpected inventory shape: files={len(files)} usages={len(usages)}")
    if len(paths) != len(set(paths)):
        errors.append("duplicate source inventory file paths")
    path_set = set(paths)
    usage_ids = [entry.get("usage_id", "") for entry in usages]
    if len(usage_ids) != len(set(usage_ids)):
        errors.append("duplicate source inventory usage IDs")
    for usage in usages:
        if usage.get("inventory_file") not in path_set:
            errors.append(f"missing inventory file link: {usage.get('usage_id')}")

    requests = "".join(f"{COMMIT}:{path}\n" for path in paths)
    proc = subprocess.run(
        ["git", "-C", str(REPO), "cat-file", "--batch"],
        input=requests.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if proc.returncode:
        errors.append(proc.stderr.decode("utf-8", errors="replace"))
    else:
        raw = proc.stdout
        cursor = 0
        for entry in files:
            newline = raw.find(b"\n", cursor)
            if newline < 0:
                errors.append("truncated git cat-file header")
                break
            header = raw[cursor:newline].decode("ascii", errors="replace").split()
            cursor = newline + 1
            if len(header) != 3 or header[1] != "blob":
                errors.append(f"missing candidate source blob: {entry.get('path')}")
                break
            size = int(header[2])
            blob = raw[cursor : cursor + size]
            cursor += size
            if raw[cursor : cursor + 1] != b"\n":
                errors.append(f"truncated candidate source blob: {entry.get('path')}")
                break
            cursor += 1
            if hashlib.sha256(blob).hexdigest() != entry.get("sha256"):
                errors.append(f"source SHA-256 mismatch: {entry.get('path')}")

    updated_test = next(
        (u for u in usages if u.get("usage_id") == "U-VAULT-LIST-CLEANUP-TEST-001"), None
    )
    if not updated_test or COMMIT not in updated_test.get("revision", ""):
        errors.append("new VaultViewModel deletion test usage is not candidate-bound")
    if not updated_test or "successful delete erases" not in updated_test.get("status", ""):
        errors.append("new VaultViewModel deletion assertion is missing from inventory status")

    print(f"candidate={COMMIT} tree={actual_tree} files={len(files)} usages={len(usages)} errors={len(errors)}")
    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
