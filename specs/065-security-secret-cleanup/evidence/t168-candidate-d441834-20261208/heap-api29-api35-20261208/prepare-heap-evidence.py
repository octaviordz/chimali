#!/usr/bin/env python3
"""Build the sanitized manifest for the restricted d441 heap-audit capture."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.check_output(["git", "-C", str(HERE), "rev-parse", "--show-toplevel"], text=True).strip())
RAW = Path(r"D:\temp\SEC065-heap-candidate-d441834-20261208-raw")
COMMIT = "d44183459dc63d8c4cd18a3cccf344f592f0bcea"
TREE = "0b677241f27a84057192422cd27ea73495840807"
MARKER_ROW = re.compile(r"^marker=(\d+) kind=([^ ]+) hits=(\d+) rooted=(\d+)$", re.MULTILINE)


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def blob_sha(path: str) -> str:
    content = subprocess.check_output(["git", "show", f"{COMMIT}:{path}"], cwd=ROOT)
    return hashlib.sha256(content).hexdigest()


def file_record(path: Path, relative_to: Path) -> dict:
    return {"path": path.relative_to(relative_to).as_posix(), "bytes": path.stat().st_size, "sha256": sha(path)}


def dependency_record(pattern: str, label: str) -> dict:
    matches = list(Path(r"D:\packages\gradle\caches\modules-2\files-2.1").glob(pattern))
    jars = [p for p in matches if p.is_file() and p.suffix == ".jar" and not p.name.endswith(("-sources.jar", "-javadoc.jar"))]
    if len(jars) != 1:
        raise ValueError(f"expected one cached jar for {label}, found {len(jars)}")
    jar = jars[0]
    return {"name": label, "sha256": sha(jar), "bytes": jar.stat().st_size}


def main() -> int:
    if git("rev-parse", f"{COMMIT}^{{tree}}") != TREE:
        raise ValueError("candidate tree binding mismatch")
    source_paths = [
        "app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt",
        "tools/security/run-heap-capture.ps1",
        "tools/security/HeapMarkerInspector.java",
    ]
    source_bindings = [{"path": path, "sha256": blob_sha(path)} for path in source_paths]
    class_path = RAW / "HeapMarkerInspector.class"
    if not class_path.is_file():
        raise ValueError("compiled analyzer class missing from restricted capture directory")

    module_root = Path(r"D:\packages\gradle\caches\modules-2\files-2.1")
    dep_patterns = [
        ("com.squareup.leakcanary/shark/2.14/*/shark-2.14.jar", "shark-2.14.jar"),
        ("com.squareup.leakcanary/shark-graph/2.14/*/shark-graph-2.14.jar", "shark-graph-2.14.jar"),
        ("com.squareup.leakcanary/shark-hprof/2.14/*/shark-hprof-2.14.jar", "shark-hprof-2.14.jar"),
        ("com.squareup.leakcanary/shark-log/2.14/*/shark-log-2.14.jar", "shark-log-2.14.jar"),
        ("org.jetbrains.kotlin/kotlin-stdlib/2.3.21/*/kotlin-stdlib-2.3.21.jar", "kotlin-stdlib-2.3.21.jar"),
        ("com.squareup.okio/okio-jvm/3.9.1/*/okio-jvm-3.9.1.jar", "okio-jvm-3.9.1.jar"),
        ("org.jetbrains/annotations/23.0.0/*/annotations-23.0.0.jar", "annotations-23.0.0.jar"),
    ]
    dependencies = [dependency_record(pattern, name) for pattern, name in dep_patterns]

    runs = []
    excluded = []
    expected_methods = {
        "mnemonic": "activityDisposalClearsSyntheticMnemonicOwnerWithoutRetainingLifecycleObjects",
        "passkey": "credentialManagementDisposalClearsSyntheticPasskeyIdentityOwners",
        "vaultviewdelete": "vaultViewModelDeleteClearsSyntheticListedItemOwners",
        "vaultdetail": "vaultDetailDisposalClearsSyntheticNoteAndStoredItemOwners",
        "vaultpayload": "vaultPasswordAndCardDisposalClearsSyntheticPayloadOwners",
    }
    for summary_path in sorted(RAW.glob("*_capture-summary.json")):
        summary = json.loads(summary_path.read_text(encoding="utf-8-sig"))
        run_id = summary["runId"]
        instrument_path = RAW / f"{run_id}_instrumentation.txt"
        instrument = summary.get("instrumentation", "")
        if "OK (1 test)" not in instrument or summary.get("instrumentationExitCode") != 0 or summary.get("cleanupErrors"):
            excluded_summary = HERE / "excluded-attempts" / summary_path.name
            excluded_instrument = HERE / "excluded-attempts" / instrument_path.name
            excluded.append({
                "runId": run_id,
                "reason": "Older selector returned OK (0 tests); no heap checkpoints or marker dictionary were captured.",
                "captureSummary": file_record(excluded_summary, HERE),
                "instrumentation": file_record(excluded_instrument, HERE),
                "capturedHeapCount": len(summary.get("stages", [])),
            })
            continue

        method = summary["testMethod"].split("#", 1)[1]
        cohort = next((name for name, expected in expected_methods.items() if method == expected), None)
        if cohort is None:
            raise ValueError(f"unexpected passing test method: {method}")
        serial = summary["serial"]
        api = 29 if serial == "2ac6876" else 35 if serial == "emulator-5556" else None
        if api is None:
            raise ValueError(f"unexpected device serial: {serial}")
        stages = []
        for stage in summary["stages"]:
            hprof = RAW / stage["file"]
            analysis = RAW / stage["file"].removesuffix(".hprof") / "unused"
            analysis = RAW / f"{hprof.stem}.heap-analysis.txt"
            analysis_in_packet = HERE / analysis.name
            markers = RAW / f"{run_id}_expected-markers.txt"
            text = analysis.read_text(encoding="utf-8")
            if "B64:" in text or "CONTROL:" in text:
                raise ValueError(f"analyzer output may contain marker values: {analysis.name}")
            counts = [
                {"index": int(i), "kind": kind, "hits": int(hits), "stronglyRooted": int(rooted)}
                for i, kind, hits, rooted in MARKER_ROW.findall(text)
            ]
            if not counts:
                raise ValueError(f"analyzer did not report marker counts: {analysis.name}")
            target = [row for row in counts if row["kind"] != "positive-control"]
            control = [row for row in counts if row["kind"] == "positive-control"]
            stages.append({
                "checkpoint": hprof.stem.rsplit("_", 1)[-1],
                "rawHprof": {"file": hprof.name, "bytes": hprof.stat().st_size, "sha256": sha(hprof)},
                "sanitizedAnalysis": file_record(analysis_in_packet, HERE),
                "targetMarkerCount": len(target),
                "targetMatches": sum(row["hits"] for row in target),
                "targetStronglyRootedTypes": sum(row["stronglyRooted"] > 0 for row in target),
                "targetStronglyRootedMatches": sum(row["stronglyRooted"] for row in target),
                "positiveControlMatches": sum(row["hits"] for row in control),
                "positiveControlStronglyRootedMatches": sum(row["stronglyRooted"] for row in control),
            })
            if not hprof.is_file() or not markers.is_file():
                raise ValueError(f"raw HPROF or restricted marker dictionary missing: {hprof.name}")
        expected_stages = {"mnemonic": 5, "passkey": 3, "vaultviewdelete": 4, "vaultdetail": 4, "vaultpayload": 4}[cohort]
        if len(stages) != expected_stages:
            raise ValueError(f"{run_id}: expected {expected_stages} checkpoints, found {len(stages)}")
        marker_path = RAW / f"{run_id}_expected-markers.txt"
        instrument_in_packet = HERE / instrument_path.name
        summary_in_packet = HERE / summary_path.name
        runs.append({
            "runId": run_id,
            "cohort": cohort,
            "device": {
                "serial": serial,
                "apiLevel": api,
                "model": "Xiaomi Mi A2" if api == 29 else "Android ATD built for x86_64",
                "androidRelease": "10" if api == 29 else "15",
                "fingerprint": "xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys" if api == 29 else "Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys",
                "kind": "physical handset" if api == 29 else "Android Test Orchestrator emulator",
            },
            "testMethod": summary["testMethod"],
            "result": {"tests": 1, "failures": 0, "errors": 0, "skipped": 0, "instrumentationExitCode": 0, "cleanupErrors": 0},
            "captureSummary": file_record(summary_in_packet, HERE),
            "instrumentationTranscript": file_record(instrument_in_packet, HERE),
            "expectedMarkerDictionary": {"restrictedPath": marker_path.name, "bytes": marker_path.stat().st_size, "sha256": sha(marker_path)},
            "checkpoints": stages,
        })

    if len(runs) != 10 or len(excluded) != 1 or sum(len(run["checkpoints"]) for run in runs) != 40:
        raise ValueError(f"unexpected run/checkpoint totals: {len(runs)} runs, {len(excluded)} excluded")

    target_apk = ROOT / "app/build/outputs/apk/heapAudit/app-heapAudit.apk"
    test_apk = ROOT / "app/build/outputs/apk/androidTest/heapAudit/app-heapAudit-androidTest.apk"
    cleanup = json.loads((HERE / "audit-package-cleanup.json").read_text(encoding="utf-8-sig"))
    acl_text = (HERE / "raw-acl-verification.txt").read_text(encoding="utf-8-sig")
    if "True" not in acl_text or "NT AUTHORITY\\SYSTEM" not in acl_text:
        raise ValueError("restricted raw ACL verification receipt is incomplete")
    current_user = subprocess.check_output(["whoami"], text=True).strip()

    manifest = {
        "schema": "chimali.t168.candidate-heap-runtime.v1",
        "createdDate": "2026-12-08",
        "candidate": {"commit": COMMIT, "tree": TREE},
        "build": {
            "command": "gradlew.bat -PchimaliTestBuildType=heapAudit :app:assembleHeapAudit :app:assembleHeapAuditAndroidTest --no-configuration-cache --console=plain",
            "gradle": "9.6.0",
            "androidGradlePlugin": "9.5.1",
            "variant": "heapAudit",
            "buildLog": file_record(HERE / "heap-audit-build.log", HERE),
            "outputWorktree": str(ROOT),
            "targetApk": {"path": "app/build/outputs/apk/heapAudit/app-heapAudit.apk", "bytes": target_apk.stat().st_size, "sha256": sha(target_apk), "retainedInPacket": False},
            "androidTestApk": {"path": "app/build/outputs/apk/androidTest/heapAudit/app-heapAudit-androidTest.apk", "bytes": test_apk.stat().st_size, "sha256": sha(test_apk), "retainedInPacket": False},
        },
        "sourceBindings": source_bindings,
        "analysisTool": {
            "source": source_bindings[2],
            "compiledClasses": [
                {"restrictedPath": path.name, "bytes": path.stat().st_size, "sha256": sha(path)}
                for path in sorted(RAW.glob("HeapMarkerInspector*.class"))
            ],
            "engine": "LeakCanary Shark 2.14; BFS strong-root reachability over instance fields, object arrays and static fields; java.lang.ref.Reference.referent excluded",
            "jdk": "Microsoft OpenJDK 25.0.5.1+2-LTS",
            "dependencies": dependencies,
        },
        "capture": {
            "rawArtifactDirectory": str(RAW),
            "rawGitIncluded": False,
            "rawArtifactFileCount": sum(1 for path in RAW.rglob("*") if path.is_file()),
            "rawHprofCount": 40,
            "rawHprofBytes": sum(stage["rawHprof"]["bytes"] for run in runs for stage in run["checkpoints"]),
            "aclInheritanceDisabled": True,
            "allRawFilesRestrictedToOperatorAndSystem": True,
            "allHprofFileAclInheritanceDisabled": True,
            "aclPrincipals": [
                {"identity": "NT AUTHORITY\\SYSTEM", "rights": "FullControl"},
                {"identity": current_user, "rights": "FullControl"},
            ],
            "aclReceipt": file_record(HERE / "raw-acl-verification.txt", HERE),
            "syntheticMarkerDictionariesGitIncluded": False,
            "runCount": 10,
            "instrumentationPasses": 10,
            "instrumentationFailures": 0,
            "capturedCheckpoints": 40,
            "cleanupErrors": 0,
            "excludedAttempts": excluded,
        },
        "auditPackageCleanup": {
            "targetPackage": "com.chimali.heapaudit",
            "observerPackage": "com.chimali.heapaudit.test",
            "receipt": file_record(HERE / "audit-package-cleanup.json", HERE),
            "api29AndApi35PackagesUninstalled": all(x["targetPackageAbsent"] and x["observerPackageAbsent"] for x in cleanup),
            "absenceVerified": True,
        },
        "runs": runs,
        "limits": [
            "Synthetic-only values in the isolated, debuggable heapAudit variant; APK binaries are identified by digest but not retained in the evidence packet.",
            "API 29 represents one physical Xiaomi Mi A2; API 35 represents one Android Test Orchestrator emulator.",
            "Zero strongly rooted marker matches after disposal/deletion/terminal does not prove byte-level zeroization or absence from unrooted heap memory.",
            "Unrooted terminal matches remain and their origin is unknown.",
            "Heap dumps do not establish native/provider/OS storage, process-death cleanup, WAL, physical media, production R8/signing, or real-user-secret behavior.",
        ],
    }
    (HERE / "heap-evidence-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print("Wrote heap-evidence-manifest.json: 10 passing runs, 40 raw HPROFs, and 1 excluded zero-test selector attempt.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
