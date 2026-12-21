from __future__ import annotations

import hashlib
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PACKET_DIR = HERE / "t207-mapping-review-packet-r13"
PACKET_ZIP = HERE / "t207-mapping-review-packet-r13.zip"
FILES = [
    "README.md",
    "reviewer-instructions-t207-r13.md",
    "review-response-template-t207-r13.csv",
    "t207-candidate-specific-overlay-r13.csv",
    "t207-mapping-crosswalk-r13.csv",
    "verification-and-reconciliation-r13.md",
    "approval-route-assessment.md",
    "review-response.csv",
    "rationale.md",
    "reviewer-SHA256SUMS.txt",
]


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main() -> None:
    PACKET_DIR.mkdir(exist_ok=True)
    stale_script = PACKET_DIR / "verify_r13.py"
    if stale_script.exists():
        stale_script.unlink()
    for name in FILES:
        (PACKET_DIR / name).write_bytes((HERE / name).read_bytes())
    manifest = "".join(f"{digest(PACKET_DIR / name)}  {name}\n" for name in sorted(FILES))
    (PACKET_DIR / "SHA256SUMS.txt").write_text(manifest, encoding="utf-8", newline="\n")
    with zipfile.ZipFile(PACKET_ZIP, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for path in sorted(PACKET_DIR.iterdir()):
            info = zipfile.ZipInfo(path.name, date_time=(2026, 12, 20, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=6)
    with zipfile.ZipFile(PACKET_ZIP) as archive:
        assert archive.testzip() is None
    sidecar = f"{digest(PACKET_ZIP)}  {PACKET_ZIP.name}\n"
    PACKET_ZIP.with_suffix(".zip.sha256").write_text(sidecar, encoding="ascii", newline="\n")
    print(f"PASS: {len(FILES)} payload hashes and review ZIP CRC")
    print(f"packet={PACKET_ZIP}")
    print(f"sha256={digest(PACKET_ZIP)}")


if __name__ == "__main__":
    main()
