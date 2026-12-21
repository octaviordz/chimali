#!/usr/bin/env python3
"""Verify T.A.'s T252/T248 response and build additive candidate overlays."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import shutil
import subprocess
import zipfile
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
EVIDENCE = REPO / "specs/065-security-secret-cleanup/evidence"
OUT = Path(__file__).resolve().parent
INCOMING = Path(r"D:\temp\TAfollow18")
OUTER = INCOMING / "TA-T252-T248-20261218.zip"
EXPECTED_OUTER = "fef99a52a1ae0518a6b728fd53b0b2936be6741ee1af4e0913a9c5c695f6ee72"
EXPECTED_OUTER_MANIFEST = "30387f5620549e517414266d3d5dda72966d3ef4c74916e6b5c13c2db5988bfa"
T248_ZIP = "f0d3b6246966d197898e2e765c8ba3c208b14b629aeb297525ccd8b5d7c61979"
T252_ZIP = "e398b18d287315dba7c79eaeeb1d52b128cfd7e2a36b5bd5bfeb40f287068279"
T248_COMMIT = "3b03ea064874a7590ebf4e3e474d19a0d5812d4a"
T248_TREE = "585385ab35d5a3371c98e9221d5c67c690112c8c"
T252_COMMIT = "099d315f36e85ce55b224a3b1ffa3fe527c065b9"
T252_TREE = "5c0af14c44650e96a485fffaed195b3f8bb08163"
T181_ROW = "USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001"
T207_ROW = T181_ROW
T188_ROW = "USAGE-U-FIDO-BLE-PHYSICAL-CORPUS-CLIENT-PRIVACY-001"
T248_PACKET_DIR = EVIDENCE / "t248-physical-corpus-cleanup-review-3b03ea0-20261218"
T248_PACKET_ZIP = EVIDENCE / "t248-physical-corpus-cleanup-review-3b03ea0-20261218.zip"
T252_PACKET_DIR = EVIDENCE / "t181-credential-render-followup-099d315-asus-api35-20261218"
T252_PACKET_ZIP = EVIDENCE / "t181-credential-render-followup-099d315-asus-api35-20261218.zip"
T181_R10 = EVIDENCE / "t206-t207-ta-r1-response-verification-20261216/t181-ledger-r10.csv"
T207_R10 = EVIDENCE / "t206-t207-ta-r1-response-verification-20261216/t207-ledger-r10.csv"
T188_R15_DIR = EVIDENCE / "t188-current-source-reconciliation-r15-20261218"
T188_R15 = T188_R15_DIR / "t188-candidate-aware-effective-r15.csv"


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_file(path: Path) -> str:
    return sha_bytes(path.read_bytes())


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(REPO), *args], text=True).strip()


def csv_rows(data: bytes) -> tuple[list[str], list[dict[str, str]]]:
    text = data.decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(text, newline=""))
    return list(reader.fieldnames or []), list(reader)


def check_manifest(archive: zipfile.ZipFile, name: str = "SHA256SUMS.txt") -> int:
    raw = archive.read(name)
    count = 0
    for line in raw.decode("utf-8-sig").splitlines():
        digest, member = line.split("  ", 1)
        assert sha_bytes(archive.read(member)) == digest, f"nested hash mismatch: {member}"
        count += 1
    return count


def verify_directory_manifest(folder: Path, expected_manifest_sha256: str | None = None) -> int:
    manifest = folder / "SHA256SUMS.txt"
    raw = manifest.read_bytes()
    if expected_manifest_sha256:
        assert sha_bytes(raw) == expected_manifest_sha256, f"input manifest digest changed: {folder}"
    entries: dict[str, str] = {}
    for line in raw.decode("utf-8-sig").splitlines():
        digest, relative = line.split("  ", 1)
        entries[relative] = digest
    actual = {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file() and p != manifest}
    assert actual == set(entries), f"input manifest file-set mismatch: {folder}"
    for relative, digest in entries.items():
        assert sha_file(folder / relative) == digest, f"input manifest hash mismatch: {relative}"
    return len(entries)


def verify_zip(path: Path, expected: str) -> zipfile.ZipFile:
    assert sha_file(path) == expected, f"ZIP digest mismatch: {path.name}"
    archive = zipfile.ZipFile(path)
    assert archive.testzip() is None, f"ZIP CRC failure: {path.name}"
    check_manifest(archive)
    return archive


def copy_response_inputs(outer: zipfile.ZipFile) -> None:
    source = OUT / "source"
    source.mkdir(exist_ok=True)
    (source / OUTER.name).write_bytes(OUTER.read_bytes())
    for member in ("T248.zip", "T252.zip"):
        (source / member).write_bytes(outer.read(member))


def check_review_response(label: str, archive: zipfile.ZipFile, template_path: Path,
                          candidate: str, tree: str) -> list[dict[str, str]]:
    fields, rows = csv_rows(archive.read("review-response.csv"))
    template_fields, template_rows = csv_rows(template_path.read_bytes())
    assert fields == template_fields, f"{label}: column order/schema differs"
    assert len(rows) == len(template_rows), f"{label}: response row count differs"
    for response, template in zip(rows, template_rows):
        for key in ("review_scope", "register", "row_id", "candidate_commit", "candidate_tree"):
            if key in template:
                assert response[key] == template[key], f"{label}: immutable field {key} changed"
        assert response.get("candidate_commit") == candidate
        assert response.get("candidate_tree") == tree
        assert response.get("review_disposition") == "Accepted with limitations"
        assert response.get("reviewer_rationale", "").strip()
        assert response.get("accepted_limitations", "").strip()
    return rows


def write_csv(path: Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def tally(rows: list[dict[str, str]], column: str) -> Counter[str]:
    return Counter(row[column] for row in rows)


def main() -> None:
    assert sha_file(OUTER) == EXPECTED_OUTER
    with zipfile.ZipFile(OUTER) as outer:
        assert outer.testzip() is None
        outer_manifest = outer.read("SHA256SUMS.txt")
        assert sha_bytes(outer_manifest) == EXPECTED_OUTER_MANIFEST
        outer_entries = 0
        for line in outer_manifest.decode("utf-8-sig").splitlines():
            digest, member = line.split("  ", 1)
            assert sha_bytes(outer.read(member)) == digest, f"outer payload mismatch: {member}"
            outer_entries += 1
        assert outer_entries == 2
        copy_response_inputs(outer)

    with zipfile.ZipFile(OUT / "source/T248.zip") as t248, zipfile.ZipFile(OUT / "source/T252.zip") as t252:
        assert sha_bytes((OUT / "source/T248.zip").read_bytes()) == T248_ZIP
        assert sha_bytes((OUT / "source/T252.zip").read_bytes()) == T252_ZIP
        assert t248.testzip() is None and t252.testzip() is None
        t248_count, t252_count = check_manifest(t248), check_manifest(t252)
        t248_fields, t248_rows = csv_rows(t248.read("review-response.csv"))
        t248_template_fields, t248_template_rows = csv_rows((T248_PACKET_DIR / "review-response-template.csv").read_bytes())
        assert t248_fields == t248_template_fields
        assert len(t248_rows) == len(t248_template_rows) == 1
        t248_row = t248_rows[0]
        assert t248_row["task_id"] == "T248" and t248_row["row_id"] == T188_ROW
        for key in ("reviewer_identity", "role", "review_date", "independence_statement", "disposition", "rationale", "limitations", "missing_evidence"):
            assert t248_row.get(key, "").strip(), f"T248 reviewer field missing: {key}"
        assert t248_row["reviewer_identity"] == "T. A."
        assert t248_row["disposition"] == "Accepted with limitations"
        t248_disposition = t248.read("disposition.md").decode("utf-8-sig")
        assert T248_COMMIT in t248_disposition and T248_TREE in t248_disposition
        assert "T188" in t248_disposition and T188_ROW in t248_row["row_id"]
        assert "did not author" in t248_row["independence_statement"].lower()

        t252_template = T252_PACKET_DIR / "review-response-template.csv"
        t252_rows = check_review_response("T252", t252, t252_template, T252_COMMIT, T252_TREE)
        # The packet template has two ordered scopes; check their exact immutable bindings.
        _, t252_template_rows = csv_rows(t252_template.read_bytes())
        assert len(t252_rows) == len(t252_template_rows) == 2
        for actual, expected in zip(t252_rows, t252_template_rows):
            assert {k: actual[k] for k in ("review_scope", "register", "row_id", "candidate_commit", "candidate_tree")} == {
                k: expected[k] for k in ("review_scope", "register", "row_id", "candidate_commit", "candidate_tree")
            }
            assert actual["row_id"] == T181_ROW
            assert (actual["review_scope"], actual["register"]) in (("technical", "T181"), ("evidence_mapping", "T207"))
        t252_disposition = t252.read("disposition.md").decode("utf-8-sig")
        assert "T. A." in t252_disposition and "did not author" in t252_disposition
        assert "T181" in t252_disposition and "T207" in t252_disposition
        (OUT / "source/T248-review-response.csv").write_bytes(t248.read("review-response.csv"))
        (OUT / "source/T248-disposition.md").write_bytes(t248.read("disposition.md"))
        (OUT / "source/T252-review-response.csv").write_bytes(t252.read("review-response.csv"))
        (OUT / "source/T252-disposition.md").write_bytes(t252.read("disposition.md"))

    # Candidate source and test evidence are verified by the sealed packet verifiers.
    for commit, tree in ((T248_COMMIT, T248_TREE), (T252_COMMIT, T252_TREE)):
        assert git("rev-parse", f"{commit}^{{tree}}") == tree
        assert subprocess.run(["git", "-C", str(REPO), "merge-base", "--is-ancestor", commit, "HEAD"]).returncode == 0
    helper_path = "feature/fido2/src/androidSharedTest/kotlin/com/chimali/fido2/data/transport/OwnedResourceCleanup.kt"
    assert git("rev-parse", f"{T248_COMMIT}:{helper_path}") == "3d82838e4b5fd746ec19b0c8a08c9e1d302edb21"
    assert sha_file(T248_PACKET_ZIP) == "5ce5a2618b8fb87efd0a48925796a69327ccf1a724ff903ad3174718801bc3ba"
    assert sha_file(T252_PACKET_ZIP) == "6a48ef5045e3f573657904a2e4276fc89d45441703f50bd9d3440453d778e067"
    for packet_zip in (T248_PACKET_ZIP, T252_PACKET_ZIP):
        with zipfile.ZipFile(packet_zip) as archive:
            assert archive.testzip() is None, f"candidate packet ZIP CRC failed: {packet_zip.name}"
    subprocess.check_call(["python", str(T248_PACKET_DIR / "verify_packet.py"), "--repository", str(REPO)])
    subprocess.check_call(["python", str(T252_PACKET_DIR / "verify_packet.py"), "--repository", str(REPO)])

    # Preserve and extend the prior ledgers; never rewrite R10/R15 source files.
    r10_dir = T181_R10.parent
    r10_manifest_count = verify_directory_manifest(r10_dir, "8ec2c665e62c4abf54db4d29b5caf02c06d1f99543e6d2934b8f7a129b010738")
    r15_manifest_count = verify_directory_manifest(T188_R15_DIR, "9be3d5ff1cd70c990a001e9d96acd3d02161f2ca28e413d485b154938c61d56a")
    t181_rows = list(csv.DictReader(T181_R10.open(encoding="utf-8-sig", newline="")))
    t207_rows = list(csv.DictReader(T207_R10.open(encoding="utf-8-sig", newline="")))
    t188_rows = list(csv.DictReader(T188_R15.open(encoding="utf-8-sig", newline="")))
    assert len(t181_rows) == 83 and len(t207_rows) == 136 and len(t188_rows) == 96
    assert sha_file(T181_R10) == "27699bc64defe69b76cb7389bd38f262c35c1c54e570f4adb251b3f66389aedb"
    assert sha_file(T207_R10) == "9c89632a29a73f407c9e62b1e1bbd5379b7aabb29037208e191a4c4ac0b8d07d"
    assert sha_file(T188_R15) == "11df58f25b029e24bf2fcce2ded1bb9ba568b3555e11fa6955c4433a7f255b52"
    row181 = [r for r in t181_rows if r["review_item_id"] == T181_ROW]
    row207 = [r for r in t207_rows if r["review_item_id"] == T207_ROW]
    row188 = [r for r in t188_rows if r["review_item_id"] == T188_ROW]
    assert len(row181) == len(row207) == len(row188) == 1
    assert row181[0]["effective_disposition_after_r10"] == "Unresolved"
    assert row207[0]["effective_disposition_after_r10"] == "Unresolved"
    assert row188[0]["r15_effective_disposition"] == "Unresolved"

    r11_181_fields = list(t181_rows[0]) + ["r11_disposition", "r11_candidate_commit", "r11_candidate_tree", "r11_reviewer", "r11_review_date", "r11_response_sha256", "r11_rationale_limitations", "effective_disposition_after_r11"]
    for row in t181_rows:
        row.update({k: "" for k in r11_181_fields if k not in row})
        row["effective_disposition_after_r11"] = row["effective_disposition_after_r10"]
    row181[0].update({
        "r11_disposition": "Accepted with limitations", "r11_candidate_commit": T252_COMMIT,
        "r11_candidate_tree": T252_TREE, "r11_reviewer": "T. A.", "r11_review_date": "2026-12-18",
        "r11_response_sha256": T252_ZIP,
        "r11_rationale_limitations": "See T206 verified T252 response; bounded synthetic identity/semantics assertion on ASUS/API 35. No assertIsDisplayed, screenshot/pixel, comprehensive cache/heap erasure, performance threshold, other-device or production claim.",
        "effective_disposition_after_r11": "Accepted with limitations",
    })
    r11_207_fields = list(t207_rows[0]) + ["r11_disposition", "r11_candidate_commit", "r11_candidate_tree", "r11_reviewer", "r11_review_date", "r11_response_sha256", "r11_rationale_limitations", "effective_disposition_after_r11"]
    for row in t207_rows:
        row.update({k: "" for k in r11_207_fields if k not in row})
        row["effective_disposition_after_r11"] = row["effective_disposition_after_r10"]
    row207[0].update({
        "r11_disposition": "Accepted with limitations", "r11_candidate_commit": T252_COMMIT,
        "r11_candidate_tree": T252_TREE, "r11_reviewer": "T. A.", "r11_review_date": "2026-12-18",
        "r11_response_sha256": T252_ZIP,
        "r11_rationale_limitations": "See T206 verified T252 response. Captured workspace evidence is adequate; reviewer did not retrieve installed APK independently. Preserve disclosed dirty-worktree inputs and all prior candidate dispositions.",
        "effective_disposition_after_r11": "Accepted with limitations",
    })

    head, tree = git("rev-parse", "HEAD"), git("rev-parse", "HEAD^{tree}")
    r16_fields = list(t188_rows[0]) + ["r16_current_head", "r16_current_tree", "r16_source_sha256", "r16_source_state", "r16_effective_disposition", "r16_basis"]
    for row in t188_rows:
        for key in r16_fields:
            row.setdefault(key, "")
        row["r16_current_head"] = head
        row["r16_current_tree"] = tree
        source = row.get("f5_source_path", "")
        if not source:
            row["r16_source_state"] = "no source path in source register"
            row["r16_effective_disposition"] = row["r15_effective_disposition"]
            row["r16_basis"] = "Carry-forward from immutable R15; row has no single source path to hash."
            continue
        spec = subprocess.run(["git", "-C", str(REPO), "cat-file", "-e", f"HEAD:{source}"], capture_output=True)
        if spec.returncode:
            row["r16_source_state"] = "source absent"
            row["r16_source_sha256"] = ""
            if row["r15_effective_disposition"] == "Accepted with limitations" and row["source_state"] == "still removed":
                row["r16_effective_disposition"] = "Accepted with limitations"
                row["r16_basis"] = "Carry-forward; reviewed removal remains absent."
            else:
                row["r16_effective_disposition"] = row["r15_effective_disposition"]
                row["r16_basis"] = "Carry-forward from immutable R15; source remains absent."
        else:
            blob = git("rev-parse", f"HEAD:{source}")
            data = subprocess.check_output(["git", "-C", str(REPO), "show", f"HEAD:{source}"])
            row["r16_source_sha256"] = sha_bytes(data)
            prior_sha = row.get("head_source_sha256", "")
            if source == "feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBlePhysicalCorpusClientDeviceTest.kt":
                assert git("rev-parse", f"{T248_COMMIT}:{source}") == blob
                row["r16_source_state"] = "matches reviewed T248 candidate"
                row["r16_effective_disposition"] = "Accepted with limitations"
                row["r16_basis"] = f"T206-verified T.A. T188 response at {T248_COMMIT}/{T248_TREE}; current source blob {blob} matches reviewed candidate. Bounded host setup-failure cleanup only."
            elif prior_sha and row["r15_effective_disposition"] == "Accepted with limitations" and sha_bytes(data) == prior_sha:
                row["r16_source_state"] = "unchanged since R15"
                row["r16_effective_disposition"] = row["r15_effective_disposition"]
                row["r16_basis"] = "Carry-forward from immutable R15; source SHA-256 is unchanged."
            elif prior_sha and sha_bytes(data) != prior_sha:
                row["r16_source_state"] = "changed since R15"
                row["r16_effective_disposition"] = "Unresolved"
                row["r16_basis"] = "Source changed after R15 and no reviewed disposition for this row/source change was supplied."
            else:
                row["r16_source_state"] = "present; no comparable prior hash"
                row["r16_effective_disposition"] = row["r15_effective_disposition"]
                row["r16_basis"] = "Carry-forward from R15; candidate-scoped status preserved."

    response_rows = [
        {"register": "T181", "row_id": T181_ROW, "candidate_commit": T252_COMMIT, "candidate_tree": T252_TREE, "reviewer": "T. A.", "date": "2026-12-18", "disposition": "Accepted with limitations", "evidence_archive_sha256": T252_ZIP, "limitations": "Semantics presence rather than assertIsDisplayed or pixel proof; synthetic data; one ASUS API 35; no heap/cache/platform-copy or performance-threshold claim."},
        {"register": "T207", "row_id": T207_ROW, "candidate_commit": T252_COMMIT, "candidate_tree": T252_TREE, "reviewer": "T. A.", "date": "2026-12-18", "disposition": "Accepted with limitations", "evidence_archive_sha256": T252_ZIP, "limitations": "Workspace evidence binding accepted; installed APK not independently retrieved; disclosed dirty worktree and untracked test inputs preserved."},
        {"register": "T188", "row_id": T188_ROW, "candidate_commit": T248_COMMIT, "candidate_tree": T248_TREE, "reviewer": "T. A.", "date": "2026-12-18", "disposition": "Accepted with limitations", "evidence_archive_sha256": T248_ZIP, "limitations": "Host synthetic setup exception only; no real permission API, physical BLE peer/corpus, GATT race, concurrent reset, native/provider/OS erasure, production/release or hosted integration claim."},
    ]
    review_fields = list(response_rows[0])
    write_csv(OUT / "candidate-review-overlay-r11.csv", response_rows, review_fields)
    write_csv(OUT / "t181-candidate-review-ledger-r11.csv", t181_rows, r11_181_fields)
    write_csv(OUT / "t207-candidate-review-ledger-r11.csv", t207_rows, r11_207_fields)
    write_csv(OUT / "t188-candidate-aware-effective-r16.csv", t188_rows, r16_fields)
    shutil.copyfile(T181_R10, OUT / "t181-ledger-r10-preserved.csv")
    shutil.copyfile(T207_R10, OUT / "t207-ledger-r10-preserved.csv")
    shutil.copyfile(T188_R15, OUT / "t188-ledger-r15-preserved.csv")

    c181 = tally(t181_rows, "effective_disposition_after_r11")
    c207 = tally(t207_rows, "effective_disposition_after_r11")
    c188 = tally(t188_rows, "r16_effective_disposition")
    assert c181 == Counter({"Accepted with limitations": 66, "Unresolved": 17}), c181
    assert c207 == Counter({"Accepted with limitations": 93, "Unresolved": 43}), c207
    assert c188 == Counter({"Accepted with limitations": 86, "Unresolved": 10}), c188
    summary = {
        "reviewer": "T. A.", "review_date": "2026-12-18", "eligibility": "eligible subject to intake verification; owner cross-session confirmation recorded; prior relevant participation disclosed; no implementation/test authorship or known conflict stated",
        "source_archive_sha256": EXPECTED_OUTER, "source_manifest_sha256": EXPECTED_OUTER_MANIFEST,
        "candidate_review_overlay_rows": len(response_rows),
        "verified_R10_manifest_entries": r10_manifest_count, "verified_R15_manifest_entries": r15_manifest_count,
        "T181_R11": dict(c181), "T207_R11": dict(c207), "T188_R16": dict(c188),
        "historical_R10_and_R15_preserved": True,
        "scope": "candidate-specific review dispositions only; not overall task closure, production, release, hosted integration, publication or promotion",
    }
    (OUT / "reconciliation-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print("PASS: outer ZIP SHA/CRC/manifest, both response ZIPs/manifests, response schemas and immutable fields, candidate bindings, both packet verifiers")
    print(f"PASS: preserved R10/R15 input manifests verified ({r10_manifest_count} and {r15_manifest_count} entries)")
    print("PASS: T181 66 Accepted with limitations / 17 Unresolved; T207 93 / 43; T188 R16 86 / 10")
    print(f"Current HEAD/tree: {head} / {tree}")


if __name__ == "__main__":
    main()
