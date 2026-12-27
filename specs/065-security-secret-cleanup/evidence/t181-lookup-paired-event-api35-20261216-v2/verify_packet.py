#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import re
import subprocess
from collections import Counter
from pathlib import Path

COMMIT = "b557e3fb77d94e067648b0b6f5aa756ca71a7229"
TREE = "78e59f6867df76c68f38dca2b4c0459b5277ba8e"
EXPECTED_APK = "e5e5c02b3ede0add445e9c8d4f51d14f8499f7dddd8e39baa3ac5659d248144a"
ALLOWED = {
    "lookup_mapping": {"event", "process_session", "operation_cookie", "lookup_trace_cookie", "accepted"},
    "coroutine_resume": {"event", "process_session", "operation_cookie", "lookup_trace_cookie", "segment_cookie", "thread_id", "paired"},
    "coroutine_suspend": {"event", "process_session", "operation_cookie", "lookup_trace_cookie", "segment_cookie", "thread_id", "paired"},
    "lookup_terminal": {"event", "process_session", "operation_cookie", "lookup_trace_cookie", "outcome", "valid", "complete"},
}
EXPECTED_COUNTS = Counter({"lookup_mapping": 1, "coroutine_resume": 4, "coroutine_suspend": 4, "lookup_terminal": 1})


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def parse_event_log(text: str) -> list[dict[str, str]]:
    events = []
    for line in text.splitlines():
        if line.startswith("--------- beginning") or not line.strip():
            continue
        match = re.search(r"\bI ChimaliT062: (.+)$", line)
        if not match:
            raise ValueError(f"unexpected line in filtered logcat: {line}")
        event: dict[str, str] = {}
        for pair in match.group(1).split():
            if "=" not in pair:
                raise ValueError(f"malformed event token: {pair}")
            key, value = pair.split("=", 1)
            if key in event:
                raise ValueError(f"duplicate event field: {key}")
            event[key] = value
        kind = event.get("event")
        if kind not in ALLOWED:
            raise ValueError(f"unknown event kind: {kind}")
        if set(event) != ALLOWED[kind]:
            raise ValueError(f"unexpected field schema for {kind}: {sorted(event)}")
        if (event.get("process_session"), event.get("operation_cookie")) != ("synthetic-sink-privacy-probe", "840199"):
            raise ValueError("event did not match synthetic run identity")
        if not event.get("lookup_trace_cookie", "").isdigit() or int(event["lookup_trace_cookie"]) <= 0:
            raise ValueError("invalid lookup trace cookie")
        if kind in {"coroutine_resume", "coroutine_suspend"}:
            if not event.get("segment_cookie", "").isdigit() or not event.get("thread_id", "").isdigit():
                raise ValueError("invalid segment/thread correlation field")
            if event["paired"] != "true":
                raise ValueError("coroutine event was not paired")
        events.append(event)
    if Counter(e["event"] for e in events) != EXPECTED_COUNTS:
        raise ValueError("lookup event category counts differ from expected 1/4/4/1")
    resumes = {e["segment_cookie"] for e in events if e["event"] == "coroutine_resume"}
    suspends = {e["segment_cookie"] for e in events if e["event"] == "coroutine_suspend"}
    if resumes != suspends or len(resumes) != 4:
        raise ValueError("resume/suspend segment cookies are not paired")
    terminal = next(e for e in events if e["event"] == "lookup_terminal")
    if (terminal["outcome"], terminal["valid"], terminal["complete"]) != ("returned", "true", "true"):
        raise ValueError("terminal event is not a complete successful return")
    if next(e for e in events if e["event"] == "lookup_mapping")["accepted"] != "true":
        raise ValueError("lookup mapping was not accepted")
    return events


def verify_manifest(root: Path) -> None:
    listed: dict[str, str] = {}
    for line in (root / "SHA256SUMS.txt").read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        digest, rel = line.split("  ", 1)
        path = Path(rel)
        if path.is_absolute() or ".." in path.parts or rel in listed:
            raise ValueError(f"unsafe or duplicate manifest path: {rel}")
        listed[rel] = digest.lower()
    actual = {
        p.relative_to(root).as_posix()
        for p in root.rglob("*")
        if p.is_file() and p.name != "SHA256SUMS.txt" and "__pycache__" not in p.parts
    }
    if actual != set(listed):
        raise ValueError(f"manifest file set mismatch: missing={sorted(actual-set(listed))}, extra={sorted(set(listed)-actual)}")
    for rel, digest in listed.items():
        if sha((root / rel).read_bytes()) != digest:
            raise ValueError(f"manifest digest mismatch: {rel}")


