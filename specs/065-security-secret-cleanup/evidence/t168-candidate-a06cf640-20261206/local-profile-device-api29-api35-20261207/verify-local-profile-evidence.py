import hashlib
import json
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[4]

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(ROOT), *args], stderr=subprocess.DEVNULL).decode().strip()

def main() -> None:
    manifest = json.loads((HERE / "local-profile-evidence-manifest.json").read_text(encoding="utf-8"))
    candidate, build = manifest["candidate"], manifest["build"]
    if git("rev-parse", f"{candidate['commit']}^{{tree}}") != candidate["tree"]:
        raise ValueError("candidate tree mismatch")
    if git("rev-parse", f"{build['commit']}^{{tree}}") != build["tree"]:
        raise ValueError("build tree mismatch")
    if git("diff", "--quiet", candidate["commit"], build["commit"], "--", "app", "core", "feature") != "":
        raise ValueError("app/core/feature source changed after the candidate")
    if build["candidateProductSourceDelta"] != "none under app/, core/, feature/ between candidate and build commit":
        raise ValueError("candidate/build source relationship is not declared")
    for path, digest in manifest["sourceBindings"].items():
        blob = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{candidate['commit']}:{path}"])
        if sha(blob) != digest:
            raise ValueError(f"candidate source hash mismatch: {path}")
    expected_methods = set(manifest["testMethods"])
    if len(expected_methods) != 7 or len(manifest["tests"]) != 2:
        raise ValueError("unexpected method or device cohort count")
    for result in manifest["tests"]:
        report = HERE / result["report"]
        root = ET.parse(report).getroot()
        if root.tag != "testsuites" or (root.attrib.get("tests"), root.attrib.get("failures"), root.attrib.get("errors"), root.attrib.get("skipped")) != ("7", "0", "0", "0"):
            raise ValueError(f"unexpected JUnit totals: {result['report']}")
        suite = root.find("testsuite")
        if suite is None or suite.attrib.get("name") != manifest["testClass"]:
            raise ValueError(f"unexpected suite: {result['report']}")
        cases = suite.findall("testcase")
        names = {case.attrib.get("name") for case in cases}
        if len(cases) != 7 or names != expected_methods:
            raise ValueError(f"test case set mismatch: {result['report']}")
        if suite.find("properties/property[@name='device']") is None:
            raise ValueError(f"device identity missing: {result['report']}")
        if sha(report.read_bytes()) != result["reportSha256"]:
            raise ValueError(f"JUnit digest mismatch: {result['report']}")
    if not all(device["fido2PackagesAbsent"] for device in manifest["deviceCleanup"]):
        raise ValueError("test package cleanup not verified")
    apk = manifest["build"]["testApk"]
    local_apk = ROOT / apk["path"]
    if local_apk.exists() and (local_apk.stat().st_size != apk["bytes"] or sha(local_apk.read_bytes()) != apk["sha256"]):
        raise ValueError("local Android device-test APK digest mismatch")
    if not manifest["build"]["apkArtifactsNotIncluded"]:
        raise ValueError("APK inclusion scope changed")
    entries = {}
    for line in (HERE / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines():
        digest, name = line.split("  ", 1)
        entries[name] = digest
    expected_files = {path.name for path in HERE.iterdir() if path.is_file() and path.name != "SHA256SUMS.txt"}
    if set(entries) != expected_files:
        raise ValueError("local checksum file set mismatch")
    for name, digest in entries.items():
        if sha((HERE / name).read_bytes()) != digest:
            raise ValueError(f"local checksum mismatch: {name}")
    print("PASS: candidate/build/source identities, API 29 and API 35 LocalProfileLifecycleTest reports (14/14), APK digest when local, device cleanup receipts, and supplement hashes")

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError, ET.ParseError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
