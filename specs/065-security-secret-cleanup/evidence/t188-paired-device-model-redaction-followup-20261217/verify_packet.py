from __future__ import annotations

import argparse
import hashlib
import pathlib
import subprocess
import xml.etree.ElementTree as ET


ROOT = pathlib.Path(__file__).resolve().parent
COMMIT = "a1e48ff3e248ef841e744df1e2ea57a92aac147a"
TREE = "c69607259ee8c5bad5a5cd8d989f09daf3ea61a9"
PARENT = "3bd71ccc3762bb93deb7cd1f6723ad8152c3a30e"
SOURCES = {
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/PairedDevice.kt": "source/PairedDevice.kt",
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/model/PairedDeviceModelPrivacyTest.kt": "source/PairedDeviceModelPrivacyTest.kt",
}


def fail(message: str) -> None:
    raise SystemExit("FAIL: " + message)


def digest(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


manifest = ROOT / "SHA256SUMS.txt"
if not manifest.is_file():
    fail("SHA256SUMS.txt missing")
entries: dict[str, str] = {}
for line in manifest.read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    parts = line.split("  ", 1)
    if len(parts) != 2 or len(parts[0]) != 64 or parts[1] in entries:
        fail("malformed or duplicate manifest entry: " + line)
    entries[parts[1]] = parts[0].lower()
actual_files = {
    path.relative_to(ROOT).as_posix()
    for path in ROOT.rglob("*")
    if path.is_file() and path.name != "SHA256SUMS.txt"
}
if set(entries) != actual_files:
    fail(f"manifest file set differs: expected {sorted(actual_files)}, got {sorted(entries)}")
for name, expected in entries.items():
    if digest(ROOT / name) != expected:
        fail("manifest hash mismatch: " + name)

for git_path, local_path in SOURCES.items():
    if not (ROOT / local_path).is_file():
        fail("source snapshot missing: " + local_path)

xml_path = ROOT / "evidence/TEST-com.chimali.fido2.domain.model.PairedDeviceModelPrivacyTest.xml"
suite = ET.parse(xml_path).getroot()
if tuple(suite.attrib.get(key) for key in ("tests", "failures", "errors", "skipped")) != ("1", "0", "0", "0"):
    fail("JUnit summary is not 1/0/0/0")
if not any("toString redacts paired host identity" in case.attrib.get("name", "") for case in suite.findall("testcase")):
    fail("expected marker-redaction test case missing")

parser = argparse.ArgumentParser()
parser.add_argument("--repository")
args = parser.parse_args()
if args.repository:
    repo = pathlib.Path(args.repository)

    def git(*arguments: str) -> str:
        return subprocess.check_output(["git", "-C", str(repo), *arguments], text=True).strip()

    if git("rev-parse", f"{COMMIT}^{{commit}}") != COMMIT:
        fail("candidate commit is unavailable")
    if git("show", "-s", "--format=%T", COMMIT) != TREE:
        fail("candidate tree mismatch")
    if git("show", "-s", "--format=%P", COMMIT) != PARENT:
        fail("candidate parent mismatch")
    changed = set(git("diff-tree", "--no-commit-id", "--name-only", "-r", COMMIT).splitlines())
    if changed != set(SOURCES):
        fail("candidate commit does not contain exactly the reviewed source and test")
    for git_path, local_path in SOURCES.items():
        committed = subprocess.check_output(["git", "-C", str(repo), "show", f"{COMMIT}:{git_path}"])
        if hashlib.sha256(committed).hexdigest() != digest(ROOT / local_path):
            fail("candidate source snapshot differs from Git blob: " + git_path)
        if git("rev-parse", f"HEAD:{git_path}") != git("rev-parse", f"{COMMIT}:{git_path}"):
            fail("current checkout source differs from the reviewed candidate: " + git_path)

print("PASS: packet hashes, candidate identity, source blobs, current-source continuity and JUnit report verified")
