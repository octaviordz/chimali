from __future__ import annotations

import csv
import hashlib
import shutil
import subprocess
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
EVIDENCE = ROOT / "specs/065-security-secret-cleanup/evidence"
OUT = EVIDENCE / "t206-ta-t260-provider-successor-verification-r13-20261220"
SOURCE_DIR = Path(r"D:\temp\TA-t260-provider-successor-review-20261219")
SOURCE_ZIP = Path(r"D:\temp\TA-t260-provider-successor-review-20261219.zip")
SOURCE_ZIP_SHA256 = "58c842d1ee92307ab9ba5a8ffbfe9642da03e3ca3fe1e163ec2328f9cb3bd7f3"
PACKET_DIR = EVIDENCE / "t260-provider-sync-successors-6201817c-0083f39d-20261220"
R12_DIR = EVIDENCE / "t206-ta-t249-t258-t259-response-verification-20261219"

EXPECTED = {
    "T260-RUNTIME-6BC": (
        "6bc58586fa92ef65ca798495268f2421deab24a5",
        "eee83212ac76b1727cfa003a169216c8b679cfe0",
        "Unresolved",
    ),
    "T260-RUNTIME-0083": (
        "0083f39dbed8e97ce46216a518c3b9829a1fa10d",
        "8c2c7f96c1785a25970fbe778199ecb56476cfd0",
        "Accepted with limitations",
    ),
    "T181-PROGUARD-6BC": (
        "6bc58586fa92ef65ca798495268f2421deab24a5",
        "eee83212ac76b1727cfa003a169216c8b679cfe0",
        "Unresolved",
    ),
    "T181-PROGUARD-0083": (
        "0083f39dbed8e97ce46216a518c3b9829a1fa10d",
        "8c2c7f96c1785a25970fbe778199ecb56476cfd0",
        "Unresolved",
    ),
    "T207-PROGUARD-MAPPING-6BC": (
        "6bc58586fa92ef65ca798495268f2421deab24a5",
        "eee83212ac76b1727cfa003a169216c8b679cfe0",
        "Unresolved",
    ),
    "T207-PROGUARD-MAPPING-0083": (
        "0083f39dbed8e97ce46216a518c3b9829a1fa10d",
        "8c2c7f96c1785a25970fbe778199ecb56476cfd0",
        "Unresolved",
    ),
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def load_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames or []), list(reader)


