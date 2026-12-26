#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, hashlib, re, subprocess
from collections import Counter, defaultdict
from pathlib import Path

COMMIT = "b557e3fb77d94e067648b0b6f5aa756ca71a7229"
TREE = "78e59f6867df76c68f38dca2b4c0459b5277ba8e"
TEST_PATH = "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/util/performance/LookupTraceSinkPrivacyDeviceTest.kt"
TEST_SHA = "b57911fbba2f2ff782db815681321f11f459faa5a661bc7230466dbb76b05370"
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
        if line.startswith("--------- beginning"):
            continue
        if not line.strip():
            continue
        match = re.search(r"\bI ChimaliT062: (.+)$", line)
        if not match:
            raise ValueError(f"unexpected line in filtered logcat: {line}")
        pairs = match.group(1).split()
        event: dict[str, str] = {}
        for pair in pairs:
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
        if event.get("process_session") != "synthetic-sink-privacy-probe" or event.get("operation_cookie") != "840199":
            raise ValueError("event did not match the synthetic run identity")
        if not event.get("lookup_trace_cookie", "").isdigit() or int(event["lookup_trace_cookie"]) <= 0:
            raise ValueError("invalid lookup trace cookie")
        if kind in {"coroutine_resume", "coroutine_suspend"}:
            if not event.get("segment_cookie", "").isdigit() or not event.get("thread_id", "").isdigit():
                raise ValueError("invalid segment/thread correlation field")
            if event["paired"] != "true":
                raise ValueError("coroutine event was not paired")
        events.append(event)
    counts = Counter(event["event"] for event in events)
    if counts != EXPECTED_COUNTS:
        raise ValueError(f"event counts differ: {counts}")
    resumes = {e["segment_cookie"] for e in events if e["event"] == "coroutine_resume"}
    suspends = {e["segment_cookie"] for e in events if e["event"] == "coroutine_suspend"}
    if resumes != suspends or len(resumes) != 4:
        raise ValueError("resume and suspend segment cookies are not paired")
    terminal = next(e for e in events if e["event"] == "lookup_terminal")
    if (terminal["outcome"], terminal["valid"], terminal["complete"]) != ("returned", "true", "true"):
        raise ValueError("terminal event is not a complete successful return")
    if next(e for e in events if e["event"] == "lookup_mapping")["accepted"] != "true":
        raise ValueError("lookup mapping was not accepted")
    return events


def verify_manifest(root: Path) -> None:
    manifest = root / "SHA256SUMS.txt"
    listed = {}
    for line in manifest.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        digest, rel = line.split("  ", 1)
        path = Path(rel)
        if path.is_absolute() or ".." in path.parts or rel in listed:
            raise ValueError(f"unsafe or duplicate manifest path: {rel}")
        listed[rel] = digest.lower()
    actual = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and p.name != "SHA256SUMS.txt" and "__pycache__" not in p.parts}
    if set(listed) != actual:
        raise ValueError(f"manifest file set mismatch; missing={sorted(actual-set(listed))}, extra={sorted(set(listed)-actual)}")
    for rel, expected in listed.items():
        if sha((root / rel).read_bytes()) != expected:
            raise ValueError(f"manifest digest mismatch: {rel}")


def verify(root: Path, repo: Path) -> None:
    verify_manifest(root)
    commit = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
    tree = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{COMMIT}^{{tree}}"], text=True).strip()
    if commit != COMMIT or tree != TREE:
        raise ValueError(f"checkout identity mismatch: {commit}/{tree}")
    bindings = list(csv.DictReader((root / "source-bindings.csv").open(encoding="utf-8-sig", newline="")))
    if len(bindings) != 6:
        raise ValueError(f"expected six source bindings, got {len(bindings)}")
    for row in bindings:
        if row["candidate_commit"] != COMMIT or row["candidate_tree"] != TREE:
            raise ValueError("source binding candidate identity mismatch")
        snapshot = root / row["snapshot_path"]
        data = snapshot.read_bytes()
        if sha(data) != row["sha256"]:
            raise ValueError(f"source snapshot digest mismatch: {row['repository_path']}")
        if row["input_status"] == "tracked_at_candidate":
            expected = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{COMMIT}:{row['repository_path']}"], text=True).strip()
            candidate_bytes = subprocess.check_output(["git", "-C", str(repo), "show", f"{COMMIT}:{row['repository_path']}"])
            if row["git_blob"] != expected or data != candidate_bytes:
                raise ValueError(f"committed source binding mismatch: {row['repository_path']}")
        elif row["repository_path"] == TEST_PATH and row["input_status"] == "untracked_test_input":
            if row["git_blob"] or row["sha256"] != TEST_SHA:
                raise ValueError("untracked test source identity mismatch")
        else:
            raise ValueError(f"unknown input status: {row['repository_path']}")
    transcript = (root / "instrumentation-run.txt").read_text(encoding="utf-8-sig")
    if "OK (1 test)" not in transcript or "INSTRUMENTATION_STATUS_CODE: 0" not in transcript or "INSTRUMENTATION_CODE: -1" not in transcript:
        raise ValueError("instrumentation transcript does not record one passing test")
    if "AssumptionViolatedException" in transcript or "INSTRUMENTATION_STATUS_CODE: -4" in transcript:
        raise ValueError("instrumentation transcript was assumption-skipped")
    build = (root / "gradle-assemble-rerun-output.txt").read_text(encoding="utf-8-sig")
    if "BUILD SUCCESSFUL" not in build or "122 actionable tasks: 122 executed" not in build or ":feature:fido2:compileAndroidDeviceTest" not in build:
        raise ValueError("full device-test APK rebuild is not demonstrated")
    hashcheck = (root / "apk-hash-check.txt").read_text(encoding="utf-8-sig").lower()
    if "apk_sha256_before=ed79817d9bd504850eaf15ce3d40677aff3b764a0e69fcc63b667c49e6375146" not in hashcheck or "apk_sha256_after=ed79817d9bd504850eaf15ce3d40677aff3b764a0e69fcc63b667c49e6375146" not in hashcheck:
        raise ValueError("APK rebuild digest mismatch")
    device = (root / "device-fingerprint.txt").read_text(encoding="utf-8-sig")
    for needle in ("api_level=35", "abi=x86_64", "device=emulator-5554", "perfetto_version=v46.0"):
        if needle not in device:
            raise ValueError(f"missing device identity: {needle}")
    events = parse_event_log((root / "lookup-tag-logcat.txt").read_text(encoding="utf-8-sig"))
    if len(events) != 10:
        raise ValueError("unexpected event total")
    trace = root / "lookup-trace.pftrace"
    if trace.stat().st_size != 3887:
        raise ValueError("raw trace size changed")
    print("PASS: packet hashes, candidate source bindings, untracked test digest, API 35 run, APK identity, event schema and paired counts verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True, type=Path)
    args = parser.parse_args()
    verify(Path(__file__).resolve().parent, args.repository.resolve())
