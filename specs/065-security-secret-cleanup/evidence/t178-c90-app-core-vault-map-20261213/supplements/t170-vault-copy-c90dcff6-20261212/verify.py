from __future__ import annotations
import hashlib, json, subprocess, sys
from pathlib import Path
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
EXPECTED_COMMIT = "c90dcff66996510ae0f74a2b2fbf94654fe0fc55"
EXPECTED_TREE = "fac6ddcd75d9f2b6b84023a50e7e010af0a956e2"
SOURCE = REPO / "feature/vault/src/androidTest/java/com/chimali/feature/vault/ui/VaultListScreenTest.kt"
EXPECTED_SOURCE_HASH = "1077b9719c730925f7315d2abd785ca673bead6062b6395832a285342b372506"

def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)

commit = subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "HEAD"], text=True).strip()
tree = subprocess.check_output(["git", "-C", str(REPO), "rev-parse", "HEAD^{tree}"], text=True).strip()
if commit != EXPECTED_COMMIT or tree != EXPECTED_TREE:
    fail(f"candidate mismatch: {commit} / {tree}")
if sha(SOURCE) != EXPECTED_SOURCE_HASH:
    fail("candidate test-source hash mismatch")

manifest = HERE / "SHA256SUMS.txt"
for line in manifest.read_text(encoding="utf-8-sig").splitlines():
    if not line.strip():
        continue
    expected, rel = line.split("  ", 1)
    path = HERE / rel
    if not path.is_file() or sha(path) != expected.lower():
        fail(f"hash mismatch: {rel}")

expected_test = "passwordDetailMarksAndAttemptsForegroundCleanupAfterThirtySeconds"
for rel in ("api29-mi-a2-vault-copy.xml", "api35-atd-vault-copy.xml"):
    root = ET.parse(HERE / rel).getroot()
    suites = [root] if root.tag == "testsuite" else list(root.findall("testsuite"))
    if sum(int(s.attrib.get("tests", "0")) for s in suites) != 1:
        fail(f"unexpected test count in {rel}")
    if sum(int(s.attrib.get("failures", "0")) for s in suites) != 0 or sum(int(s.attrib.get("errors", "0")) for s in suites) != 0:
        fail(f"test failure recorded in {rel}")
    cases = [case for suite in suites for case in suite.findall("testcase")]
    if len(cases) != 1 or cases[0].attrib.get("name") != expected_test:
        fail(f"expected focused test absent from {rel}")

for rel in ("api29-mi-a2-status.json", "api35-sharing-on-status.json"):
    data = json.loads((HERE / rel).read_text(encoding="utf-8-sig"))
    if data.get("candidate") != EXPECTED_COMMIT or data.get("tree") != EXPECTED_TREE:
        fail(f"candidate identity missing from {rel}")
    if "observer_expected_token" in (HERE / rel).read_text(encoding="utf-8-sig"):
        fail(f"raw token field retained in {rel}")
print("PASS: candidate/tree, source, 2 focused XML reports, 2 sanitized receipts, and artifact hashes verified")