def verify_input() -> list[dict[str, str]]:
    assert sha256(SOURCE_ZIP) == SOURCE_ZIP_SHA256, "review ZIP SHA-256 mismatch"
    with zipfile.ZipFile(SOURCE_ZIP) as archive:
        assert archive.testzip() is None, "review ZIP CRC failure"
        assert set(archive.namelist()) == {
            "review-response.csv",
            "rationale.md",
            "SHA256SUMS.txt",
        }, "unexpected review ZIP members"

    sums = {}
    for line in (SOURCE_DIR / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        if line.strip():
            digest, name = line.split(maxsplit=1)
            sums[name.strip()] = digest.lower()
    assert set(sums) == {"review-response.csv", "rationale.md"}
    for name, digest in sums.items():
        assert sha256(SOURCE_DIR / name) == digest, f"review manifest mismatch: {name}"

    template_fields, template_rows = load_csv(PACKET_DIR / "packet/review-response-template.csv")
    response_fields, rows = load_csv(SOURCE_DIR / "review-response.csv")
    assert response_fields == template_fields, "response CSV field order/schema mismatch"
    expected_ids = set(EXPECTED)
    assert {row["scope_id"] for row in template_rows} == expected_ids
    assert {row["scope_id"] for row in rows} == expected_ids
    assert len(rows) == len(expected_ids), "duplicate or missing scope row"
    for row in rows:
        commit, tree, disposition = EXPECTED[row["scope_id"]]
        assert (row["candidate_commit"], row["candidate_tree"]) == (commit, tree)
        assert row["reviewer_disposition"] == disposition
        for column in ("reviewer_rationale", "reviewer_limitations", "reviewer_evidence_refs"):
            assert row[column].strip(), f"blank reviewer field: {row['scope_id']} / {column}"
    for ledger_name in ("t181-candidate-review-ledger-r12.csv", "t207-candidate-review-ledger-r12.csv"):
        _, ledger_rows = load_csv(R12_DIR / ledger_name)
        matches = [r for r in ledger_rows if r.get("usage_id") == "U-FIDO-PROGUARD-SECURITY-RELEASE-001"]
        assert len(matches) == 1, f"R12 historical row missing/duplicated in {ledger_name}"
        status_field = "effective_disposition_after_r11"
        assert matches[0].get(status_field) == "Unresolved"
    packet_check = subprocess.run(
        ["python", str(PACKET_DIR / "packet/verify_packet.py"), "--repository", str(ROOT)],
        check=False,
        capture_output=True,
        text=True,
    )
    assert packet_check.returncode == 0, f"successor packet verifier failed: {packet_check.stdout}\n{packet_check.stderr}"
    return rows


def write_csv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def create_overlays(rows: list[dict[str, str]]) -> None:
    pairs = {
        "T181": ["T181-PROGUARD-6BC", "T181-PROGUARD-0083"],
        "T207": ["T207-PROGUARD-MAPPING-6BC", "T207-PROGUARD-MAPPING-0083"],
    }
    fields = [
        "register", "usage_id", "candidate_commit", "candidate_tree", "candidate_role",
        "review_round", "reviewer", "review_date", "reviewer_eligibility_basis",
        "disposition", "rationale", "limitations", "evidence_refs", "current_effective_status",
    ]
    by_id = {row["scope_id"]: row for row in rows}
    for register, ids in pairs.items():
        overlay = []
        for scope_id in ids:
            source = by_id[scope_id]
            overlay.append({
                "register": register,
                "usage_id": "USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001",
                "candidate_commit": source["candidate_commit"],
                "candidate_tree": source["candidate_tree"],
                "candidate_role": "historical-failed-candidate" if source["candidate_commit"].startswith("6bc") else "active-candidate",
                "review_round": "T260 provider-successor review, R13",
                "reviewer": "T. A. — Independent security reviewer",
                "review_date": "2026-12-19 (reviewer-local date)",
                "reviewer_eligibility_basis": "Owner confirmed cross-session independence; reviewer states no implementation/test authorship to extent known, discloses prior review participation, and cannot audit all sessions.",
                "disposition": source["reviewer_disposition"],
                "rationale": source["reviewer_rationale"],
                "limitations": source["reviewer_limitations"],
                "evidence_refs": source["reviewer_evidence_refs"],
                "current_effective_status": "Unresolved; T181/T207 register and task remain open",
            })
        write_csv(OUT / f"{register.lower()}-candidate-specific-overlay-r13.csv", fields, overlay)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = verify_input()
    shutil.copy2(SOURCE_ZIP, OUT / "TA-t260-provider-successor-review-20261219.zip")
    shutil.copy2(SOURCE_DIR / "review-response.csv", OUT / "review-response.csv")
    shutil.copy2(SOURCE_DIR / "rationale.md", OUT / "rationale.md")
    shutil.copy2(SOURCE_DIR / "SHA256SUMS.txt", OUT / "reviewer-SHA256SUMS.txt")
    write_csv(OUT / "candidate-specific-review-overlay-r13.csv", list(rows[0]), rows)
    create_overlays(rows)

    text = f"""# T206 verification and T181/T207 candidate reconciliation — R13

## Intake verification

- Reviewer transfer: `TA-t260-provider-successor-review-20261219.zip`; SHA-256 `{SOURCE_ZIP_SHA256}`; ZIP CRC: pass; exactly three members.
- The reviewer-side `SHA256SUMS.txt` was verified: `review-response.csv` SHA-256 `{sha256(SOURCE_DIR / 'review-response.csv')}` and `rationale.md` SHA-256 `{sha256(SOURCE_DIR / 'rationale.md')}`.
- The CSV field order matches the six-scope request template; all six exact scope IDs appear once; all reviewer fields are populated; candidate commit/tree fields match the request.
- The reviewed successor packet was reverified with `packet/verify_packet.py --repository .`: 45 payload files, prior 6bc packet CRC/SHA, successor receipts, APK/certificate/target bindings, Git commit/tree/source blobs all pass. Successor packet SHA-256: `c7858bc027d76669570364a821dbe07ffd46553c51f415efbf33d74736ce89c8`.
- Response and packet are copied unchanged into this R13 record. Historical packets and R12 ledgers remain untouched.

## Candidate roles and decisions

The owner selected `0083f39d` as the active T260 candidate. `6bc58586` remains historical and its failed exact-candidate result is preserved. The six decisions are copied without altering reviewer-owned fields in `candidate-specific-review-overlay-r13.csv`.

| Register/scope | Candidate role | Reviewer decision | Current effect |
|---|---|---|---|
| T260 runtime, 6bc | Historical failed candidate | Unresolved | Three of four tests passed; provider identity assertion failed before ML-DSA. Cause remains unproven. |
| T260 runtime, 0083 | Active candidate | Accepted with limitations | Five focused tests passed on Nokia 5.4/API 31; release-configured, test-signed, R8-enabled app/test APKs. Only synthetic-sentinel branch observed. |
| T181 security-release row, 6bc | Historical failed candidate | Unresolved | Static R8 evidence and exact 6bc failed runtime do not close the full row. |
| T181 security-release row, 0083 | Active candidate | Unresolved | Bounded runtime pass is useful; disputed DEX counts remain and 6bc static results are not transferred. |
| T207 evidence mapping, 6bc | Historical failed candidate | Unresolved | Map static rules, disputed DEX counts and failed runtime separately; canonical mapping was not independently reviewed. |
| T207 evidence mapping, 0083 | Active candidate | Unresolved | Map exact 0083 source/APK/runtime and synthetic branch; no DEX count or 6bc DEX result transfers. |

The two T181 overlays and two T207 overlays are additive. They do not change the effective `Unresolved` dispositions in R12 and do not close either register or T260. Each pair is two candidate-specific decisions for one register row, not two new unique findings. Because all four technical decisions are Unresolved, the overall unique-row T181/T207 tallies do not change; do not count 6bc and 0083 as separate register IDs.

## Supported-device requirement assessment

The project plan specifies Android API 28+ and the dependency catalog sets Android `minSdk` to 28; TRD §7.1 states API 28 is required for Bluetooth HID. TRD §9.4 also says real-device and platform-provider integration are a distinct evidence tier, in the context of the two credential entry paths (remote Bluetooth HID and the Local Android Credential Manager provider service). Separately, `ProductionAppProcessRestartTest` asserts that P-256 ceremony verification uses a non-BC platform `Signature` provider. These are actual platform-integration requirements, but neither statement explicitly says `BouncyCastleLoader` must encounter and replace a genuine preinstalled Android JCA/BC provider on every API 28+ device. The distinction is potentially ambiguous; the focused T207 reviewer is asked to decide whether these requirements apply to the specific BC replacement mapping.

Keep this limitation explicit: the 0083 test observed `synthetic-sentinel:bc-absent` on one Nokia 5.4/API 31 device. It did not establish real Android BC provider origin, classloader, replacement behavior on a device with preinstalled BC, or behavior across API 28+ / OEMs. T. A.'s accepted runtime claim remains limited to synthetic sentinel replacement and associated release-configured local-test-signed assertions; it does not close TRD §9.4's real-device integration tier or the separate P-256 platform `Signature` assertion.

If the reviewer determines that the current requirement applies to the JCA BC replacement, run a separate exact-candidate release-configured/R8 test on a supported device where the pre-loader BC provider is independently identified by object, class and classloader. Assert the observed initial provider is genuinely platform-provided, production loader replacement identity/priority and the crypto operation, retain an explicit branch marker, and restore provider state in a `finally` block. Bind APK, signer, device/API, logs and test output. The normal application startup may install Chimali's own BC before instrumentation begins, so the harness must prove that the observed pre-loader provider is the original platform object rather than the app provider; a synthetic stand-in cannot satisfy that claim. This would be a separate, candidate-bound scope and must not be inferred from 0083.

## DEX approval route and blocker

The concrete request remains at `evidence/t260-dex-runtime-review-response-20261219/DEX-APPROVAL-REQUEST.md`; it names `dexdump.exe`, its hash, exact DEX input hashes, exact command/report reader, outputs and the requested network-denial probe. It is prepared but has no recorded submission or approval. No DEX tool, parser, packet DEX verifier or connectivity probe was executed here.

No approval-only submission interface is exposed in this session. The available command-escalation mechanism would authorize/start a command, not obtain advance approval, so it is not an acceptable route after the earlier automatic-review stop. The concrete blocker is that the Codex automatic-approval/policy owner has not identified an approval-only intake/adjudication channel, and the environment owner has not supplied a policy-isolated runner with demonstrated outbound-network denial. The next required action is for those owners to identify the intake route and runner. Do not route around the rejection or run a substitute parser.

## Remaining independent gates

- T181 and T207 remain open/Unresolved for each candidate as recorded above.
- T260 remains open: DEX count reconciliation and 17-class DEX subset are unresolved; telemetry sender/payload remain Unverified. The runtime result is only the scoped 0083 synthetic-branch claim.
- No production signing workflow is created or required. The observed evidence uses the existing temporary local test-signing setup for release-configured/R8 APKs, and must be described as test-signed.
- No release, production distribution, hosted integration, publication, promotion or task-closure acceptance is made.
"""
    (OUT / "verification-and-reconciliation-r13.md").write_text(text, encoding="utf-8", newline="\n")
    (OUT / "verify_r13.py").write_text(Path(__file__).read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    print("PASS: reviewer archive/hash/CRC/manifest, six exact response scopes, candidate/tree bindings, reviewer fields, successor packet verification, and R13 overlays generated")
    print(f"reviewer_zip_sha256={SOURCE_ZIP_SHA256}")
    print(f"review_response_sha256={sha256(SOURCE_DIR / 'review-response.csv')}")
    print(f"rationale_sha256={sha256(SOURCE_DIR / 'rationale.md')}")


if __name__ == "__main__":
    main()
