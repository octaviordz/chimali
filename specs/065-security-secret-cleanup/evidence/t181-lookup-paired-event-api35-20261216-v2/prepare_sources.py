#!/usr/bin/env python3
"""Copy and bind the exact source inputs used by the T181 API 35 device APK."""
from __future__ import annotations

import csv
import hashlib
import subprocess
from pathlib import Path

COMMIT = "b557e3fb77d94e067648b0b6f5aa756ca71a7229"
TREE = "78e59f6867df76c68f38dca2b4c0459b5277ba8e"
TRACKED = [
    "feature/fido2/build.gradle.kts",
    "feature/fido2/src/androidDeviceTest/AndroidManifest.xml",
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/AndroidLookupTraceEventSink.kt",
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/Fido2OperationTraceContext.kt",
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/CoroutineTraceLifecycle.kt",
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/PerformanceTrace.kt",
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt",
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandler.kt",
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/GetAssertionUseCase.kt",
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/GetAssertionOptions.kt",
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt",
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/coordinator/PairedDeviceEventCoordinator.kt",
    "core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/CredentialSummary.kt",
    "core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/SensitiveText.kt",
    "core/common/src/commonMain/kotlin/com/chimali/core/events/Fido2EventBus.kt",
]
UNTRACKED_TESTS = [
    "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportPairedEventDeviceTest.kt",
    "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/util/performance/LookupTraceSinkPrivacyDeviceTest.kt",
    "feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/management/CredentialListRenderBoundaryDeviceTest.kt",
]


def git(repo: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), *args])


def main() -> None:
    packet = Path(__file__).resolve().parent
    repo = packet.parents[3]
    if git(repo, "rev-parse", "HEAD").decode().strip() != COMMIT:
        raise SystemExit("checkout commit differs from the captured candidate")
    if git(repo, "rev-parse", f"{COMMIT}^{{tree}}").decode().strip() != TREE:
        raise SystemExit("candidate tree differs from the captured identity")

    rows = []
    for rel, status in [(p, "tracked_at_candidate") for p in TRACKED] + [
        (p, "untracked_test_input") for p in UNTRACKED_TESTS
    ]:
        current = repo / rel
        if not current.is_file():
            raise SystemExit(f"missing source input: {rel}")
        data = current.read_bytes()
        blob = ""
        if status == "tracked_at_candidate":
            expected_blob = git(repo, "rev-parse", f"{COMMIT}:{rel}").decode().strip()
            candidate_bytes = git(repo, "show", f"{COMMIT}:{rel}")
            if data != candidate_bytes:
                raise SystemExit(f"tracked build input differs from candidate: {rel}")
            blob = expected_blob
        snapshot_rel = Path("inputs") / Path(rel)
        snapshot = packet / snapshot_rel
        snapshot.parent.mkdir(parents=True, exist_ok=True)
        snapshot.write_bytes(data)
        rows.append(
            {
                "candidate_commit": COMMIT,
                "candidate_tree": TREE,
                "repository_path": rel,
                "git_blob": blob,
                "sha256": hashlib.sha256(data).hexdigest(),
                "input_status": status,
                "snapshot_path": snapshot_rel.as_posix(),
            },
        )

    with (packet / "source-bindings.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(
            stream,
            fieldnames=[
                "candidate_commit",
                "candidate_tree",
                "repository_path",
                "git_blob",
                "sha256",
                "input_status",
                "snapshot_path",
            ],
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(rows)
    print(f"PASS: copied and bound {len(rows)} source inputs ({len(TRACKED)} tracked, {len(UNTRACKED_TESTS)} untracked tests)")


if __name__ == "__main__":
    main()
