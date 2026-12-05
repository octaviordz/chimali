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
CANDIDATE_PATH_REMAPS = {
    OLD_BENCHMARK: (NEW_BENCHMARK, "Moved to the isolated macrobenchmark module."),
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandlerPrfTest.kt": (
        "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/PrfExtensionValueObjectTest.kt",
        "Renamed and narrowed to the PRF extension value-object tests; review the candidate source and assertions directly.",
    ),
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessorZeroingTest.kt": (
        "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/CredentialBoundHmacDeriverZeroingTest.kt",
        "Replaced by the credential-bound HMAC deriver cleanup tests; this path change does not by itself establish equivalent hmac-secret behavior.",
    ),
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessor.kt": (
        "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/CredentialBoundHmacDeriver.kt",
        "Replaced by credential-bound HMAC derivation; reviewer must inspect request validation, key binding, signing integration, and cleanup on this candidate.",
    ),
}
MANUAL_CANDIDATE_RATIONALES = {
    "core/common/src/commonMain/kotlin/com/chimali/core/common/datastore/UserPreferencesSerializer.kt":
        "The common serializer decodes and encodes protobuf preferences, including the encrypted-wallet-seed string as supplied. It zeroes its temporary byte arrays in finally blocks and replaces decode/I/O causes with a fixed cause-free CorruptionException; DataStore, Okio, immutable model strings, and platform heap copies remain outside this local cleanup proof.",
    "core/common/src/commonTest/kotlin/com/chimali/core/common/datastore/UserPreferencesSerializerTest.kt":
        "Synthetic common tests cover preference round trips, defaults, transport and unrelated-field preservation, plus malformed input producing a fixed CorruptionException without a retained cause. These tests do not establish Android DataStore/Okio or heap erasure.",
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/integration/AuthenticationConsentStateOwnershipTest.kt":
        "Host tests use synthetic RP and credential values to check consent-state owner replacement and terminal cleanup, credential-selection owner cleanup, and retained independent source owners. They do not establish Compose renderer, accessibility, IME, or platform-copy erasure.",
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/PrfExtensionValueObjectTest.kt":
        "Tests PRF extension value-object behavior. It does not establish process notification, application logging, credential-bound key derivation, authenticator signing, or provider/native cleanup.",
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/CredentialBoundHmacDeriverZeroingTest.kt":
        "Synthetic unit tests exercise mutable-owner cleanup for the credential-bound HMAC derivation implementation. They do not by themselves establish end-to-end hmac-secret request validation, signing behavior, provider/native erasure, or production R8 behavior.",
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/CredentialBoundHmacDeriver.kt":
        "Candidate implementation derives HMAC output bound to a credential and contains explicit mutable-buffer cleanup. Request- and credential-binding correctness, signing integration, cancellation/failure paths, and provider/native copies require independent review and applicable evidence.",
    "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/LocalProfileLifecycleTest.kt":
        "Android device-test source covers encrypted wallet recovery persistence/reconstruction, Android Keystore-backed wrapping, encrypted FIDO database create/reopen, synthetic credential signing, session fencing, and fixture cleanup. The exact candidate capture includes seven passing LocalProfileLifecycleTest cases on API 35 ATD; this is not physical-device or production R8 evidence.",
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/PrfKeyDerivationZeroingTest.kt":
        "Host test checks that synthetic PRF output buffers are zeroed by PrfExtensionOutput.clear() and that test-owned salts/expected arrays are cleared in finally. It does not cover production protocol, provider, UI, heap, or other copies.",
}

