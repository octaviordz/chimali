#!/usr/bin/env python3
"""Verify the T260 successor runtime review packet without running build/DEX tools."""
from __future__ import annotations
import argparse, hashlib, subprocess, sys, zipfile
from pathlib import Path

CANDIDATE = "0083f39dbed8e97ce46216a518c3b9829a1fa10d"
TREE = "8c2c7f96c1785a25970fbe778199ecb56476cfd0"
PRIOR = "prior-inputs/t260-runtime-review-packet-6bc58586-20261220.zip"
PRIOR_SHA = "bc75d2e6897e71e1aa8af5363c45b90141ab540fc1a360195bd06292110abae9"
APP_SHA = "EAEA1D88F1C50E33CE707D085DB7FDA6487B69779C635BC21A9DABDFFFA5F76F"
TEST_SHA = "53E54A0C8386B3BF632187F565FC2AC1A79D957DD390BE603E914556912E9463"
CERT_SHA = "2920f63fc75149da9b70b4d94a97e558c66ec4e4be09354c4dc2f8e56dd08f3e"
BLOBS = {
    "source/BouncyCastleLoader.kt": "e0fe4f8b165ebde5373ab5fbcbffa80da658fefa",
    "source/ProductionProviderRegistrationTest.kt": "b57a1c5aae1d7d17f17977686ee6feb4c1b11c77",
}

def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def fail(message: str) -> None:
    raise SystemExit("FAIL: " + message)

ap = argparse.ArgumentParser()
ap.add_argument("--repository", type=Path, help="Git checkout containing the bound candidate")
args = ap.parse_args()
root = Path(__file__).resolve().parent
manifest = root / "SHA256SUMS.txt"
if not manifest.is_file():
    fail("missing SHA256SUMS.txt")
expected = {}
for line in manifest.read_text(encoding="utf-8-sig").splitlines():
    if not line.strip():
        continue
    digest, sep, name = line.partition("  ")
    if not sep or len(digest) != 64 or name in expected:
        fail("malformed or duplicate manifest entry")
    expected[name.replace("\\", "/")] = digest.lower()
actual = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and p.name != "SHA256SUMS.txt"}
if actual != set(expected):
    fail(f"manifest file set differs (missing={sorted(set(expected)-actual)}, extra={sorted(actual-set(expected))})")
for name, digest in expected.items():
    if sha(root / Path(name)) != digest:
        fail(f"SHA-256 mismatch: {name}")
prior = root / Path(PRIOR)
if sha(prior) != PRIOR_SHA:
    fail("preserved 6bc prior packet SHA-256 mismatch")
with zipfile.ZipFile(prior) as z:
    if z.testzip() is not None:
        fail("preserved 6bc prior packet CRC failure")
# The full output and artifact hashes must agree with the recorded result.
run = (root / "runtime/device-instrumentation-output-0083f39d.txt").read_text(encoding="utf-8-sig")
if "OK (5 tests)" not in run or "INSTRUMENTATION_CODE: -1" not in run:
    fail("successor instrumentation output lacks the 5-test completion receipt")
hashes = (root / "runtime/installed-hash-comparison-0083f39d.txt").read_text(encoding="utf-8-sig").upper()
for value in (APP_SHA, TEST_SHA):
    if hashes.count(value) < 2:
        fail("built/installed APK hash equality not recorded")
identity = (root / "runtime/apk-identity-and-signatures-0083f39d.txt").read_text(encoding="utf-8-sig").lower()
if APP_SHA.lower() not in identity or TEST_SHA.lower() not in identity or CERT_SHA not in identity:
    fail("APK identity/certificate binding missing")
if "android:targetpackage(0x01010021)=\"com.chimali\"" not in identity:
    fail("test APK target package is not bound to com.chimali")
independent = (root / "runtime/apk-independent-inspection-20261220.txt").read_text(encoding="utf-8-sig").lower()
if independent.count("signer #1 certificate sha-256 digest: " + CERT_SHA) < 2:
    fail("independent apksigner output does not confirm both APK certificates")
if "android:targetpackage(0x01010021)=\"com.chimali\"" not in independent:
    fail("independent manifest inspection does not confirm test target package")
marker = (root / "runtime/provider-branch-marker-0083f39d.txt").read_text(encoding="utf-8-sig")
if "synthetic-sentinel:bc-absent" not in marker:
    fail("expected synthetic provider branch marker absent")
for p in root.rglob("*"):
    if p.is_file() and p.suffix.lower() in {".jks", ".keystore", ".p12", ".pfx", ".pem", ".key"}:
        fail("private-key-like file included")
if args.repository:
    repo = args.repository.resolve()
    def git(*cmd: str) -> str:
        return subprocess.check_output(["git", "-C", str(repo), *cmd], text=True, stderr=subprocess.STDOUT).strip()
    if git("rev-parse", CANDIDATE) != CANDIDATE:
        fail("candidate commit unavailable in supplied repository")
    if git("rev-parse", f"{CANDIDATE}^{{tree}}") != TREE:
        fail("candidate tree mismatch")
    for rel, blob in BLOBS.items():
        snap = root / Path(rel)
        got = git("hash-object", str(snap))
        if got != blob:
            fail(f"source snapshot blob mismatch: {rel}")
        # Verify the exact committed path object as well.
        src = "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/crypto/BouncyCastleLoader.kt" if rel.endswith("BouncyCastleLoader.kt") else "app/src/androidTest/kotlin/com/chimali/ProductionProviderRegistrationTest.kt"
        if git("rev-parse", f"{CANDIDATE}:{src}") != blob:
            fail(f"candidate source binding mismatch: {src}")
print(f"PASS: {len(expected)} packet files, preserved 6bc archive CRC/SHA, successor runtime receipts, APK/cert/target bindings" + (", Git commit/tree/source blobs" if args.repository else ""))
