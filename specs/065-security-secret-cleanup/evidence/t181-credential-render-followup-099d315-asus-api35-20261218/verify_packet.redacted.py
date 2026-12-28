from pathlib import Path
import csv, hashlib, re, sys, xml.etree.ElementTree as ET

root = Path(__file__).resolve().parent
errors = []
manifest = root / "SHA256SUMS.txt"
listed = set()
for line in manifest.read_text(encoding="utf-8-sig").splitlines():
    digest, rel = line.split("  ", 1)
    if rel in listed:
        errors.append(f"duplicate manifest member: {rel}")
    listed.add(rel)
    path = root / rel
    if not path.is_file():
        errors.append(f"missing file: {rel}")
    elif hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        errors.append(f"hash mismatch: {rel}")
actual = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and p.name != "SHA256SUMS.txt"}
if actual != listed:
    errors.append(f"manifest membership mismatch: missing={sorted(actual-listed)} extra={sorted(listed-actual)}")

commit = (root / "candidate-commit.txt").read_text().strip()
tree = (root / "candidate-tree.txt").read_text().strip()
if commit != "099d315f36e85ce55b224a3b1ffa3fe527c065b9" or tree != "5c0af14c44650e96a485fffaed195b3f8bb08163":
    errors.append("candidate identity mismatch")

with (root / "source-bindings.csv").open(encoding="utf-8-sig", newline="") as f:
    bindings = list(csv.DictReader(f))
if len(bindings) != 8 or len({r["path"] for r in bindings}) != 8:
    errors.append("expected eight unique source/build-input bindings")
tracked = 0
untracked = 0
for row in bindings:
    snap = root / "inputs" / Path(row["path"]).name
    if not snap.is_file() or hashlib.sha256(snap.read_bytes()).hexdigest() != row["sha256"]:
        errors.append(f"source snapshot SHA mismatch: {row['path']}")
    if row["worktree_state"] == "tracked":
        tracked += 1
        if not re.fullmatch(r"[0-9a-f]{40}", row["git_blob_at_HEAD"]):
            errors.append(f"invalid Git blob: {row['path']}")
    else:
        untracked += 1
        if row["git_blob_at_HEAD"]:
            errors.append(f"untracked input has a Git blob: {row['path']}")
if tracked != 6 or untracked != 2:
    errors.append(f"unexpected source binding states: tracked={tracked} untracked={untracked}")

xml = ET.parse(root / "test-result.xml").getroot()
if tuple(xml.get(k) for k in ("tests", "failures", "errors", "skipped")) != ("1", "0", "0", "0"):
    errors.append("JUnit must show 1 pass / 0 failures / 0 errors / 0 skips")
suite = xml.find(".//testsuite")
if suite is None or suite.get("name") != "com.chimali.fido2.presentation.management.CredentialListRenderBoundaryDeviceTest":
    errors.append("unexpected JUnit suite")
elif suite.find("properties/property[@name='device'][@value='[redacted-device]']") is None:
    errors.append("JUnit does not identify the ASUS serial")

measurement = (root / "frame-count.txt").read_text(encoding="utf-8-sig")
expected_fields = (
    "dataset_size=120",
    "initial_credential=credential-username-000|rp-000.render.example",
    "scrolled_credential=credential-username-060|rp-060.render.example",
    "device=ASUS_AI2302 sdk=35",
)
if any(value not in measurement for value in expected_fields):
    errors.append("frame artifact is missing expected dataset, identity or device values")
frame_match = re.search(r"frames_during_scroll_traversal=(\d+)", measurement)
if not frame_match or int(frame_match.group(1)) <= 0:
    errors.append("frame artifact does not report a positive frame count")
log = (root / "device-logcat.txt").read_text(encoding="utf-8-sig", errors="replace")
if "TestRunner: started: credentialListRendersAndScrollsLargeDatasetOnDevice" not in log or "TestRunner: finished: credentialListRendersAndScrollsLargeDatasetOnDevice" not in log:
    errors.append("test start/finish markers missing from device log")
if "T252_RENDER" not in log or frame_match and f"frames_during_scroll_traversal={frame_match.group(1)}" not in log:
    errors.append("device log does not corroborate the frame count")
if "credential-username-060|rp-060.render.example" not in log:
    errors.append("device log does not corroborate the scrolled identity pair")

apk = (root / "apk-provenance.txt").read_text(encoding="utf-8-sig")
local = re.search(r"(?im)^Local SHA-256:\s*([0-9a-f]{64})\s*$", apk)
installed = re.search(r"(?im)^Installed base\.apk SHA-256:\s*([0-9a-f]{64})\s*$", apk)
if not local or not installed or local.group(1) != installed.group(1):
    errors.append("local APK and installed base.apk digests are absent or differ")
if "ASUS AI2302" not in (root / "device-info.txt").read_text(encoding="utf-8-sig") or "API: 35" not in (root / "device-info.txt").read_text(encoding="utf-8-sig"):
    errors.append("device identity lacks ASUS/API 35")

template = list(csv.DictReader((root / "review-response-template.csv").open(encoding="utf-8-sig", newline="")))
if len(template) != 2 or {r["register"] for r in template} != {"T181", "T207"}:
    errors.append("review template must contain separate T181 and T207 scopes")
elif {r["candidate_commit"] for r in template} != {commit} or {r["candidate_tree"] for r in template} != {tree}:
    errors.append("review template candidate binding mismatch")

if errors:
    print("FAIL\n" + "\n".join(errors))
    sys.exit(1)
print(f"PASS: {len(listed)} manifest entries; 8 source bindings; candidate 099d315; ASUS/API 35 JUnit and frame measurement verified ({frame_match.group(1)} frames)")
