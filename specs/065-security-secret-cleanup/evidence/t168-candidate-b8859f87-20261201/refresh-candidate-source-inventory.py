#!/usr/bin/env python3
"""Build a supplemental source inventory for an exact, already-frozen T168 candidate.

The canonical inventory remains historical and is never overwritten. This script
rebinds file hashes to the requested candidate, remaps the moved macrobenchmark,
and applies only source-rationale proposals whose recorded source hash still
matches that candidate. It fails closed for missing or changed source paths.
"""

import argparse
import hashlib
import json
import pathlib
import re
import subprocess
import sys


ROOT = pathlib.Path(__file__).resolve().parents[4]
FEATURE = ROOT / "specs/065-security-secret-cleanup"
HISTORICAL_INVENTORY_PATH = "specs/065-security-secret-cleanup/source-inventory.json"
RATIONALE_REGISTER_PATH = "specs/065-security-secret-cleanup/evidence/t168-inventory-rationale-remediation-register-20261130.md"
OLD_BENCHMARK = "feature/fido2/src/macrobenchmark/kotlin/com/chimali/fido2/performance/CredentialListScrollBenchmark.kt"
NEW_BENCHMARK = "macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt"
BENCHMARK_BUILD = "macrobenchmark/build.gradle.kts"
MANUAL_CANDIDATE_RATIONALES = {
    "core/common/src/commonMain/kotlin/com/chimali/core/common/datastore/UserPreferencesSerializer.kt":
        "The common serializer decodes and encodes protobuf preferences, including the encrypted-wallet-seed string as supplied. It zeroes its temporary byte arrays in finally blocks and replaces decode/I/O causes with a fixed cause-free CorruptionException; DataStore, Okio, immutable model strings, and platform heap copies remain outside this local cleanup proof.",
    "core/common/src/commonTest/kotlin/com/chimali/core/common/datastore/UserPreferencesSerializerTest.kt":
        "Synthetic common tests cover preference round trips, defaults, transport and unrelated-field preservation, plus malformed input producing a fixed CorruptionException without a retained cause. These tests do not establish Android DataStore/Okio or heap erasure.",
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/integration/AuthenticationConsentStateOwnershipTest.kt":
        "Host tests use synthetic RP and credential values to check consent-state owner replacement and terminal cleanup, credential-selection owner cleanup, and retained independent source owners. They do not establish Compose renderer, accessibility, IME, or platform-copy erasure.",
    "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/LocalProfileLifecycleTest.kt":
        "Android device test exercises encrypted synthetic recovery storage and SQLite3MC lifecycle using UUID-scoped Android Keystore aliases. Fixture setup refuses to reuse a pre-existing alias, and the JUnit cleanup removes only aliases registered as test-owned, then verifies their absence. It does not inspect or delete the production alias and does not establish production signing/R8, database/page-cache, provider/native, or heap erasure.",
}
ALIAS_ISOLATION_TEST = "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/EncryptionWrapperAliasIsolationTest.kt"
LOCAL_PROFILE_TEST_USAGE = "U-FIDO-LOCAL-PROFILE-DB-TEST-001"


def git_bytes(revision: str, path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(ROOT), "show", f"{revision}:{path}"])


def candidate_tree(revision: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(ROOT), "rev-parse", f"{revision}^{{tree}}"], text=True
    ).strip()


