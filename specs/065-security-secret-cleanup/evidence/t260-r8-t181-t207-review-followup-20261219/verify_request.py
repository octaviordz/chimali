#!/usr/bin/env python3
"""Hash-only validation for the T260 T181/T207 R8 review follow-up."""

from __future__ import annotations

import argparse
import csv
import hashlib
import pathlib
import subprocess
import zipfile


ARCHIVE = "t181-production-r8-evidence-6bc58586-r2-20261219.zip"
ARCHIVE_SHA256 = "ba75ca7335c8c13ae4b338a38fdcdfc84a18c0566eb8b9938628f0a37aab4c7a"
FOLDER_MANIFEST_SHA256 = "fb2e3b0f655068f1bb08e811425e9061a90c016532523d53784a2443c96fa345"
EXPECTED_MANIFEST_ENTRIES = 15
CANDIDATE = "6bc58586fa92ef65ca798495268f2421deab24a5"
TREE = "eee83212ac76b1727cfa003a169216c8b679cfe0"
PARENT = "04afa4ca0975e0b218744989d800b4b2d386498a"
SOURCE_BLOBS = {
    "feature/fido2/proguard-rules.pro": "5c8fca0f619e49328e0a6021c931e0b7ed4a909c",
    "app/src/androidTest/kotlin/com/chimali/CredentialCryptoProviderTest.kt": "3d081bcffc2985f4e6b220f14b908a3dc4768f6a",
}
LEDGER_HASHES = {
    "t181-candidate-review-ledger-r12.csv": "6ab497ea4ec9300b4a289b3bc922f4e3d9fab5012b8595b23c8afb0a501bfe36",
    "t207-candidate-review-ledger-r12.csv": "51ac8b68614630d3436c08ad38fee34119cca36d614965d0cf9c163a55a665e9",
}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def verify_manifest(blob: zipfile.ZipFile, manifest_name: str, count: int) -> None:
    seen = 0
    names = set(blob.namelist())
    for line in blob.read(manifest_name).decode("utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        digest, name = line.split(None, 1)
        name = name.strip().lstrip("* ").replace("\\", "/")
        if name not in names:
            name = str(pathlib.PurePosixPath(manifest_name).parent / name)
        require(name in names, f"manifest member missing: {name}")
        require(sha(blob.read(name)).lower() == digest.lower(), f"manifest hash mismatch: {name}")
        seen += 1
    require(seen == count, f"expected {count} manifest entries, found {seen}")


def git(repo: pathlib.Path, *args: str) -> str:
    result = subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True)
    return result.stdout.strip()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", required=True, type=pathlib.Path)
    args = parser.parse_args()
    repo = args.repository.resolve()
    evidence = repo / "specs" / "065-security-secret-cleanup" / "evidence"
    request = pathlib.Path(__file__).resolve().parent
    packet_dir = evidence / "t181-production-r8-evidence-6bc58586-r2-20261219"
    archive = evidence / ARCHIVE
    sidecar = archive.with_suffix(archive.suffix + ".sha256")

    require(sha(archive.read_bytes()) == ARCHIVE_SHA256, "R8 archive hash mismatch")
    sidecar_text = sidecar.read_text(encoding="utf-8-sig").strip().split()
    require(sidecar_text and sidecar_text[0].lower() == ARCHIVE_SHA256, "R8 archive sidecar mismatch")
    folder_manifest = packet_dir / "SHA256SUMS.txt"
    require(sha(folder_manifest.read_bytes()) == FOLDER_MANIFEST_SHA256, "extracted folder manifest digest mismatch")
    with zipfile.ZipFile(archive) as z:
        require(z.testzip() is None, "R8 archive CRC failure")
        names = [n for n in z.namelist() if pathlib.PurePosixPath(n).name.lower() == "sha256sums.txt"]
        require(len(names) == 1, "R8 archive must contain one manifest")
        verify_manifest(z, names[0], EXPECTED_MANIFEST_ENTRIES)
    # Verify the extracted folder without invoking its PowerShell verifier, which runs dexdump.
    folder_rows = 0
    for line in folder_manifest.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        digest, relative = line.split(None, 1)
        target = packet_dir / relative.strip().lstrip("* ").replace("/", "\\")
        require(target.is_file(), f"extracted R8 evidence missing: {relative}")
        require(sha(target.read_bytes()).lower() == digest.lower(), f"extracted R8 hash mismatch: {relative}")
        folder_rows += 1
    require(folder_rows == EXPECTED_MANIFEST_ENTRIES, "extracted folder manifest entry count mismatch")

    require(git(repo, "show", "-s", "--format=%T", CANDIDATE) == TREE, "candidate tree mismatch")
    require(git(repo, "show", "-s", "--format=%P", CANDIDATE) == PARENT, "candidate parent mismatch")
    for path, expected in SOURCE_BLOBS.items():
        require(git(repo, "rev-parse", f"{CANDIDATE}:{path}") == expected, f"candidate source blob mismatch: {path}")

    ledger_dir = evidence / "t206-ta-t249-t258-t259-response-verification-20261219"
    for name, expected in LEDGER_HASHES.items():
        p = ledger_dir / name
        require(sha(p.read_bytes()) == expected, f"ledger hash mismatch: {name}")
        with p.open(newline="", encoding="utf-8-sig") as stream:
            rows = list(csv.DictReader(stream))
        key = next((k for k in rows[0] if k in ("review_item_id", "item_id")), None)
        require(key is not None, f"row key missing in {name}")
        matches = [row for row in rows if row[key] == "USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001"]
        require(len(matches) == 1, f"expected one canonical row in {name}")
        row = matches[0]
        status = row.get("latest_disposition", row.get("current_disposition"))
        require(status == "Unresolved", f"canonical row should remain Unresolved in {name}")

    with (request / "review-response-template.csv").open(newline="", encoding="utf-8-sig") as stream:
        response_rows = list(csv.DictReader(stream))
    require(len(response_rows) == 2, "response template must have exactly two decisions")
    require({r["register"] for r in response_rows} == {"T181", "T207"} and {r["task"] for r in response_rows} == {"T260"}, "response template must separate T181 and T207 under T260")
    require({r["candidate_commit"] for r in response_rows} == {CANDIDATE}, "response template candidate mismatch")
    require("does not answer this request" in (request / "reviewer-instructions.md").read_text(encoding="utf-8"), "scope separation note missing")

    print("PASS: R8 archive/sidecar/CRC/manifests (hash-only), candidate/tree/parent/source blobs, unchanged T181/T207 unresolved rows, and two separate response-template scopes. No DEX tool was run.")


if __name__ == "__main__":
    main()
