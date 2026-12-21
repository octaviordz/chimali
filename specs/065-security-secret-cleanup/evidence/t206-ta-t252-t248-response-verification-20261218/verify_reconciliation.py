from __future__ import annotations

import hashlib
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
subprocess.check_call([sys.executable, str(root / "reconcile_reviews.py")])
manifest = root / "SHA256SUMS.txt"
entries: dict[str, str] = {}
for line in manifest.read_text(encoding="utf-8").splitlines():
    digest, relative = line.split("  ", 1)
    entries[relative] = digest
actual = {
    path.relative_to(root).as_posix()
    for path in root.rglob("*")
    if path.is_file() and path != manifest
}
if actual != set(entries):
    raise SystemExit(f"FAIL: manifest file set differs: missing={actual-set(entries)}, extra={set(entries)-actual}")
for relative, expected in entries.items():
    actual_digest = hashlib.sha256((root / relative).read_bytes()).hexdigest()
    if actual_digest != expected:
        raise SystemExit(f"FAIL: SHA-256 mismatch: {relative}")
print(f"PASS: {len(entries)} artifact hashes and reconciliation outputs verified")