MANUAL_CANDIDATE_USAGE_UPDATES = {
    "U-FIDO-LOCAL-PROFILE-DB-TEST-001": {
        "symbol": "LocalProfileLifecycleTest encrypted recovery persistence, database reopen, and key/session lifecycle checks",
        "revision": "Candidate 2cf0a99fd0a6cd834fa78d54af3f46afd49a9fce / tree e31e5db2b5642527429d2e9aa5380389d98a961f; exact candidate capture d7160b74-d02b-4149-8a40-a119394ddae7; API 35 ATD connected report hash-bound in the report-attribution audit",
        "purpose": "Android device-test source for encrypted local profile recovery, Android Keystore-backed key wrapping, encrypted FIDO database creation/reopen, synthetic signing, and session lifecycle behavior.",
        "ownership_transfer": "The device test owns synthetic recovery/database files and provider sessions; the Android Keystore and SQLite3MultipleCiphers native driver own their respective key operations. The exact-candidate API 35 ATD report records seven passing tests; provider/native memory and storage erasure are outside this result.",
        "evidence_ids": ["candidate-run/d7160b74-d02b-4149-8a40-a119394ddae7/reports/tests/feature/fido2/build/outputs/androidTest-results/connected/androidMain/TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml", "evidence/t168-candidate-2cf0a99-20261205/test-report-attribution-audit.json"],
        "status": "Exact-candidate API 35 ATD XML reports all seven LocalProfileLifecycleTest cases passing. Limited to synthetic Android test behavior; no production R8, physical device, heap/native/provider, or storage-erasure conclusion follows.",
        "assessor": "Codex implementation review",
        "date": "2026-12-05",
    },
    "U-FIDO-PRF-DERIVATION-TEST-OWNER-001": {
        "symbol": "PrfKeyDerivationZeroingTest synthetic salt and output buffer cleanup",
        "revision": "Candidate 2cf0a99fd0a6cd834fa78d54af3f46afd49a9fce / tree e31e5db2b5642527429d2e9aa5380389d98a961f; exact-candidate host report in capture d7160b74-d02b-4149-8a40-a119394ddae7 (SHA-256 43da6ca7ebedd9ebc5f25c3e3168adeb2ef7e4732b830af3ac4d0ab9c8a97077)",
        "purpose": "Verify local PrfExtensionOutput.clear() behavior and test-owned synthetic salt/expected-output cleanup.",
        "ownership_transfer": "The test owns synthetic salts and expected outputs, passes salts to the mocked CredentialBoundHmacDeriver through PrfKeyDerivation, clears PrfExtensionOutput, and clears fixture arrays in finally. It does not establish production protocol/provider/UI copies or heap erasure.",
        "evidence_ids": ["candidate-run/d7160b74-d02b-4149-8a40-a119394ddae7/reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.PrfKeyDerivationZeroingTest.xml"],
        "status": "Exact-candidate host XML reports the single synthetic cleanup test passing. Scope is local value-object and fixture cleanup; production owners, provider copies, and heap behavior remain outside this test.",
        "assessor": "Codex implementation review",
        "date": "2026-12-05",
    },
}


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
    parser.add_argument("--summary-output", type=pathlib.Path, help="Optional path for retained refresh diagnostics")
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
        historical_path = record["path"]
        path = historical_path
        if path in CANDIDATE_PATH_REMAPS:
            path, relation = CANDIDATE_PATH_REMAPS[path]
            record["path"] = path
            record["previous_candidate_path"] = historical_path
            record["candidate_path_relation"] = relation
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
        if proposal and digest != proposal[0]:
            proposal_hash_mismatch.append({"path": path, "inventory_proposal_sha256": proposal[0], "candidate_sha256": digest})
        if path in MANUAL_CANDIDATE_RATIONALES:
            record["rationale"] = MANUAL_CANDIDATE_RATIONALES[path]
            applied.append(path)
        elif proposal:
            expected_sha, rationale = proposal
            if digest == expected_sha:
                record["rationale"] = rationale
                applied.append(path)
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

    for usage in inventory["usages"]:
        updates = MANUAL_CANDIDATE_USAGE_UPDATES.get(usage["usage_id"])
        if updates:
            previous = {
                field: usage[field]
                for field in ("revision", "status", "evidence_ids")
                if field in usage
            }
            history = usage.setdefault("revision_history", [])
            if previous and not any(entry.get("preserved_revision") == previous.get("revision") for entry in history):
                history.append({"preserved_revision": previous.get("revision"), **previous, "preserved_on": revision})
            usage.update(updates)
        prior_path = usage["inventory_file"]
        if prior_path in CANDIDATE_PATH_REMAPS:
            current_path, relation = CANDIDATE_PATH_REMAPS[prior_path]
            usage["inventory_file"] = current_path
            usage["previous_candidate_inventory_file"] = prior_path
            usage["candidate_inventory_path_relation"] = relation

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
    inventory["files"].sort(key=lambda item: item["path"])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(inventory, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\r\n")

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
        "candidate_reinspected_usages": sorted(MANUAL_CANDIDATE_USAGE_UPDATES),
        "proposal_hash_mismatch": proposal_hash_mismatch,
        "output": str(args.output),
        "note": "Historical canonical inventory, reviewer response, and original candidate packet are not modified.",
    }
    if args.summary_output:
        args.summary_output.parent.mkdir(parents=True, exist_ok=True)
        args.summary_output.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
