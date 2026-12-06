#!/usr/bin/env python3
"""Fail-closed source hash and usage-link check for candidate 01b1d8a."""
import hashlib
import json
import pathlib
import subprocess
import sys

PACKET = pathlib.Path(__file__).resolve().parent
REPO = PACKET.parents[3]
INVENTORY = PACKET / "t168-candidate-source-inventory-01b1d8a.json"
COMMIT = "01b1d8ac76f4be3e93498b2fcd1b8f995861d1ca"
TREE = "5e9342d1a4030efc643a985853cf1d85e5bce902"

def main() -> int:
    data = json.loads(INVENTORY.read_text(encoding="utf-8"))
    errors: list[str] = []
    actual_tree = subprocess.check_output(["git", "-C", str(REPO), "rev-parse", f"{COMMIT}^{{tree}}"], text=True).strip()
    if data.get("commit") != COMMIT or data.get("tree") != TREE or actual_tree != TREE:
        errors.append("candidate inventory commit/tree identity mismatch")
    files, usages = data.get("files", []), data.get("usages", [])
    paths = [entry.get("path", "") for entry in files]
    if len(files) != 731 or len(usages) != 637:
        errors.append(f"unexpected inventory shape: files={len(files)} usages={len(usages)}")
    if len(paths) != len(set(paths)):
        errors.append("duplicate source inventory paths")
    if len({entry.get("usage_id", "") for entry in usages}) != len(usages):
        errors.append("duplicate usage IDs")
    path_set = set(paths)
    for usage in usages:
        if usage.get("inventory_file") not in path_set:
            errors.append(f"missing inventory link for {usage.get('usage_id')}")
    request = "".join(f"{COMMIT}:{path}\n" for path in paths)
    proc = subprocess.run(["git", "-C", str(REPO), "cat-file", "--batch"], input=request.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if proc.returncode:
        errors.append(proc.stderr.decode(errors="replace"))
    else:
        raw, cursor = proc.stdout, 0
        for entry in files:
            end = raw.find(b"\n", cursor)
            if end < 0:
                errors.append("truncated git cat-file header"); break
            header = raw[cursor:end].decode("ascii", errors="replace").split(); cursor = end + 1
            if len(header) != 3 or header[1] != "blob":
                errors.append(f"missing candidate blob: {entry.get('path')}"); break
            size = int(header[2]); blob = raw[cursor:cursor+size]; cursor += size
            if raw[cursor:cursor+1] != b"\n":
                errors.append(f"truncated blob: {entry.get('path')}"); break
            cursor += 1
            if hashlib.sha256(blob).hexdigest() != entry.get("sha256"):
                errors.append(f"source hash mismatch: {entry.get('path')}")
    usage = next((u for u in usages if u.get("usage_id") == "U-VAULT-DETAIL-OWNER-TEST-001"), None)
    if not usage or COMMIT not in usage.get("revision", "") or "12/12 passed" not in usage.get("status", ""):
        errors.append("candidate-specific VaultDetailOwnershipTest mapping is missing")
    print(f"candidate={COMMIT} tree={actual_tree} files={len(files)} usages={len(usages)} errors={len(errors)}")
    for error in errors: print(error, file=sys.stderr)
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
