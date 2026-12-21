from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "SHA256SUMS.txt"
SIDECAR = ROOT / "SHA256SUMS.txt.sha256"


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


files = sorted(
    path for path in ROOT.rglob("*")
    if path.is_file() and path not in {MANIFEST, SIDECAR}
)
lines = [f"{digest(path)}  {path.relative_to(ROOT).as_posix()}" for path in files]
MANIFEST.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
SIDECAR.write_text(f"{digest(MANIFEST)}  SHA256SUMS.txt\n", encoding="ascii", newline="\n")
print(f"R13 files={len(files)} manifest_sha256={digest(MANIFEST)}")
