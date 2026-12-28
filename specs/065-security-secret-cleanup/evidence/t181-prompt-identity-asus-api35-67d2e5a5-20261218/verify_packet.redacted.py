from pathlib import Path
import csv, hashlib, re, sys, xml.etree.ElementTree as ET

root = Path(__file__).resolve().parent
errors = []
manifest = root / "SHA256SUMS.txt"
listed = set()
for line in manifest.read_text(encoding="utf-8-sig").splitlines():
    expected, rel = line.split("  ", 1)
    if rel in listed:
        errors.append(f"duplicate manifest path: {rel}")
    listed.add(rel)
    path = root / rel
    if not path.is_file():
        errors.append(f"missing: {rel}")
    elif hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        errors.append(f"hash mismatch: {rel}")
actual = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and p.name != "SHA256SUMS.txt"}
if actual != listed:
    errors.append(f"manifest membership mismatch: missing={sorted(actual-listed)} extra={sorted(listed-actual)}")

rows = list(csv.DictReader((root / "source-bindings.csv").open(encoding="utf-8-sig", newline="")))
if len(rows) != 10 or len({r["path"] for r in rows}) != 10:
    errors.append("expected ten unique source/build input bindings")
for row in rows:
    snap = root / "inputs" / Path(row["path"]).name
    if not snap.is_file() or hashlib.sha256(snap.read_bytes()).hexdigest() != row["sha256"]:
        errors.append(f"source snapshot mismatch: {row['path']}")
    if row["worktree_state"] == "tracked" and not re.fullmatch(r"[0-9a-f]{40}", row["git_blob_at_HEAD"]):
        errors.append(f"invalid HEAD blob binding: {row['path']}")
    if row["worktree_state"] != "tracked" and row["git_blob_at_HEAD"]:
        errors.append(f"untracked input unexpectedly has a HEAD blob: {row['path']}")

expected = {
    "com.chimali.fido2.presentation.ui.BiometricPromptComponentIdentityBoundaryDeviceTest": "promptReceivesCurrentIdentityAndCancelsWhenIdentityChangesOrComponentDisposes",
    "com.chimali.fido2.presentation.ui.RegistrationPromptSystemCallbackDeviceTest": "delayedCallbackFromCancelledPromptKeepsReplacementPromptOwnedAndCarriesOldId",
}
xml = ET.parse(root / "test-result.xml").getroot()
if tuple(xml.get(k) for k in ("tests", "failures", "errors", "skipped")) != ("2", "0", "0", "0"):
    errors.append("JUnit aggregate is not 2 pass / 0 fail / 0 error / 0 skip")
found = {}
for suite in xml.findall(".//testsuite"):
    name = suite.get("name")
    cases = suite.findall("testcase")
    if name in expected and len(cases) == 1 and cases[0].get("name") == expected[name]:
        found[name] = True
    else:
        errors.append(f"unexpected JUnit suite or case: {name}")
    if suite.find("properties/property[@name='device'][@value='[redacted-device]']") is None:
        errors.append(f"missing expected ASUS serial in JUnit suite: {name}")
if set(found) != set(expected):
    errors.append("expected two named test suites")

for fn, marker in (("biometric-test-logcat.txt", "promptReceivesCurrentIdentityAndCancelsWhenIdentityChangesOrComponentDisposes"),
                   ("registration-test-logcat.txt", "delayedCallbackFromCancelledPromptKeepsReplacementPromptOwnedAndCarriesOldId")):
    data = (root / fn).read_text(encoding="utf-8-sig", errors="replace")
    if marker not in data or "TestRunner: finished" not in data:
        errors.append(f"missing test start/finish markers in {fn}")

apk_record = (root / "apk-hash.txt").read_text(encoding="utf-8-sig")
if not re.search(r"(?im)^Hash\s*:\s*[0-9A-F]{64}\s*$", apk_record):
    errors.append("APK SHA-256 record malformed")
if "[redacted-device]" not in (root / "device-info.txt").read_text(encoding="utf-8-sig"):
    errors.append("device identity record missing expected serial")

if errors:
    print("FAIL")
    print("\n".join(errors))
    sys.exit(1)
print(f"PASS: {len(listed)} manifest entries; 10 source bindings; 2 ASUS/API 35 suites passed; zero skips/failures")
