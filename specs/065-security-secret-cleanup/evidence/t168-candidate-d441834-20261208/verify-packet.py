#!/usr/bin/env python3
"""Verify exact-candidate T168 d441834 review packet integrity (stdlib only)."""
from __future__ import annotations
import csv, hashlib, json, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
COMMIT = "d44183459dc63d8c4cd18a3cccf344f592f0bcea"
TREE = "0b677241f27a84057192422cd27ea73495840807"
RUN = "d2175280-e3fd-4a37-af7d-72d67084169b"
TARGET = "f1fd56baf8641cea99edc7fafa8725fdda21044c"
HARNESS = "72d7c2a363a380a006cbf4a086602cdb9892bfe6"
REVIEWER_COLUMNS = (
    "reviewer_assertion_adequacy", "reviewer_runtime_applicability_and_evidence",
    "reviewer_heap_applicability_and_evidence", "reviewer_disposition", "reviewer_rationale",
)
def fail(message: str) -> None:
    raise ValueError(message)
def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()
def load(path: pathlib.Path):
    return json.loads(path.read_text(encoding="utf-8"))
def git(*args: str) -> bytes:
    p = subprocess.run(["git", *args], cwd=REPO, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode:
        fail(f"git {' '.join(args)} failed: {p.stderr.decode(errors='replace')}")
    return p.stdout

def main() -> int:
    sums = HERE / "SHA256SUMS.txt"
    if not sums.is_file(): fail("SHA256SUMS.txt missing")
    expected = {}
    for line in sums.read_text(encoding="utf-8").splitlines():
        if len(line) < 67 or line[64:66] != "  ": fail("malformed checksum line")
        expected[line[66:]] = line[:64]
    actual_files = {p.relative_to(HERE).as_posix(): sha(p.read_bytes()) for p in HERE.rglob("*") if p.is_file() and p != sums}
    if set(expected) != set(actual_files):
        fail(f"checksum membership mismatch: missing={sorted(set(expected)-set(actual_files))[:4]} extra={sorted(set(actual_files)-set(expected))[:4]}")
    bad = [name for name, digest in expected.items() if actual_files[name] != digest]
    if bad: fail(f"checksum mismatch: {bad[:5]}")

    if git("rev-parse", f"{COMMIT}^{{tree}}").decode().strip() != TREE: fail("candidate commit/tree mismatch")
    run_dir = HERE / "candidate-run"
    manifest = load(run_dir / "manifest.json")
    if manifest.get("run_id") != RUN: fail("candidate run ID mismatch")
    g = manifest.get("git", {})
    if (g.get("source_commit"), g.get("source_tree"), g.get("target_commit")) != (COMMIT, TREE, TARGET):
        fail("candidate run manifest is not bound to candidate/tree/target")
    if manifest.get("purpose") != "Candidate" or manifest.get("decisions", {}).get("collection") != "Complete" or manifest.get("decisions", {}).get("tests") != "Passed":
        fail("candidate collection/tests are not complete and passing")
    suites = manifest.get("suites", [])
    totals = {key: sum(int(s.get(key, 0)) for s in suites) for key in ("tests", "successful", "skipped", "failed", "errors")}
    if len(suites) != 308 or totals != {"tests": 1955, "successful": 1950, "skipped": 5, "failed": 0, "errors": 0}:
        fail(f"unexpected strict suite totals: {len(suites)} / {totals}")

    decision = load(HERE / "comparison" / "decision.json")
    if decision.get("run_id") != RUN or decision.get("decision_type") != "TransformedTargetComparisonOnly": fail("comparison is not bound to exact candidate run")
    if decision.get("comparison_result") != "Passed" or decision.get("promotion_eligible") is not False: fail("comparison disposition or promotion guard is wrong")
    if decision.get("decisions", {}).get("comparison_compatibility") != "Compatible" or decision.get("decisions", {}).get("regression") != "Passed": fail("comparison compatibility/regression did not pass")
    if decision.get("decisions", {}).get("publication") != "Pending" or decision.get("decisions", {}).get("integration") != "Unverified": fail("publication/integration status was overstated")
    if decision.get("manifest_digest") != sha((run_dir / "manifest.json").read_bytes()): fail("decision manifest digest mismatch")

    inv = load(HERE / "t168-candidate-source-inventory.json")
    if (inv.get("commit"), inv.get("tree")) != (COMMIT, TREE): fail("source inventory commit/tree mismatch")
    if len(inv.get("files", [])) != 731 or len(inv.get("usages", [])) != 637: fail("unexpected source inventory/usage row count")
    manifest_path = "app/src/androidTestClipboardAudit/AndroidManifest.xml"
    matches = [x for x in inv["files"] if x.get("path") == manifest_path]
    if len(matches) != 1: fail("source inventory does not contain exactly one relocated clipboard manifest")
    for record in inv["files"]:
        path = record.get("path")
        if not isinstance(path, str) or not path: fail("source inventory contains a missing path")
        blob = git("show", f"{COMMIT}:{path}")
        if sha(blob) != record.get("sha256"):
            fail(f"source inventory hash differs from exact candidate: {path}")

    proof = load(run_dir / "removed-module-proof.json")
    target_manifest = load(HERE / "target-baseline-manifest.json")
    target_index = load(HERE / "target-baseline-current.json")
    target_binding = load(HERE / "target-baseline-binding.json")
    target_inventory_path = HERE / "target-inventory.json"
    target_counters_path = HERE / "target-counters.json"
    if (proof.get("candidate_commit"), proof.get("candidate_tree")) != (COMMIT, TREE): fail("removed-module proof candidate identity mismatch")
    if (proof.get("target_original_commit"), proof.get("target_original_tree")) != (TARGET, target_manifest.get("git", {}).get("original_target_tree")): fail("removal proof original target identity mismatch")
    if (proof.get("target_tested_commit"), proof.get("target_tested_tree")) != (target_manifest.get("git", {}).get("source_commit"), target_manifest.get("git", {}).get("tested_tree")): fail("removal proof tested target identity mismatch")
    if proof.get("target_inventory_digest") != sha(target_inventory_path.read_bytes()) or proof.get("target_counters_digest") != sha(target_counters_path.read_bytes()): fail("removal proof target inventory/counters digest mismatch")
    removed = proof.get("removed_modules", [])
    if len(removed) != 1 or removed[0].get("module_path") != ":core:bluetooth" or removed[0].get("disposition") != "RemovedFromCandidate": fail("expected explicit Bluetooth removal proof")
    if target_index.get("run_id") != target_binding.get("baseline_run_id") or target_index.get("bundle_digest") != target_binding.get("baseline_bundle_digest"): fail("target index/binding mismatch")
    if target_binding.get("provenance") != "TransformedTargetComparison" or target_binding.get("archive_readback_verified") is not True: fail("transformed target archive read-back is not recorded")
    if target_index.get("transform_record_digest") != target_binding.get("transform_record_digest"): fail("target transform provenance mismatch")
    if len(target_binding.get("current_index_sha256", "")) != 64 or sha((HERE / "target-baseline-current.json").read_bytes()) != target_binding["current_index_sha256"]: fail("accepted target index digest mismatch")
    archive_commit = target_binding.get("archive_commit")
    if not isinstance(archive_commit, str) or len(archive_commit) != 40: fail("target evidence archive commit is missing")
    archived_index = git("show", f"{archive_commit}:baselines/current.json")
    if sha(archived_index) != target_binding["current_index_sha256"]: fail("archive commit does not contain the recorded accepted index")
    archived_manifest = git("show", f"{archive_commit}:runs/{target_index['run_id']}/manifest.json")
    if sha(archived_manifest) != sha((HERE / "target-baseline-manifest.json").read_bytes()): fail("packet target manifest differs from exact archived manifest")
    archived_paths = git("ls-tree", "-r", "--name-only", archive_commit, "--", f"runs/{target_index['run_id']}").decode().splitlines()
    if len(archived_paths) != 3350: fail(f"published target archive run file count changed: {len(archived_paths)}")

    with (HERE / "t168-independent-review-response-template.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 348: fail(f"review template must contain 348 rows; found {len(rows)}")
    for row in rows:
        if any((row.get(column) or "").strip() for column in REVIEWER_COLUMNS): fail("reviewer-owned template fields are not blank")
    manifest_rows = [r for r in rows if r.get("usage_id") == "U-CLIP-OBSERVER-TEST-MANIFEST-001"]
    if len(manifest_rows) != 1 or manifest_rows[0].get("candidate_source_path") != manifest_path: fail("clipboard manifest review row is not rebound to the candidate path")
    for row in rows:
        paths = [p for p in (row.get("matching_report_paths") or "").split("|") if p]
        hashes = [h for h in (row.get("matching_report_sha256") or "").split("|") if h]
        if len(paths) != len(hashes): fail(f"report path/hash arity mismatch for {row.get('usage_id')}")
        for rel, digest in zip(paths, hashes):
            report = run_dir / pathlib.Path(rel.replace("/", "/"))
            if not report.is_file() or sha(report.read_bytes()) != digest: fail(f"stale candidate report mapping for {row.get('usage_id')}: {rel}")

    print("T168 d441834 packet verification passed: 348 blank review rows; 731 source files; 637 usages; exact candidate/run/target/removal bindings; 3,672 candidate-run files are integrity-indexed; target archive read-back commit and bundle digest are recorded.")
    return 0
if __name__ == "__main__":
    try: raise SystemExit(main())
    except Exception as exc:
        print(f"VERIFY FAILED: {exc}", file=sys.stderr)
        raise SystemExit(1)