def verify(root: Path, repo: Path) -> None:
    verify_manifest(root)
    if subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip() != COMMIT:
        raise ValueError("checkout commit mismatch")
    if subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{COMMIT}^{{tree}}"], text=True).strip() != TREE:
        raise ValueError("candidate tree mismatch")
    rows = list(csv.DictReader((root / "source-bindings.csv").open(encoding="utf-8-sig", newline="")))
    if len(rows) != 18:
        raise ValueError(f"expected 18 source inputs, found {len(rows)}")
    statuses = Counter(row["input_status"] for row in rows)
    if statuses != Counter({"tracked_at_candidate": 15, "untracked_test_input": 3}):
        raise ValueError(f"source input accounting mismatch: {statuses}")
    for row in rows:
        if row["candidate_commit"] != COMMIT or row["candidate_tree"] != TREE:
            raise ValueError("source binding identity mismatch")
        data = (root / row["snapshot_path"]).read_bytes()
        if sha(data) != row["sha256"]:
            raise ValueError(f"source snapshot digest mismatch: {row['repository_path']}")
        if row["input_status"] == "tracked_at_candidate":
            blob = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{COMMIT}:{row['repository_path']}"], text=True).strip()
            candidate = subprocess.check_output(["git", "-C", str(repo), "show", f"{COMMIT}:{row['repository_path']}"])
            if blob != row["git_blob"] or data != candidate:
                raise ValueError(f"tracked source differs from candidate: {row['repository_path']}")
        elif row["git_blob"]:
            raise ValueError(f"untracked test incorrectly has a Git blob: {row['repository_path']}")

    build = (root / "gradle-assemble-output.txt").read_text(encoding="utf-8-sig")
    if "BUILD SUCCESSFUL" not in build or "122 actionable tasks: 122 executed" not in build or ":feature:fido2:compileAndroidDeviceTest" not in build:
        raise ValueError("forced APK build is not demonstrated")
    if "Using Exploration 07 test application ID: com.chimali.fido2.traceprivacy.test" not in build:
        raise ValueError("isolated test application ID is not recorded")
    metadata = (root / "apk-output-metadata.json").read_text(encoding="utf-8-sig")
    if '"applicationId": "com.chimali.fido2.traceprivacy.test"' not in metadata:
        raise ValueError("APK output metadata app ID mismatch")
    for name in ("paired-event-instrumentation.txt", "lookup-trace-sink-instrumentation.txt"):
        report = (root / name).read_text(encoding="utf-8-sig")
        if "OK (1 test)" not in report or "FAILURES!!!" in report or "INSTRUMENTATION_STATUS_CODE: -4" in report:
            raise ValueError(f"test did not report exactly one pass: {name}")
        if "AssumptionViolatedException" in report or "INSTRUMENTATION_STATUS_CODE: -4" in report:
            raise ValueError(f"test was assumption-skipped: {name}")
    run_meta = (root / "run-metadata.txt").read_text(encoding="utf-8-sig")
    if "paired_exit_code=0" not in run_meta or "lookup_exit_code=0" not in run_meta:
        raise ValueError("instrumentation command exit codes are not recorded as successful")
    pair_source = (root / "inputs/feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportPairedEventDeviceTest.kt").read_text(encoding="utf-8")
    for assertion in (
        "retained request RP-ID owner must be zeroed",
        "retained decoded client-data hash must be zeroed",
        "retained candidate RP-ID owner must be zeroed",
    ):
        if assertion not in pair_source:
            raise ValueError(f"paired-event source lacks cleanup assertion: {assertion}")
    hashes = (root / "apk-installed-hash.txt").read_text(encoding="utf-8-sig").lower()
    if f"apk_sha256_local={EXPECTED_APK}" not in hashes or f"apk_sha256_installed={EXPECTED_APK}" not in hashes:
        raise ValueError("local and installed APK identities do not match the expected digest")
    device = (root / "device-preflight.txt").read_text(encoding="utf-8-sig")
    for needle in ("device=emulator-5554", "api_level=35", "abi=x86_64", "model=Android ATD built for x86_64"):
        if needle not in device:
            raise ValueError(f"missing device identity: {needle}")
    postflight = (root / "device-postflight.txt").read_text(encoding="utf-8-sig")
    if "package_path_result=" not in postflight or "uid=2000(shell)" not in postflight:
        raise ValueError("package removal or normal shell identity not recorded")
    events = parse_event_log((root / "lookup-tag-logcat.txt").read_text(encoding="utf-8-sig"))
    if len(events) != 10:
        raise ValueError("unexpected total lookup events")
    if (root / "lookup-trace.pftrace").stat().st_size <= 0:
        raise ValueError("raw Perfetto trace is empty")
    print("PASS: packet manifest, exact candidate source bindings, full untracked test accounting, APK identity, device test results, cleanup assertions, lookup event schemas and trace presence verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True, type=Path)
    args = parser.parse_args()
    verify(Path(__file__).resolve().parent, args.repository.resolve())
