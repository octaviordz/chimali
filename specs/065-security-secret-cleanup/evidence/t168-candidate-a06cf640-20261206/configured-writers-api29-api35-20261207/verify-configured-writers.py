from __future__ import annotations
import hashlib, json, pathlib, subprocess, sys, xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[4]

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(ROOT), *args], stderr=subprocess.DEVNULL).decode().strip()

def main() -> None:
    manifest = json.loads((HERE / "configured-writers-manifest.json").read_text(encoding="utf-8"))
    candidate = manifest["candidate"]
    build = manifest["build"]
    if git("rev-parse", f"{candidate['commit']}^{{tree}}") != candidate["tree"]:
        raise ValueError("candidate commit/tree mismatch")
    if git("rev-parse", f"{build['commit']}^{{tree}}") != build["tree"]:
        raise ValueError("build commit/tree mismatch")
    if git("diff", "--quiet", candidate["commit"], build["commit"], "--", "app", "core", "feature") != "":
        raise ValueError("candidate/build app, core, or feature source differs")
    if build["candidateProductSourceDelta"] != "none under app/, core/, feature/ between candidate and build commit":
        raise ValueError("candidate/build source relationship is not declared")
    for path, digest in manifest["sourceBindings"].items():
        source = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{candidate['commit']}:{path}"])
        if sha(source) != digest:
            raise ValueError(f"candidate source hash mismatch: {path}")
    expected = {
        ("diagnosticDebug", "api29-mia2"),
        ("diagnosticDebug", "api35-atd"),
        ("diagnosticRelease", "api29-mia2"),
        ("diagnosticRelease", "api35-atd"),
    }
    actual = set()
    required_methods = {
        "configuredWritersRedactSyntheticValuesAndOmitThrowableDetails",
        "configuredFileWriterRotationAndFallbackOmitSyntheticValuesAndFailures",
    }
    for test in manifest["tests"]:
        key = (test["variant"], test["device"])
        actual.add(key)
        if (test["tests"], test["failures"], test["errors"], test["skipped"]) != (2, 0, 0, 0):
            raise ValueError(f"unexpected test totals: {test['report']}")
        root = ET.parse(HERE / test["report"]).getroot()
        if (root.attrib.get("tests"), root.attrib.get("failures"), root.attrib.get("errors"), root.attrib.get("skipped")) != ("2", "0", "0", "0"):
            raise ValueError(f"failed JUnit report: {test['report']}")
        suites = list(root) if root.tag == "testsuites" else [root]
        cases = [case for suite in suites for case in suite.findall("testcase")]
        got = {case.attrib.get("name") for case in cases if case.attrib.get("classname") == "com.chimali.security.ConfiguredFidoDiagnosticPrivacyTest"}
        if got != required_methods or len(cases) != 2:
            raise ValueError(f"unexpected test methods: {test['report']}")
        if sha((HERE / test["report"]).read_bytes()) != test["reportSha256"]:
            raise ValueError(f"report hash mismatch: {test['report']}")
    if actual != expected:
        raise ValueError("expected four variant/device cohorts")
    for artifact in build["apkSha256"].values():
        path = ROOT / artifact["path"]
        if path.exists() and (path.stat().st_size != artifact["bytes"] or sha(path.read_bytes()) != artifact["sha256"]):
            raise ValueError(f"local APK mismatch: {artifact['path']}")
    if not manifest["build"]["apkArtifactsNotIncluded"]:
        raise ValueError("APK inclusion scope changed")
    for device in manifest["deviceCleanup"]:
        for package in device["packages"]:
            if not package["pmPathAbsent"] or not package["exactPmListAbsent"]:
                raise ValueError("diagnostic package cleanup not verified")
    sums = {}
    for line in (HERE / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines():
        digest, name = line.split("  ", 1)
        sums[name] = digest
    files = {path.name for path in HERE.iterdir() if path.is_file() and path.name != "SHA256SUMS.txt"}
    if set(sums) != files:
        raise ValueError("checksum file set mismatch")
    for name, digest in sums.items():
        if sha((HERE / name).read_bytes()) != digest:
            raise ValueError(f"checksum mismatch: {name}")
    print("PASS: candidate/build identities, configured-writer sources, four JUnit reports (8/8 tests), APK digests when local, package cleanup receipts, and supplement checksums")

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError, ET.ParseError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
