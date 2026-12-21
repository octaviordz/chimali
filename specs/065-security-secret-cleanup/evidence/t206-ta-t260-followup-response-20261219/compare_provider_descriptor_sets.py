#!/usr/bin/env python3
"""Reproduce exact descriptor-set comparison between sealed T260 reports."""
from __future__ import annotations

import hashlib
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
ORIGINAL = ROOT / "specs/065-security-secret-cleanup/evidence/t181-production-r8-evidence-6bc58586-r2-20261219.zip"
SUPPLEMENT = ROOT / "specs/065-security-secret-cleanup/evidence/t260-dex-offline-verification-followup-20261219.zip"
ORIGINAL_SHA = "ba75ca7335c8c13ae4b338a38fdcdfc84a18c0566eb8b9938628f0a37aab4c7a"
SUPPLEMENT_SHA = "e1a61c5200e3a09a1ab09b954b301604b8d6b373d6ae40fc3cf6cb325c006d55"
OUTPUT = Path(__file__).with_name("provider-descriptor-set-reconciliation.json")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    if sha(ORIGINAL) != ORIGINAL_SHA or sha(SUPPLEMENT) != SUPPLEMENT_SHA:
        raise SystemExit("FAIL: sealed input digest mismatch")
    with zipfile.ZipFile(ORIGINAL) as archive:
        if archive.testzip() is not None:
            raise SystemExit("FAIL: original ZIP CRC")
        text = archive.read("r8-dex-observations.txt").decode("utf-8")
    expected = [line.strip() for line in text.splitlines() if line.strip().startswith("Lorg/bouncycastle/")]
    with zipfile.ZipFile(SUPPLEMENT) as archive:
        if archive.testzip() is not None:
            raise SystemExit("FAIL: supplement ZIP CRC")
        report = json.loads(archive.read("offline-verification-report.json"))
    observed = [name for dex in report["dex_files"] for name in dex["target_provider_class_descriptors"]]
    if len(expected) != 17 or len(set(expected)) != 17:
        raise SystemExit("FAIL: expected descriptor source did not contain 17 unique entries")
    if len(observed) != 17 or len(set(observed)) != 17:
        raise SystemExit("FAIL: observed descriptors did not contain 17 unique entries")
    missing, extra = sorted(set(expected) - set(observed)), sorted(set(observed) - set(expected))
    result = {
        "candidate_commit": "6bc58586fa92ef65ca798495268f2421deab24a5",
        "candidate_tree": "eee83212ac76b1727cfa003a169216c8b679cfe0",
        "original_packet": ORIGINAL.name,
        "original_packet_sha256": ORIGINAL_SHA,
        "supplement_zip": SUPPLEMENT.name,
        "supplement_zip_sha256": SUPPLEMENT_SHA,
        "expected_source": "original sealed packet r8-dex-observations.txt",
        "observed_source": "supplement offline-verification-report.json target_provider_class_descriptors",
        "expected_count": len(expected),
        "observed_count": len(observed),
        "unique_expected_count": len(set(expected)),
        "unique_observed_count": len(set(observed)),
        "missing": missing,
        "extra": extra,
        "independent_dex_parse": False,
        "direct_android_util_log_invokes_within_selected_classes_reported_by_supplement": sum(d["target_provider_direct_android_util_log_invocation_count"] for d in report["dex_files"]),
        "limitation": "This compares two retained reports; it does not independently re-parse DEX bytes or establish provider runtime behavior.",
        "descriptors": sorted(expected),
    }
    OUTPUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if missing or extra:
        raise SystemExit(f"FAIL: missing={missing}; extra={extra}")
    print("PASS: exact 17-of-17 descriptor set equality across sealed reports; this is not an independent DEX parse")


if __name__ == "__main__":
    main()
