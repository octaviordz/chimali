#!/usr/bin/env python3
"""Verify T.A.'s canonical R6 response and create additive T206/T207 ledgers."""
from __future__ import annotations
import csv
import hashlib
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = Path(__file__).resolve().parents[4]
EVIDENCE = REPO / "specs/065-security-secret-cleanup/evidence"
R5 = EVIDENCE / "t206-t207-r5-followup-response-20261216"
EXPECTED_CANONICAL = {
    "TA.txt": "a9391c97a960089c04b4e8a5737ff2f9ef24a0fd681088e2707f7573fdce3240",
    "r5-f01-response.csv": "7c22a12dd39ffc260602468aa8c6412c13fbf390c76a27931d3dea33ac680f86",
    "captured-diagnostics-response.csv": "4f82068c8731e9e52ce040f466423370ba3ae18fbaa26fea90c8c6f3d481b6f1",
    "ctap-response.csv": "0c39cc1816f387f702da5f4849a85fffc298f872839df3fab4e0cc527c517299",
}
EXPECTED_REVIEW_PACKET = "ceb69df95a5752c51f247623a41eb19cdcd092aa97f603574e330edae2754988"
CANDIDATE = "eaef3145d3669d46f1f9dfdfabd866c7f7e96f25"
TREE = "3a9c1b2789fab5910175abe74391f801182b7ace"
OVERLAYS = {
    "USAGE-U-FIDO-CAPTURED-DIAGNOSTICS-HELPER-001": {
        "scope": "T181",
        "commit": CANDIDATE,
        "tree": TREE,
        "response": "captured-diagnostics-response.csv",
        "rationale": "Accepted with limitations: captured message and rendered throwable-text references are removed and prior logger configuration is restored; no physical string erasure or concurrency guarantee.",
        "limitations": "Host/JVM helper behavior only; immutable strings, other copies, Android/runtime, R8/signing and physical-memory behavior unverified.",
    },
    "USAGE-U-FIDO-CTAP-RESPONSE-BUILDER-OWNER-001": {
        "scope": "T181 and T188, separately recorded",
        "commit": CANDIDATE,
        "tree": TREE,
        "response": "ctap-response.csv",
        "rationale": "T181 accepted with limitations for its owner row; T188 accepted with limitations, superseding the historical Unresolved decision. Preserve the two task dispositions separately.",
        "limitations": "Synthetic callback rejection and host/JVM only; no real transport, all caller paths, device, provider/native/OS, R8/signing or physical erasure.",
    },
}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def rows(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, records: list[dict[str, str]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def verify_canonical() -> None:
    manifest: dict[str, str] = {}
    for line in (ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, name = line.split("  ", 1)
        if name in manifest:
            raise ValueError(f"duplicate canonical manifest entry: {name}")
        manifest[name] = digest.lower()
    if manifest != EXPECTED_CANONICAL:
        raise ValueError("reviewer manifest does not equal the specified four-entry manifest")
    for name, expected in EXPECTED_CANONICAL.items():
        actual = sha((ROOT / name).read_bytes())
        if actual != expected:
            raise ValueError(f"reviewer artifact SHA-256 mismatch: {name}")


def verify_transfer_packet() -> None:
    archive = EVIDENCE / "t181-t188-independent-followup-review-packet-20261216.zip"
    if sha(archive.read_bytes()) != EXPECTED_REVIEW_PACKET:
        raise ValueError("reviewed transfer packet digest differs from reviewer identity")
    package = EVIDENCE / "t181-t188-independent-followup-review-packet-20261216"
    listed: dict[str, str] = {}
    for line in (package / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        listed[name] = digest
    actual = {p.relative_to(package).as_posix() for p in package.rglob("*") if p.is_file() and p.name != "SHA256SUMS.txt"}
    if set(listed) != actual:
        raise ValueError("reviewed transfer packet manifest inventory changed")
    for name, expected in listed.items():
        if sha((package / name).read_bytes()) != expected:
            raise ValueError(f"reviewed transfer packet manifest mismatch: {name}")


def verify_reviewer_rows() -> None:
    r5 = rows(ROOT / "r5-f01-response.csv")
    diag = rows(ROOT / "captured-diagnostics-response.csv")
    ctap = rows(ROOT / "ctap-response.csv")
    if len(r5) != 1 or r5[0].get("review_item_id") != "R5-F01" or r5[0].get("disposition") != "Accepted with limitations":
        raise ValueError("R5-F01 response row mismatch")
    if r5[0].get("candidate_commit") != "217156ca121b3e4453176502ba7ab36fdfa233d7" or r5[0].get("candidate_tree") != "f2d27c92e637c0dc9a54c7c5af27572bf7f6f5d2":
        raise ValueError("R5-F01 candidate binding mismatch")
    if len(diag) != 1 or diag[0].get("review_item_id") != "U-FIDO-CAPTURED-DIAGNOSTICS-HELPER-001" or diag[0].get("disposition") != "Accepted with limitations":
        raise ValueError("captured diagnostics response mismatch")
    if len(ctap) != 2 or {(r.get("task_id"), r.get("review_row_id"), r.get("disposition")) for r in ctap} != {
        ("T181", "U-FIDO-CTAP-RESPONSE-BUILDER-OWNER-001", "Accepted with limitations"),
        ("T188", "USAGE-U-FIDO-CTAP-RESPONSE-BUILDER-OWNER-001", "Accepted with limitations"),
    }:
        raise ValueError("T181/T188 CTAP response row set or disposition mismatch")
    for record in diag + ctap:
        if record.get("candidate_commit") != CANDIDATE or record.get("candidate_tree") != TREE:
            raise ValueError("candidate-bound row points to unexpected commit/tree")
        if record.get("reviewer") not in ("T. A.",) and record.get("reviewer_name") not in ("T. A.",):
            raise ValueError("candidate-bound row reviewer mismatch")
    reviewer = (ROOT / "TA.txt").read_text(encoding="utf-8")
    if "T. A. | Independent security reviewer | 2026-12-16" not in reviewer:
        raise ValueError("reviewer identity/date mismatch")
    if "owner-confirmed cross-session independence" not in reviewer:
        raise ValueError("reviewer independence statement missing")


def verify_git_bindings() -> None:
    def git(*args: str) -> str:
        return subprocess.check_output(["git", "-C", str(REPO), *args], text=True).strip()
    if git("rev-parse", f"{CANDIDATE}^{{tree}}") != TREE:
        raise ValueError("reviewed code-row candidate tree changed")
    old = "217156ca121b3e4453176502ba7ab36fdfa233d7"
    old_tree = "f2d27c92e637c0dc9a54c7c5af27572bf7f6f5d2"
    if git("rev-parse", f"{old}^{{tree}}") != old_tree:
        raise ValueError("reviewed R5-F01 candidate tree changed")
    if sha((EVIDENCE / "t181-device-test-harness-assumption-217156c-20261216" / "verify_packet.py").read_bytes()) != "d45e5c2fad5a59c4c8e5983e93895b2f833e75bcccb3d0272ca1687db7026388":
        raise ValueError("preserved current R5 verifier digest changed")
    original_manifest = EVIDENCE / "t181-device-test-harness-assumption-217156c-20261216" / "SHA256SUMS.txt"
    if sha(original_manifest.read_bytes()) != "bd06735046d720796e33393dfd047af65aabc7304f387f40002517a40c67cb90":
        raise ValueError("original evidence manifest digest changed")


def overlay(records: list[dict[str, str]], id_field: str, targets: dict[str, dict[str, str]], base_field: str) -> tuple[list[dict[str, str]], list[str]]:
    fields = list(records[0].keys()) if records else []
    added = ["r6_followup_disposition", "r6_followup_candidate_commit", "r6_followup_candidate_tree", "r6_followup_scope", "r6_followup_reviewer", "r6_followup_review_date", "r6_followup_response_file", "r6_followup_response_sha256", "r6_followup_rationale", "r6_followup_limitations", "effective_disposition_after_r6"]
    for field in added:
        if field not in fields:
            fields.append(field)
    found: set[str] = set()
    for row in records:
        prev = row.get(base_field, "")
        row["effective_disposition_after_r6"] = prev
        for field in added[:-1]:
            row.setdefault(field, "")
        key = row.get(id_field, "")
        if key not in targets:
            continue
        item = targets[key]
        if key in found:
            raise ValueError(f"duplicate target ledger row: {key}")
        found.add(key)
        row["r6_followup_disposition"] = "Accepted with limitations"
        row["r6_followup_candidate_commit"] = item["commit"]
        row["r6_followup_candidate_tree"] = item["tree"]
        row["r6_followup_scope"] = item["scope"]
        row["r6_followup_reviewer"] = "T. A. | Independent security reviewer"
        row["r6_followup_review_date"] = "2026-12-16"
        row["r6_followup_response_file"] = item["response"]
        row["r6_followup_response_sha256"] = EXPECTED_CANONICAL[item["response"]]
        row["r6_followup_rationale"] = item["rationale"]
        row["r6_followup_limitations"] = item["limitations"]
        row["effective_disposition_after_r6"] = "Accepted with limitations"
    if found != set(targets):
        raise ValueError(f"ledger is missing expected row(s): {set(targets)-found}")
    return records, fields


def count(records: list[dict[str, str]], field: str) -> Counter[str]:
    return Counter(r.get(field, "") for r in records)


def main() -> int:
    verify_canonical()
    verify_transfer_packet()
    verify_reviewer_rows()
    verify_git_bindings()

    t181 = rows(R5 / "t207-t181-83-row-current-view-r5.csv")
    t188 = rows(R5 / "t206-t188-review-tracking-r4.csv")
    t207 = rows(R5 / "t207-current-136id-ledger-r5.csv")
    if (len(t181), len(t188), len(t207)) != (83, 96, 136):
        raise ValueError("R5 base ledger row counts changed")
    if count(t181, "effective_disposition_after_r5") != Counter({"Accepted with limitations": 50, "Unresolved": 33}):
        raise ValueError("T181 R5 base count mismatch")
    if count(t188, "effective_disposition_after_r5") != Counter({"Accepted with limitations": 49, "Unresolved": 47}):
        raise ValueError("T188 R5 base count mismatch")
    if count(t207, "effective_disposition_after_r5") != Counter({"Accepted with limitations": 85, "Unresolved": 51}):
        raise ValueError("T207 R5 base count mismatch")

    # The prior T188 captured-diagnostics acceptance is a distinct 36a1b0d9
    # candidate record. Preserve that record without adding a second T188 review.
    prior_diag = next(r for r in t188 if r.get("review_item_id") == "USAGE-U-FIDO-CAPTURED-DIAGNOSTICS-HELPER-001")
    if prior_diag.get("v7r2_review_disposition") != "Accepted with limitations" or prior_diag.get("v7r2_candidate_commit") != "36a1b0d982ac9a4ea958d18eed86c4aab01f38d6":
        raise ValueError("prior T188 diagnostics decision missing or changed")
    if prior_diag.get("effective_disposition_after_r5") != "Unresolved":
        raise ValueError("unexpected c90/f5 baseline state for prior T188 diagnostics row")

    diag = "USAGE-U-FIDO-CAPTURED-DIAGNOSTICS-HELPER-001"
    ctap_id = "USAGE-U-FIDO-CTAP-RESPONSE-BUILDER-OWNER-001"
    t181_ctap = dict(OVERLAYS[ctap_id], scope="T181")
    t188_ctap = dict(OVERLAYS[ctap_id], scope="T188")
    union_ctap = dict(OVERLAYS[ctap_id], scope="T181+T188; one unique 136-ID ledger row")
    t181_targets = {diag: OVERLAYS[diag], ctap_id: t181_ctap}
    t188_targets = {ctap_id: t188_ctap}
    # T181 and T188 decisions remain separate in their 83/96 row ledgers.
    # T207 is the unique 136-ID union, so this same ID is counted once.
    t207_targets = {diag: OVERLAYS[diag], ctap_id: union_ctap}
    t181, f181 = overlay(t181, "review_item_id", t181_targets, "effective_disposition_after_r5")
    t188, f188 = overlay(t188, "review_item_id", t188_targets, "effective_disposition_after_r5")
    t207, f207 = overlay(t207, "review_item_id", t207_targets, "effective_disposition_after_r5")

    c181 = count(t181, "effective_disposition_after_r6")
    c188 = count(t188, "effective_disposition_after_r6")
    c207 = count(t207, "effective_disposition_after_r6")
    expected = [Counter({"Accepted with limitations": 52, "Unresolved": 31}), Counter({"Accepted with limitations": 50, "Unresolved": 46}), Counter({"Accepted with limitations": 87, "Unresolved": 49})]
    if [c181, c188, c207] != expected:
        raise ValueError(f"R6 count mismatch: {c181}; {c188}; {c207}")

    write_csv(ROOT / "t207-t181-83-row-current-view-r6.csv", t181, f181)
    write_csv(ROOT / "t206-t188-review-tracking-r6.csv", t188, f188)
    write_csv(ROOT / "t207-current-136id-ledger-r6.csv", t207, f207)
    (ROOT / "R6-Reconciliation.md").write_text(f"""# R6 follow-up reconciliation\n\nDerived additively from the verified R5 ledgers. Prior candidate records and R5 source files remain unchanged.\n\n- T181: {c181['Accepted with limitations']} Accepted with limitations / {c181['Unresolved']} Unresolved of 83. New T181 dispositions: captured diagnostics helper and CTAP response builder, both at `{CANDIDATE}` / `{TREE}`.\n- T188: {c188['Accepted with limitations']} Accepted with limitations / {c188['Unresolved']} Unresolved of 96. New disposition: CTAP response builder at `{CANDIDATE}` / `{TREE}`, superseding the prior Unresolved state for this row.\n- T188 captured diagnostics helper: its previous Accepted with limitations record at `36a1b0d982ac9a4ea958d18eed86c4aab01f38d6` remains unchanged. No second T188 review is counted. Its c90/f5 baseline record remains separately visible. The 136-ID union retains the historical c90/f5 view and counts this current T181 overlay once.\n- T207: {c207['Accepted with limitations']} Accepted with limitations / {c207['Unresolved']} Unresolved of 136. Two unique IDs change in the 136-ID union: captured diagnostics and the shared T181/T188 CTAP ID; the CTAP row is counted once while both task-specific decisions remain distinct in the 83/96-row ledgers.\n- R5-F01: Accepted with limitations as a documented preservation exception. This is evidence-integrity tracking, not a usage row and not included in these counts. Both verifier digests and the original manifest digest remain unchanged; original verifier recovery and modification history remain unavailable/unverified.\n\nT181, T188 and T207 remain open under their own criteria. The traced reports are retained host/JVM evidence; no broader device, provider/native/OS, production, release, integration, publication or promotion acceptance is inferred.\n""", encoding="utf-8", newline="\n")
    overlay_rows = [
        ["R5-F01","T181 evidence-integrity follow-up","217156ca121b3e4453176502ba7ab36fdfa233d7","f2d27c92e637c0dc9a54c7c5af27572bf7f6f5d2","Accepted with limitations — documented exception","r5-f01-response.csv",EXPECTED_CANONICAL["r5-f01-response.csv"]],
        [diag,"T181","eaef3145d3669d46f1f9dfdfabd866c7f7e96f25",TREE,"Accepted with limitations","captured-diagnostics-response.csv",EXPECTED_CANONICAL["captured-diagnostics-response.csv"]],
        ["USAGE-U-FIDO-CTAP-RESPONSE-BUILDER-OWNER-001","T181",CANDIDATE,TREE,"Accepted with limitations","ctap-response.csv",EXPECTED_CANONICAL["ctap-response.csv"]],
        ["USAGE-U-FIDO-CTAP-RESPONSE-BUILDER-OWNER-001","T188",CANDIDATE,TREE,"Accepted with limitations","ctap-response.csv",EXPECTED_CANONICAL["ctap-response.csv"]],
    ]
    with (ROOT/"R6-review-overlay.csv").open("w",encoding="utf-8",newline="") as stream:
        writer=csv.writer(stream,lineterminator="\n")
        writer.writerow(["review_item_id","scope","candidate_commit","candidate_tree","disposition","response_file","response_sha256"])
        writer.writerows(overlay_rows)
    print("PASS: four canonical response hashes, identity, candidate bindings, preservation exception and exact overlay IDs verified")
    print(f"COUNTS: T181 {c181['Accepted with limitations']}/{c181['Unresolved']}; T188 {c188['Accepted with limitations']}/{c188['Unresolved']}; T207 {c207['Accepted with limitations']}/{c207['Unresolved']}")
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, StopIteration, subprocess.CalledProcessError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
