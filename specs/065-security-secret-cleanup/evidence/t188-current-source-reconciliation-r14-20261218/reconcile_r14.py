#!/usr/bin/env python3
"""Build and verify an additive current-source overlay over the sealed T188 R13 ledger."""

from __future__ import annotations

import csv
import hashlib
import json
import shutil
import subprocess
from collections import Counter
from pathlib import Path


REPO = Path(__file__).resolve().parents[4]
EVIDENCE = REPO / "specs/065-security-secret-cleanup/evidence"
OUT = Path(__file__).resolve().parent
BASE = EVIDENCE / "t206-rb-four-independent-review-response-20261217/t188-candidate-aware-effective-r13.csv"
TA_DIR = EVIDENCE / "t206-combined-review-response-ta-20261217"
ELIGIBILITY_DIR = EVIDENCE / "t206-eligibility-addendum-ta-20261217"
RB_DIR = EVIDENCE / "t206-r6-independent-response-20261217"
EXPECTED_HEAD = "8c8dddd564f032ef61031989234a6e0c58d6c09c"
EXPECTED_TREE = "391f12006850df34403c5d6e980af4f2251a96dc"

REVIEWS = [
    {
        "task": "T238",
        "row_id": "USAGE-U-FIDO-LEGACY-SERVICE-API-OWNER-001",
        "commit": "440009e7017e68c83875e20f07355ad34b4d4b1b",
        "tree": "a24825adf4232d35f269575484993177be9f0d91",
        "reviewer": "T. A.",
        "review_file": "TA decisions.csv",
    },
    {
        "task": "T239",
        "row_id": "USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001",
        "commit": "f3a3bb755edee07b7675a44e4735eb190dfafdfb",
        "tree": "157ddd39b6891833ba067f95c60fe1051439de71",
        "reviewer": "T. A.",
        "review_file": "TA decisions.csv",
    },
    {
        "task": "T240",
        "row_id": "USAGE-U-FIDO-MNEMONIC-IME-POLICY-001",
        "commit": "25268e5c01e96e911c8a8af69d33c8494bf1405a",
        "tree": "b965f7aaab3d59d7e3832423a38a7ece674b0ce9",
        "reviewer": "T. A.",
        "review_file": "TA decisions.csv",
    },
    {
        "task": "T242",
        "row_id": "USAGE-U-FIDO-PAIRED-HOST-MODEL-001",
        "commit": "a1e48ff3e248ef841e744df1e2ea57a92aac147a",
        "tree": "c69607259ee8c5bad5a5cd8d989f09daf3ea61a9",
        "reviewer": "T. A.",
        "review_file": "TA decisions.csv",
    },
    {
        "task": "T243",
        "row_id": "USAGE-U-FIDO-LEGACY-REPOSITORY-API-OWNER-001",
        "commit": "c3116e95f388b7ce0d68b2e5bf601cec8b851841",
        "tree": "9b1c1572dc87918a393752a127b42145f4f147df",
        "reviewer": "T. A.",
        "review_file": "TA decisions.csv",
    },
    {
        "task": "T244",
        "row_id": "USAGE-U-VAULT-LABEL-UI-MODEL-001",
        "commit": "f26bd683b16013a0422ab7e5f3fa9a56b03ce267",
        "tree": "",
        "reviewer": "T. A.",
        "review_file": "TA decisions.csv",
    },
    {
        "task": "T245",
        "row_id": "USAGE-U-VAULT-LIST-RENDERING-001",
        "commit": "385496a36164a3ff3090717c0052fe4b2bb017ac",
        "tree": "",
        "reviewer": "T. A.",
        "review_file": "TA decisions.csv",
    },
    {
        "task": "T246",
        "row_id": "USAGE-U-FIDO-CONNECTED-HOST-SCREEN-001",
        "commit": "5e1a51dcc3f596cfb893f6177d5b914079ed129f",
        "tree": "74bd66f8195204095968b0484127be29b6643e24",
        "reviewer": "T. A.",
        "review_file": "TA decisions.csv",
        "carry_forward": False,
    },
    {
        "task": "T247",
        "row_id": "INV-REMOVAL-U-CORE-PASSKEY-DIAGNOSTIC-OWNER-001",
        "commit": "5e1a51dcc3f596cfb893f6177d5b914079ed129f",
        "tree": "74bd66f8195204095968b0484127be29b6643e24",
        "reviewer": "T. A.",
        "review_file": "TA decisions.csv",
    },
    {
        "task": "T247",
        "row_id": "INV-REMOVAL-U-CORE-PASSKEY-REPOSITORY-API-001",
        "commit": "5e1a51dcc3f596cfb893f6177d5b914079ed129f",
        "tree": "74bd66f8195204095968b0484127be29b6643e24",
        "reviewer": "T. A.",
        "review_file": "TA decisions.csv",
    },
    {
        "task": "T247",
        "row_id": "INV-REMOVAL-U-CORE-PASSKEY-SERVICE-API-001",
        "commit": "5e1a51dcc3f596cfb893f6177d5b914079ed129f",
        "tree": "74bd66f8195204095968b0484127be29b6643e24",
        "reviewer": "T. A.",
        "review_file": "TA decisions.csv",
    },
    {
        "task": "T247",
        "row_id": "INV-REMOVAL-U-CORE-PASSKEY-USECASE-API-001",
        "commit": "5e1a51dcc3f596cfb893f6177d5b914079ed129f",
        "tree": "74bd66f8195204095968b0484127be29b6643e24",
        "reviewer": "T. A.",
        "review_file": "TA decisions.csv",
    },
    {
        "task": "T247",
        "row_id": "INV-REMOVAL-U-CORE-PASSKEY-ID-DIAGNOSTIC-OWNER-001",
        "commit": "5e1a51dcc3f596cfb893f6177d5b914079ed129f",
        "tree": "74bd66f8195204095968b0484127be29b6643e24",
        "reviewer": "T. A.",
        "review_file": "TA decisions.csv",
    },
    {
        "task": "T247",
        "row_id": "INV-REMOVAL-U-CORE-PASSKEY-DIAGNOSTIC-TEST-001",
        "commit": "5e1a51dcc3f596cfb893f6177d5b914079ed129f",
        "tree": "74bd66f8195204095968b0484127be29b6643e24",
        "reviewer": "T. A.",
        "review_file": "TA decisions.csv",
    },
    {
        "task": "T250",
        "row_id": "USAGE-U-FIDO-CONNECTED-HOST-TRANSPORT-001",
        "commit": "b1cded2d8976bfdf0e3d50299f869352059122f6",
        "tree": "1184fbb1a4a0899936b17f6b998759713de4803f",
        "reviewer": "R. B.",
        "review_file": "T250-reviewer-response.csv",
    },
]


