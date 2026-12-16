from __future__ import annotations
import argparse, hashlib, pathlib, subprocess, sys, xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent
COMMIT = "a1e48ff3e248ef841e744df1e2ea57a92aac147a"
TREE = "c69607259ee8c5bad5a5cd8d989f09daf3ea61a9"
EXPECTED = {
    "README.md": "",
    "reviewer-instructions.md": "",
    "candidate.patch": "",
    "review-response-template.csv": "",
    "test-execution.md": "",
    "source/PairedDevice.kt": "ae8c511e186dd385986a0d6a93241c59a64ed662735d0604b488ffaaa0c148c4",
    "source/PairedDeviceModelPrivacyTest.kt": "8086a1b89fb40dea70f5681f4072c0c66fc880c0c0ce5e23b2b6b476054e8eab",
    "evidence/TEST-com.chimali.fido2.domain.model.PairedDeviceModelPrivacyTest.xml": "45c3a978da211245c3f33766f6feafee10644ded881146e0b84b2b33e52757db",
}

def digest(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def fail(message: str) -> None:
    raise SystemExit("FAIL: " + message)

manifest = ROOT / "SHA256SUMS.txt"
if not manifest.is_file():
    fail("SHA256SUMS.txt missing")
manifest_rows = {}
for line in manifest.read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    parts = line.split("  ", 1)
    if len(parts) != 2 or len(parts[0]) != 64:
        fail("malformed manifest row: " + line)
    manifest_rows[parts[1]] = parts[0].lower()
expected_names = set(EXPECTED) | {"verify_review_packet.py"}
if set(manifest_rows) != expected_names:
    fail(f"manifest path set mismatch: expected {sorted(expected_names)}, got {sorted(manifest_rows)}")
for name, expected_hash in manifest_rows.items():
    path = ROOT / name
    if not path.is_file() or digest(path) != expected_hash:
        fail("missing or mismatched manifest file: " + name)
for name, expected_hash in EXPECTED.items():
    if expected_hash and digest(ROOT / name) != expected_hash:
        fail("candidate-bound file digest mismatch: " + name)

xml_path = ROOT / "evidence/TEST-com.chimali.fido2.domain.model.PairedDeviceModelPrivacyTest.xml"
suite = ET.parse(xml_path).getroot()
if (suite.attrib.get("tests"), suite.attrib.get("failures"), suite.attrib.get("errors"), suite.attrib.get("skipped")) != ("1", "0", "0", "0"):
    fail("JUnit summary is not 1/0/0/0")
if not any(c.attrib.get("name", "").startswith("toString redacts paired host identity") for c in suite.findall("testcase")):
    fail("expected redaction test case missing")

parser = argparse.ArgumentParser()
parser.add_argument("--repository")
args = parser.parse_args()
if args.repository:
    repo = pathlib.Path(args.repository)
    def git(*argv: str) -> str:
        return subprocess.check_output(["git", "-C", str(repo), *argv], text=True).strip()
    if git("rev-parse", "--verify", f"{COMMIT}^{{commit}}") != COMMIT:
        fail("candidate commit is unavailable in repository")
    if git("rev-parse", f"{COMMIT}^{{tree}}") != TREE:
        fail("candidate tree mismatch")
    paths = git("diff-tree", "--no-commit-id", "--name-only", "-r", COMMIT).splitlines()
    required = {
        "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/PairedDevice.kt",
        "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/model/PairedDeviceModelPrivacyTest.kt",
    }
    if set(paths) != required:
        fail("candidate commit path set differs from the two reviewed files")
    for path, local in [
        ("feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/PairedDevice.kt", "source/PairedDevice.kt"),
        ("feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/model/PairedDeviceModelPrivacyTest.kt", "source/PairedDeviceModelPrivacyTest.kt"),
    ]:
        committed = subprocess.check_output(["git", "-C", str(repo), "show", f"{COMMIT}:{path}"])
        if hashlib.sha256(committed).hexdigest() != digest(ROOT / local):
            fail("committed source differs from packet snapshot: " + path)
    print("PASS: packet, candidate commit/tree, exact delta and committed source blobs verified")
else:
    print("PASS: packet manifest, candidate-bound source snapshots and JUnit report verified")