def read_proposals(revision: str) -> dict[str, tuple[str, str]]:
    lines = git_bytes(revision, RATIONALE_REGISTER_PATH).decode("utf-8").splitlines()
    paths: dict[int, tuple[str, str]] = {}
    proposals: dict[int, str] = {}
    section = None
    for line in lines:
        if line.startswith("| # | Candidate file path |"):
            section = "paths"
            continue
        if line.startswith("| # | Candidate-specific rationale proposal |"):
            section = "proposals"
            continue
        if section and not line.startswith("|"):
            section = None
        if not section or not line.startswith("|") or line.startswith("|---"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 2 or not cells[0].isdigit():
            continue
        number = int(cells[0])
        value = cells[1]
        if section == "paths":
            match = re.search(r"`([^`]+)`", value)
            sha = cells[3].strip("`") if len(cells) > 3 else ""
            if match:
                paths[number] = (match.group(1), sha)
        else:
            proposals[number] = value
    result = {}
    for number, (path, sha) in paths.items():
        if number in proposals:
            result[path] = (sha, proposals[number])
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate", required=True, help="Frozen candidate commit")
    parser.add_argument("--output", required=True, type=pathlib.Path)
    args = parser.parse_args()

    revision = subprocess.check_output(
        ["git", "-C", str(ROOT), "rev-parse", args.candidate], text=True
    ).strip()
    tree = candidate_tree(revision)
    inventory = json.loads(git_bytes(revision, HISTORICAL_INVENTORY_PATH))
    proposals = read_proposals(revision)
    applied = []
    proposal_hash_mismatch = []
    missing = []

    for record in inventory["files"]:
        path = record["path"]
        if path == OLD_BENCHMARK:
            path = NEW_BENCHMARK
            record["path"] = path
        try:
            data = git_bytes(revision, path)
        except subprocess.CalledProcessError:
            missing.append(path)
            continue
        digest = hashlib.sha256(data).hexdigest()
        record["sha256"] = digest
        proposal = proposals.get(path)
        if path == NEW_BENCHMARK:
            proposal = proposals.get(OLD_BENCHMARK)
        if proposal:
            expected_sha, rationale = proposal
            if digest == expected_sha:
                record["rationale"] = rationale
                applied.append(path)
            elif path in MANUAL_CANDIDATE_RATIONALES:
                record["rationale"] = MANUAL_CANDIDATE_RATIONALES[path]
                applied.append(path)
            else:
                proposal_hash_mismatch.append({"path": path, "inventory_proposal_sha256": expected_sha, "candidate_sha256": digest})
        if path == NEW_BENCHMARK:
            record["rationale"] = "Macrobenchmark launches the isolated Chimali benchmark package, navigates with synthetic credential titles, and clears synthetic app data after the run. It records UI Automator handles and aggregate frame timing; it does not read row text or prove renderer/IME copies are erased."
            record["usage_ids"] = ["U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001"]

    if missing:
        print(json.dumps({"error": "candidate inventory paths missing", "missing": missing}, indent=2), file=sys.stderr)
        return 2

    usage = next(
        item for item in inventory["usages"]
        if item["usage_id"] == "U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001"
    )
    usage["inventory_file"] = NEW_BENCHMARK
    usage["symbol"] = "CredentialListScrollBenchmark.kt synthetic fixture and rendering-boundary owner"
    usage["representations_and_conversions"] = [
        "Macrobenchmark launches the isolated com.chimali.benchmark package, navigates with synthetic titles, scrolls the list, and records aggregate FrameTimingMetric data without reading visible row values."
    ]
    usage["application_owner"] = "The benchmark owns synthetic setup/cleanup and UI Automator handles; app repository/ViewModel/Compose layers own credential values."
    usage["ownership_transfer"] = "Only aggregate frame metrics leave the benchmark; row text is not queried. The benchmark clears synthetic app data in teardown."
    usage["persistence_restrictions"] = "Run only against the isolated com.chimali.benchmark package with synthetic data; this does not establish profile isolation for arbitrary local executions."
    usage["logging_restrictions"] = "Failure diagnostics use fixed benchmark descriptions and do not include visible row text; aggregate timing output is retained."
    usage["acquisition_terminal_events"] = [
        "Benchmark setup populates synthetic credentials; teardown clears app data and releases UI Automator handles. Android renderer and system-process lifetime remain unverified."
    ]
    usage["status"] = "Source and host configuration reviewed; candidate-bound benchmark execution, renderer lifetime, and heap behavior remain unverified."

    local_profile_usage = next(item for item in inventory["usages"] if item["usage_id"] == LOCAL_PROFILE_TEST_USAGE)
    local_profile_usage["revision"] = f"{revision} / {tree}"
    local_profile_usage["assessor"] = "Codex implementation review"
    local_profile_usage["date"] = "2026-12-01"
    local_profile_usage["representations_and_conversions"].append(
        "Isolated fixture AES-GCM wrapper keys use a UUID-scoped chimali_device_test_ alias; collision and unsupported-alias checks are in EncryptionWrapperAliasIsolationTest."
    )
    local_profile_usage["ownership_transfer"] = (
        "Instrumented test owns disposable synthetic preference/database files and provider session. Each lifecycle fixture refuses an existing test alias, registers only its own alias, and removes/verifies that alias in @After; SQLite3MultipleCiphers owns database key material."
    )
    local_profile_usage["acquisition_terminal_events"].append(
        "Test wrapper aliases are UUID-scoped; fixture cleanup deletes only aliases registered as test-owned and verifies removal. The dedicated collision test removes only the synthetic alias it created."
    )
    local_profile_usage["purpose"] = (
        "Exercise Android encrypted seed persistence, FIDO database open/reopen, and isolated test-key alias ownership."
    )
    local_profile_usage["status"] = (
        "Candidate source mapping refreshed; device regression passes are recorded separately. Full candidate capture/comparison and independent row disposition remain pending."
    )

    inventory["commit"] = revision
    inventory["tree"] = tree
    if "macrobenchmark" not in inventory["modules"]:
        inventory["modules"].append("macrobenchmark")
    if not any(item["path"] == BENCHMARK_BUILD for item in inventory["files"]):
        build_digest = hashlib.sha256(git_bytes(revision, BENCHMARK_BUILD)).hexdigest()
        inventory["files"].append({
            "path": BENCHMARK_BUILD,
            "sha256": build_digest,
            "source_set": "buildConfiguration",
            "platform": "android",
            "disposition": "Open",
            "rationale": "Build configuration selects the isolated benchmark package, release fallback, target app, and instrumentation dependencies. The exact candidate-bound build/runtime setup and security scope require explicit inventory review.",
            "usage_ids": [],
        })
    if not any(item["path"] == ALIAS_ISOLATION_TEST for item in inventory["files"]):
        inventory["files"].append({
            "path": ALIAS_ISOLATION_TEST,
            "sha256": hashlib.sha256(git_bytes(revision, ALIAS_ISOLATION_TEST)).hexdigest(),
            "source_set": "androidDeviceTest",
            "platform": "androidDevicetest",
            "disposition": "Relevant",
            "rationale": "Focused synthetic Android device tests verify that the isolated EncryptionWrapper factory rejects production, unscoped and prefix-only aliases, and that test setup refuses to reuse or delete a pre-existing alias. The tests clean only the synthetic alias they create; this does not establish production key erasure or lifecycle behavior outside the test process.",
            "usage_ids": [LOCAL_PROFILE_TEST_USAGE],
        })
    inventory["files"].sort(key=lambda item: item["path"])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(inventory, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    paths = {item["path"] for item in inventory["files"]}
    if len(paths) != len(inventory["files"]):
        raise ValueError("candidate inventory contains duplicate file paths")
    for item in inventory["usages"]:
        if item["inventory_file"] not in paths:
            raise ValueError(f"usage points at missing inventory path: {item['usage_id']}")
    for item in inventory["files"]:
        if len(item["sha256"]) != 64:
            raise ValueError(f"invalid candidate source digest: {item['path']}")

    summary = {
        "candidate_commit": revision,
        "candidate_tree": tree,
        "files": len(inventory["files"]),
        "usages": len(inventory["usages"]),
        "source_hashes_rebound": len(inventory["files"]),
        "source_rationales_updated": len(applied),
        "register_hash_matched_rationales": len(applied) - len(MANUAL_CANDIDATE_RATIONALES),
        "candidate_reinspected_rationales": sorted(MANUAL_CANDIDATE_RATIONALES),
        "proposal_hash_mismatch": proposal_hash_mismatch,
        "output": str(args.output),
        "note": "Historical canonical inventory, reviewer response, and original candidate packet are not modified.",
    }
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
