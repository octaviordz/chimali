#!/usr/bin/env python3
"""Create a fail-closed source-inventory snapshot for candidate 703dc5e1.

The canonical inventory is read from the exact candidate commit and never
modified. Historical usage assessments are preserved as historical data; this
snapshot only rebinds paths and blob hashes, records removals/additions, and
marks candidate reassessment as pending unless the narrow proto schema facts
were checked directly.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import pathlib
import re
import subprocess
import sys


COMMIT = "703dc5e15aa780c0badae3d9ca947f819b348b07"
TREE = "d0b8bf74853fafe0738914872dfbd56e637161af"
CANONICAL = "specs/065-security-secret-cleanup/source-inventory.json"
OLD_BENCH = "feature/fido2/src/macrobenchmark/kotlin/com/chimali/fido2/performance/CredentialListScrollBenchmark.kt"
NEW_BENCH = "macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt"
REMAPS = {
    OLD_BENCH: (NEW_BENCH, "Moved to the isolated macrobenchmark module; this records a path move, not proof of renderer cleanup."),
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandlerPrfTest.kt": (
        "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/PrfExtensionValueObjectTest.kt",
        "Renamed/narrowed to PRF value-object tests; protocol and signing equivalence remains for review.",
    ),
    "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessorZeroingTest.kt": (
        "feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/CredentialBoundHmacDeriverZeroingTest.kt",
        "Replaced by credential-bound derivation cleanup tests; end-to-end hmac-secret equivalence remains for review.",
    ),
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessor.kt": (
        "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/CredentialBoundHmacDeriver.kt",
        "Replaced by credential-bound derivation; request validation, signing integration and failure cleanup remain for review.",
    ),
    "app/src/clipboardAuditAndroidTest/AndroidManifest.xml": (
        "app/src/androidTestClipboardAudit/AndroidManifest.xml",
        "Moved to the isolated clipboard audit test source set; verify manifest merge and exact-candidate behavior.",
    ),
}
REMOVED = {
    "core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/Passkey.kt": (
        ["U-CORE-PASSKEY-DIAGNOSTIC-OWNER-001"],
        "Removed legacy generic Passkey model/API during candidate migration; active feature/fido2 PasskeyCredential is a distinct API, not asserted source-equivalent.",
    ),
    "core/domain/src/commonMain/kotlin/com/chimali/core/domain/repository/PasskeyRepository.kt": (
        ["U-CORE-PASSKEY-REPOSITORY-API-001"],
        "Removed legacy common-domain repository contract; no direct production caller was identified in the recorded source review. Compatibility and removal disposition remain reviewer-pending.",
    ),
    "core/domain/src/commonMain/kotlin/com/chimali/core/domain/service/Fido2Service.kt": (
        ["U-CORE-PASSKEY-SERVICE-API-001"],
        "Removed legacy common-domain service contract; feature/fido2 service types are distinct. Compatibility and removal disposition remain reviewer-pending.",
    ),
    "core/domain/src/commonMain/kotlin/com/chimali/core/domain/usecase/passkey/PasskeyUseCases.kt": (
        ["U-CORE-PASSKEY-USECASE-API-001"],
        "Removed legacy common-domain passkey use cases; candidate-specific reviewer must assess the absence and active feature/fido2 flow.",
    ),
    "core/domain/src/commonMain/kotlin/com/chimali/core/domain/valueobject/PasskeyId.kt": (
        ["U-CORE-PASSKEY-ID-DIAGNOSTIC-OWNER-001"],
        "Removed legacy common-domain PasskeyId value object; no exact replacement type is claimed.",
    ),
    "core/domain/src/commonTest/kotlin/com/chimali/core/domain/model/PasskeyTest.kt": (
        ["U-CORE-PASSKEY-DIAGNOSTIC-TEST-001"],
        "Removed regression for the deleted legacy Passkey/PasskeyId APIs; feature/fido2 tests cover different models and do not automatically replace it.",
    ),
    "feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/CredentialSelectionDialog.kt": (
        ["U-FIDO-CREDENTIAL-SELECTION-DIALOG-001"],
        "Removed with the dead AuthenticationState.SelectingCredential authentication chooser; the separate credential-management selection flow remains active.",
    ),
}


def git_bytes(repo: pathlib.Path, rev: str, path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", f"{rev}:{path}"], stderr=subprocess.DEVNULL)


def git_tree(repo: pathlib.Path, rev: str) -> str:
    return subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{rev}^{{tree}}"], text=True).strip()


def candidate_source_like_paths(repo: pathlib.Path) -> set[str]:
    names = subprocess.check_output(["git", "-C", str(repo), "ls-tree", "-r", "--name-only", COMMIT], text=True).splitlines()
    roots = ("app/", "core/", "feature/", "macrobenchmark/")
    suffixes = (".kt", ".java", ".sq", ".proto", ".xml", ".gradle.kts", ".pro", ".properties")
    return {
        p for p in names
        if p.startswith(roots) and p.endswith(suffixes)
        and "/build/" not in p and "/generated/" not in p
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repository", required=True, type=pathlib.Path)
    ap.add_argument("--output", required=True, type=pathlib.Path)
    ap.add_argument("--summary-output", required=True, type=pathlib.Path)
    args = ap.parse_args()
    repo = args.repository.resolve()
    if git_tree(repo, COMMIT) != TREE:
        raise SystemExit("candidate tree does not match the reviewed candidate identity")

    inv = json.loads(git_bytes(repo, COMMIT, CANONICAL))
    historical_identity = {"commit": inv.get("commit"), "tree": inv.get("tree")}
    records: dict[str, dict] = {}
    removals: list[dict] = []
    usage_by_id = {u["usage_id"]: u for u in inv["usages"]}
    removed_usage_ids: set[str] = set()
    missing_unclassified: list[str] = []
    changed_hashes = 0
    for old in list(inv["files"]):
        prior_path = old["path"]
        if prior_path in REMOVED:
            ids, reason = REMOVED[prior_path]
            try:
                historical_blob = git_bytes(repo, COMMIT + "^", prior_path)
            except subprocess.CalledProcessError:
                historical_blob = b""
            removals.append({
                "path": prior_path,
                "historical_sha256": old["sha256"],
                "candidate_status": "RemovedFromCandidate",
                "candidate_commit": COMMIT,
                "candidate_tree": TREE,
                "usage_ids": ids,
                "reason": reason,
                "review_disposition": "Pending",
            })
            removed_usage_ids.update(ids)
            continue
        path = prior_path
        relation = None
        if prior_path in REMAPS:
            path, relation = REMAPS[prior_path]
        try:
            blob = git_bytes(repo, COMMIT, path)
        except subprocess.CalledProcessError:
            missing_unclassified.append(path)
            continue
        prior_digest = old.get("sha256", "")
        digest = hashlib.sha256(blob).hexdigest()
        record = dict(old)
        record["path"] = path
        record["sha256"] = digest
        if digest != prior_digest:
            changed_hashes += 1
            if relation:
                record["previous_candidate_path_sha256"] = prior_digest
                record["candidate_reconciliation_status"] = "PathRemapped;CandidateOwnerAssessmentRequired"
            else:
                record["historical_sha256"] = prior_digest
                record["candidate_reconciliation_status"] = "ChangedHash;CandidateRationaleReviewRequired"
        elif relation:
            record["candidate_reconciliation_status"] = "PathRemapped;CandidateOwnerAssessmentRequired"
        else:
            record["candidate_reconciliation_status"] = "HashRebound;HistoricalRationaleNotIndependentlyRevalidated"
        if relation:
            record["previous_candidate_path"] = prior_path
            record["candidate_path_relation"] = relation
        records[path] = record

    if missing_unclassified:
        print(json.dumps({"error": "unclassified missing paths", "paths": missing_unclassified}, indent=2), file=sys.stderr)
        return 2

    # Keep the historical source inventory's owner records, but move records
    # whose source was deleted into an explicit candidate-removal register.
    for usage in inv["usages"]:
        if usage["usage_id"] in removed_usage_ids:
            continue
        previous = usage["inventory_file"]
        if previous in REMAPS:
            usage["inventory_file"] = REMAPS[previous][0]
            usage["previous_candidate_inventory_file"] = previous
        usage["candidate_source_status"] = "Present;HistoricalOwnerAssessmentRequiresCandidateReview"

    # Explicitly correct the known false historical description for the proto
    # contract. The file is checked against the Kotlin model but is not a
    # generated runtime serializer or SQLDelight owner.
    proto_path = "core/common/src/main/proto/user_preferences.proto"
    proto = records[proto_path]
    proto["rationale"] = (
        "Language-neutral ProtoBuf schema contract for user preferences. "
        "The exact candidate's verifyUserPreferencesProtoSchema Gradle task checks field numbers/types against the Kotlin model and is attached to check. "
        "This file is not a generated runtime serializer and does not own DataStore, SQLDelight, WAL, heap, or media copies."
    )
    proto["candidate_reconciliation_status"] = "SchemaGuardObserved;RuntimeAndPersistenceOwnershipRemainSeparate"
    proto_usage = next(u for u in inv["usages"] if u["usage_id"] == "U-PREF-PROTO-SEED-001")
    proto_usage.update({
        "symbol": "UserPreferences ProtoBuf schema contract (legacy seed field 3, Bluetooth fields 9/10, ciphertext bytes field 11)",
        "categories": ["persisted preference schema contract"],
        "revision": f"{COMMIT} tree {TREE}; schema guard source is candidate-bound; independent row disposition pending",
        "representations_and_conversions": ["Declarative schema contract; Kotlinx ProtoBuf UserPreferencesSerializer is the runtime encoder/decoder."],
        "application_owner": "Schema task checks contract alignment; UserPreferencesSerializer and DataStore own runtime serialization and persistence copies.",
        "borrowers": ["verifyUserPreferencesProtoSchema Gradle check", "UserPreferencesSerializer schema contract"],
        "ownership_transfer": "The schema has no runtime byte owner. Runtime byte arrays and persisted snapshots belong to serializer/DataStore paths and remain separately assessed.",
        "purpose": "Declare field-number/type compatibility for persisted preference values, including migration-only field 3 and ciphertext field 11.",
        "persistence_restrictions": "Schema declaration only; runtime preference persistence is owned by DataStore/serializer. Never persist plaintext mnemonic data.",
        "acquisition_terminal_events": ["Schema is read by a Gradle consistency task; runtime serialization, preference replacement, migration and DataStore deletion have separate owner lifetimes."],
        "status": "verifyUserPreferencesProtoSchema is wired into check; runtime serialization, migration-copy lifetime, DataStore snapshots, heap/WAL/media erasure and production R8 remain separate and unresolved.",
        "candidate_source_status": "Candidate schema fields and check wiring inspected; independent reviewer disposition pending",
    })

    # Add all tracked source/configuration files that the historical inventory
    # omitted. Keep them Open and unmapped until each has an owner assessment.
    present = set(records)
    additions = sorted(candidate_source_like_paths(repo) - present)
    for path in additions:
        data = git_bytes(repo, COMMIT, path)
        records[path] = {
            "path": path,
            "sha256": hashlib.sha256(data).hexdigest(),
            "source_set": "buildConfiguration" if path.endswith((".gradle.kts", ".pro", ".properties")) else "candidateSource",
            "platform": "candidate",
            "disposition": "Open",
            "rationale": "Candidate-tracked source/configuration omitted from the historical inventory; exact owner, sensitivity classification, boundaries and terminal cleanup evidence require review.",
            "usage_ids": [],
            "candidate_reconciliation_status": "NewSinceHistoricalInventory;OwnerMappingRequired",
        }

    usages_by_path: dict[str, list[str]] = {}
    for usage in inv["usages"]:
        usages_by_path.setdefault(usage["inventory_file"], []).append(usage["usage_id"])
    for path, record in records.items():
        record["usage_ids"] = sorted(usages_by_path.get(path, []))
    active_usages = [u for u in inv["usages"] if u["usage_id"] not in removed_usage_ids]
    removed_usages = []
    for uid in sorted(removed_usage_ids):
        if uid in usage_by_id:
            row = dict(usage_by_id[uid])
            row["candidate_status"] = "RemovedFromCandidate"
            row["review_disposition"] = "Pending"
            removed_usages.append(row)

    inv["historical_inventory_identity"] = historical_identity
    inv["commit"] = COMMIT
    inv["tree"] = TREE
    settings = git_bytes(repo, COMMIT, "settings.gradle.kts").decode("utf-8")
    inv["modules"] = sorted({m.replace(":", "/") for m in re.findall(r'include\("([^"]+)"\)', settings)})
    inv["files"] = sorted(records.values(), key=lambda x: x["path"])
    inv["usages"] = active_usages
    inv["candidate_removed_paths"] = sorted(removals, key=lambda x: x["path"])
    inv["candidate_removed_usages"] = removed_usages
    inv["candidate_inventory_status"] = "CandidateBoundSnapshot;unmapped additions and reviewer dispositions remain open"

    all_paths = {f["path"] for f in inv["files"]}
    broken = [u["usage_id"] for u in active_usages if u["inventory_file"] not in all_paths]
    if broken:
        raise SystemExit("active usage points at a missing candidate path: " + ", ".join(broken))
    if set(candidate_source_like_paths(repo)) - all_paths:
        raise SystemExit("candidate source-like paths remain absent from the inventory")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(inv, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    inventory_review = args.output.with_name("source-inventory-review-template.csv")
    with inventory_review.open("w", newline="", encoding="utf-8") as stream:
        fields = ["candidate_commit", "candidate_tree", "source_path", "source_sha256", "source_set", "platform", "current_disposition", "usage_ids", "reviewer_disposition", "reviewer_usage_mapping", "reviewer_rationale"]
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for record in sorted((f for f in inv["files"] if f.get("candidate_reconciliation_status") == "NewSinceHistoricalInventory;OwnerMappingRequired"), key=lambda f: f["path"]):
            writer.writerow({
                "candidate_commit": COMMIT,
                "candidate_tree": TREE,
                "source_path": record["path"],
                "source_sha256": record["sha256"],
                "source_set": record["source_set"],
                "platform": record["platform"],
                "current_disposition": "Open",
                "usage_ids": "",
                "reviewer_disposition": "",
                "reviewer_usage_mapping": "",
                "reviewer_rationale": "",
            })
    summary = {
        "candidate_commit": COMMIT,
        "candidate_tree": TREE,
        "historical_inventory_identity": historical_identity,
        "candidate_files": len(inv["files"]),
        "active_usages": len(active_usages),
        "removed_paths": len(removals),
        "removed_usage_records": len(removed_usages),
        "new_or_unmapped_files": len(additions),
        "rebound_changed_hashes": changed_hashes,
        "candidate_review": "Pending",
        "canonical_inventory_modified": False,
        "output": str(args.output),
        "source_inventory_review_template": str(inventory_review),
    }
    args.summary_output.parent.mkdir(parents=True, exist_ok=True)
    args.summary_output.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