def run(*args: str) -> str:
    return subprocess.check_output(args, cwd=REPO, text=True, stderr=subprocess.STDOUT).strip()


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames or []), list(reader)


def write_csv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    if run("git", "rev-parse", "HEAD") != EXPECTED_HEAD:
        raise SystemExit("Refusing R14 generation: HEAD is not the evidence-bound candidate")
    if run("git", "rev-parse", "HEAD^{tree}") != EXPECTED_TREE:
        raise SystemExit("Refusing R14 generation: current tree does not match candidate binding")

    # Re-run the response/eligibility verifiers before treating those decisions as inputs.
    ta_verify = run("python", str(TA_DIR / "verify_response.py"), "--repository", str(REPO))
    eligibility_verify = run("python", str(ELIGIBILITY_DIR / "verify_addendum.py"), "--repository", str(REPO))
    rb_verify = run("python", str(RB_DIR / "verify_response.py"))

    base_fields, base_rows = read_csv(BASE)
    if len(base_rows) != 96:
        raise SystemExit(f"Expected 96 R13 rows, found {len(base_rows)}")
    base_by_id = {row["review_item_id"]: row for row in base_rows}
    if len(base_by_id) != len(base_rows):
        raise SystemExit("Duplicate review IDs in R13 ledger")

    ta_fields, ta_rows = read_csv(TA_DIR / "decisions.csv")
    eligibility_fields, eligibility_rows = read_csv(ELIGIBILITY_DIR / "task-review-reconciliation.csv")
    rb_fields, rb_rows = read_csv(RB_DIR / "T250-reviewer-response.csv")
    del ta_fields, eligibility_fields, rb_fields

    overlay: list[dict[str, str]] = []
    newly_accepted_ids: set[str] = set()
    for item in REVIEWS:
        candidate_tree = run("git", "rev-parse", f"{item['commit']}^{{tree}}")
        if item["tree"] and candidate_tree != item["tree"]:
            raise SystemExit(f"Candidate tree mismatch for {item['task']}")
        if not item["tree"]:
            item["tree"] = candidate_tree
        if subprocess.run(["git", "merge-base", "--is-ancestor", item["commit"], "HEAD"], cwd=REPO).returncode != 0:
            raise SystemExit(f"Reviewed candidate is not an ancestor of current HEAD: {item['task']}")

        base_row = base_by_id[item["row_id"]]
        source = base_row["f5_source_path"]
        candidate_file = subprocess.run(["git", "cat-file", "-e", f"{item['commit']}:{source}"], cwd=REPO, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
        current_file = subprocess.run(["git", "cat-file", "-e", f"HEAD:{source}"], cwd=REPO, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
        worktree_file = (REPO / source).is_file()
        if candidate_file:
            candidate_blob = run("git", "rev-parse", f"{item['commit']}:{source}")
            current_blob = run("git", "rev-parse", f"HEAD:{source}")
            working_blob = run("git", "hash-object", source)
            source_matches = candidate_file == current_file == worktree_file and candidate_blob == current_blob == working_blob
            if not current_file or not worktree_file:
                raise SystemExit(f"Source unexpectedly absent from current HEAD/worktree for {item['task']}: {source}")
            source_sha = sha(REPO / source)
            source_equivalence = "exact blob match at reviewed candidate, current HEAD and worktree" if source_matches else "source blob differs between reviewed candidate and current HEAD/worktree"
        else:
            if current_file or worktree_file:
                raise SystemExit(f"Reviewed removal is no longer absent at current HEAD/worktree: {source}")
            source_matches = True
            candidate_blob = current_blob = ""
            source_sha = ""
            source_equivalence = "reviewed path absent at candidate, current HEAD and worktree"

        if item["reviewer"] == "T. A.":
            matches = [r for r in ta_rows if r.get("scope") == item["task"] and r.get("task") == "T188" and r.get("review_item_id") == item["row_id"]]
            eligibility = [r for r in eligibility_rows if r.get("task") == item["task"] and r.get("review_item_id") == item["row_id"]]
            if len(matches) != 1 or len(eligibility) != 1:
                raise SystemExit(f"Expected unique T206 decision and eligibility row for {item['task']}")
            decision = matches[0]
            verified_eligibility = eligibility[0].get("formal_eligibility") == "Verified"
            if decision.get("candidate_commit") != item["commit"] or decision.get("candidate_tree") != item["tree"]:
                raise SystemExit(f"T206 decision candidate mismatch for {item['task']}")
            if decision.get("disposition") != "Accepted with limitations" or not verified_eligibility:
                raise SystemExit(f"T206 disposition/eligibility not acceptable for {item['task']}")
            date = decision.get("review_date", "")
            rationale = decision.get("rationale", "")
            evidence_ref = f"{item['review_file']} / {item['task']}"
            formal_status = "Verified"
        else:
            matches = [r for r in rb_rows if r.get("task_id") == item["task"] and r.get("register") == "T188" and r.get("row_id") == item["row_id"]]
            if len(matches) != 1:
                raise SystemExit("Expected unique T250 reviewer response row")
            decision = matches[0]
            if decision.get("candidate_commit") != item["commit"] or decision.get("candidate_tree") != item["tree"]:
                raise SystemExit("T250 response candidate mismatch")
            if decision.get("disposition") != "Accepted with limitations":
                raise SystemExit("T250 disposition is not Accepted with limitations")
            date = "2026-12-17"
            rationale = decision.get("rationale", "")
            evidence_ref = "T250-reviewer-response.csv / T206 R6 response verification"
            formal_status = "Verified"

        r13 = base_row["r13_effective_disposition"]
        proposed = "Accepted with limitations" if r13 == "Unresolved" else r13
        if not item.get("carry_forward", True) or not source_matches:
            proposed = r13
            effect = "not carried forward: current source differs from reviewed candidate"
        elif r13 == "Unresolved" and proposed == "Accepted with limitations":
            newly_accepted_ids.add(item["row_id"])
            effect = "changes current-source view"
        else:
            effect = "already accepted in R13; no double count"
        overlay.append({
            "task": item["task"],
            "register": "T188",
            "review_item_id": item["row_id"],
            "reviewed_commit": item["commit"],
            "reviewed_tree": item["tree"],
            "current_head": EXPECTED_HEAD,
            "current_tree": EXPECTED_TREE,
            "source_path": source,
            "reviewed_and_current_git_blob": current_blob,
            "source_sha256": source_sha,
            "source_equivalence": source_equivalence,
            "r13_disposition": r13,
            "r14_disposition": proposed,
            "r14_effect": effect,
            "reviewer": item["reviewer"],
            "review_date": date,
            "formal_eligibility": formal_status,
            "response_reference": evidence_ref,
            "review_rationale": rationale,
        })

    if len(newly_accepted_ids) != 13:
        raise SystemExit(f"Expected exactly thirteen new R13 unresolved rows, found {len(newly_accepted_ids)}")

    effective_fields = base_fields + ["r14_effective_disposition", "r14_basis"]
    effective_rows = []
    for source_row in base_rows:
        row = dict(source_row)
        row["current_head"] = EXPECTED_HEAD
        source = row.get("f5_source_path", "")
        old_hash = row.get("f5_source_sha256", "")
        if source:
            exists = subprocess.run(["git", "cat-file", "-e", f"HEAD:{source}"], cwd=REPO, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
            worktree_path = REPO / source
            worktree_exists = worktree_path.is_file()
            if exists:
                head_content = subprocess.check_output(["git", "show", f"HEAD:{source}"], cwd=REPO)
                head_hash = hashlib.sha256(head_content).hexdigest()
                row["head_source_sha256"] = head_hash
                if worktree_exists:
                    row["working_source_sha256"] = sha(worktree_path)
                    if row["working_source_sha256"] != head_hash:
                        row["source_state"] = "working tree differs from current HEAD"
                    elif old_hash and old_hash == head_hash:
                        row["source_state"] = "same as f5"
                    elif old_hash:
                        row["source_state"] = "changed since f5"
                    else:
                        row["source_state"] = "present at current HEAD; no f5 source hash"
                else:
                    row["working_source_sha256"] = ""
                    row["source_state"] = "missing from worktree"
            else:
                row["head_source_sha256"] = ""
                row["working_source_sha256"] = sha(worktree_path) if worktree_exists else ""
                row["source_state"] = "absent at current HEAD; path remains in worktree" if worktree_exists else "absent at current HEAD and worktree"
        row["r14_basis"] = f"R13 disposition retained at current source state: {row.get('source_state', 'no source mapping')}"
        row["r14_effective_disposition"] = source_row["r13_effective_disposition"]
        match = next((d for d in overlay if d["review_item_id"] == source_row["review_item_id"]), None)
        if match and source_row["r13_effective_disposition"] == "Unresolved" and match["r14_effect"] == "changes current-source view":
            row["r14_effective_disposition"] = "Accepted with limitations"
            row["r14_basis"] = f"{match['task']} eligible review; exact source blob unchanged through {EXPECTED_HEAD}"
        elif match and match["r14_effect"].startswith("not carried forward"):
            row["r14_basis"] = f"{match['task']} accepted predecessor only; source differs at current HEAD; unresolved retained"
        elif match:
            row["r14_basis"] = f"{match['task']} eligible review; row already accepted in R13; no double count"
        effective_rows.append(row)

    counts = Counter(row["r14_effective_disposition"] for row in effective_rows)
    if counts != Counter({"Accepted with limitations": 84, "Unresolved": 12}):
        raise SystemExit(f"Unexpected R14 tally: {dict(counts)}")

    (OUT / "r13-source.csv").write_bytes(BASE.read_bytes())
    write_csv(OUT / "review-overlay.csv", list(overlay[0]), overlay)
    write_csv(OUT / "t188-candidate-aware-effective-r14.csv", effective_fields, effective_rows)
    (OUT / "input-verification.txt").write_text(
        "Reverified input receipts:\n"
        f"T.A. response batch: {ta_verify}\n"
        f"T.A. eligibility addendum: {eligibility_verify}\n"
        f"R.B. R6 response: {rb_verify}\n"
        f"R13 SHA-256: {sha(BASE)}\n"
        f"Current HEAD: {EXPECTED_HEAD}\nCurrent tree: {EXPECTED_TREE}\n",
        encoding="utf-8",
    )
    readme = f"""# T188 additive current-source reconciliation R14

This additive view carries forward only independently reviewed T188 decisions whose reviewed source file has the exact same Git blob at both the reviewed candidate and current HEAD `{EXPECTED_HEAD}` / tree `{EXPECTED_TREE}`, or whose reviewed removal remains absent in both trees. Historical R13 remains byte-preserved as `r13-source.csv` and is not edited.

Thirteen newly reconciled unresolved rows are T238–T240, T242, T244–T245, six T247 inventory removals, and T250. Each decision is `Accepted with limitations` at its own candidate; all six reviewed removed paths remain absent at the current tree. T246 is also an eligible Accepted-with-limitations decision, but its `Fido2HomeScreen.kt` source differs at current HEAD and it is deliberately not carried forward. The source-equivalence overlay records the reviewed commit/tree, exact source path/blob or retained removal state, eligibility and review reference. The T243 row was also checked but was already `Accepted with limitations` in R13, so it produces no count change.

R13 baseline: 96 rows; 71 Accepted with limitations / 25 Unresolved. R14 current-source view: 96 rows; 84 Accepted with limitations / 12 Unresolved. No rejected rows. This is a candidate-aware source overlay, not a new independent review of the entire current commit, a new device run, or evidence that test binaries/build environments are equivalent.

The following remain explicitly outside the carry-forward: the T252 successor review; T248's rejected predecessor and pending remediation review; T249 and T253; T254; all source paths changed since their accepted candidates; device/platform, heap, provider/native/OS, optimized production signing, release, hosted integration and overall T181/T188 closure.

`input-verification.txt` records re-run T206 checks. `reconcile_r14.py` rebuilds this output only if the current candidate, source equivalence, reviewer dispositions, eligibility and tally match the recorded prerequisites. Run it from the repository root with `python <this-folder>/reconcile_r14.py`.
"""
    (OUT / "README.md").write_text(readme, encoding="utf-8")

    files = sorted(path for path in OUT.iterdir() if path.is_file() and path.name != "SHA256SUMS.txt")
    manifest = "".join(f"{sha(path)}  {path.name}\n" for path in files)
    (OUT / "SHA256SUMS.txt").write_text(manifest, encoding="utf-8")

    # Verify the generated outputs, input preservation, and the exact two-part tally.
    if (OUT / "r13-source.csv").read_bytes() != BASE.read_bytes():
        raise SystemExit("R13 source ledger was not preserved byte-for-byte")
    with (OUT / "SHA256SUMS.txt").open("r", encoding="utf-8") as stream:
        for line in stream:
            digest, name = line.rstrip("\n").split("  ", 1)
            if sha(OUT / name) != digest:
                raise SystemExit(f"Generated manifest mismatch: {name}")
    verify_fields, verify_rows = read_csv(OUT / "t188-candidate-aware-effective-r14.csv")
    if len(verify_rows) != 96 or verify_fields[-2:] != ["r14_effective_disposition", "r14_basis"]:
        raise SystemExit("Generated R14 ledger schema/row count mismatch")
    verified_counts = Counter(row["r14_effective_disposition"] for row in verify_rows)
    if verified_counts != Counter({"Accepted with limitations": 84, "Unresolved": 12}):
        raise SystemExit(f"Generated R14 ledger tally mismatch: {dict(verified_counts)}")
    print("PASS: R13 preserved byte-for-byte; thirteen eligible accepted overlays; changed-source T246 retained unresolved; one already-accepted row not double-counted; 84/12 R14 tally; output manifest verified")


if __name__ == "__main__":
    main()
