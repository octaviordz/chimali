#!/usr/bin/env python3
"""Rebind the unchanged source/usage inventory paths to the exact T168 candidate."""
import hashlib, json, pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parents[4]
PACKET = pathlib.Path(__file__).resolve().parent
COMMIT = "a06cf6400fae57c991cbf2a4be97ded66fce269f"
TREE = "aeed8e59a53375f9da513773564584bb4ac2cd26"
path = PACKET / "t168-candidate-source-inventory-a06cf640.json"
data = json.loads(path.read_text(encoding="utf-8"))
data["commit"], data["tree"] = COMMIT, TREE
for entry in data["files"]:
    blob = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{COMMIT}:{entry['path']}"])
    entry["sha256"] = hashlib.sha256(blob).hexdigest()
path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
print(f"candidate={COMMIT} tree={TREE} files={len(data['files'])} usages={len(data['usages'])}")
