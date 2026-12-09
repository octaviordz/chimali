import csv
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path(r"D:\temp\chimali-sec065-remediation-ebbfcd")
PRIOR_CANDIDATE = "9972d843a02d1f924519e8c8f5875feb67ea22d6"
PRIOR_RESPONSE = HERE / "prior-review/t168-independent-review-response-completed.csv"
PRIOR_REMOVALS = HERE / "prior-review/removed-passkey-usage-review-completed.csv"


def fail(message):
    raise SystemExit("FAIL: " + message)


def csv_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def git_tree(commit):
    return subprocess.check_output(
        ["git", "-C", str(REPO), "rev-parse", commit + "^{tree}"], text=True
    ).strip()


def git_files(commit):
    raw = subprocess.check_output(
        ["git", "-C", str(REPO), "ls-tree", "-rz", "--full-tree", commit]
    )
    result = {}
    for item in raw.split(b"\0"):
        if not item:
            continue
        metadata, path = item.split(b"\t", 1)
        result[path.decode("utf-8")] = metadata.decode("ascii").split()[2]
    return result


def main():
    binding = json.loads((HERE / "candidate-binding.json").read_text(encoding="utf-8-sig"))
    candidate = binding["candidate_commit"]
    if candidate != "c7160da1d692542e2e938230d7eca1f520a34d5e":
        fail("unexpected candidate commit")
    if git_tree(candidate) != binding["candidate_tree"]:
        fail("candidate tree mismatch")
    if git_tree(PRIOR_CANDIDATE) != "e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b":
        fail("prior candidate tree mismatch")

    prior_rows = csv_rows(PRIOR_RESPONSE)
    focus_rows = csv_rows(HERE / "review-response-template.csv")
    carry_rows = csv_rows(HERE / "carry-forward-review-template.csv")
    prior_by_id = {row["usage_id"]: row for row in prior_rows}
    focus_ids = {row["usage_id"] for row in focus_rows}
    carry_by_id = {row["usage_id"]: row for row in carry_rows}
    if len(prior_rows) != 348 or len(prior_by_id) != 348:
        fail("prior response must contain 348 unique main rows")
    if len(focus_ids) != 12 or len(focus_ids) != len(focus_rows):
        fail("focused response template must contain 12 unique rows")
    expected_carry = set(prior_by_id) - focus_ids
    if len(carry_rows) != 336 or len(carry_by_id) != 336 or set(carry_by_id) != expected_carry:
        fail("carry-forward template must cover exactly the other 336 main rows")

    current_files = git_files(candidate)
    prior_files = git_files(PRIOR_CANDIDATE)
    prior_fields = (
        "reviewer_assertion_adequacy",
        "reviewer_runtime_applicability_and_evidence",
        "reviewer_heap_applicability_and_evidence",
        "reviewer_disposition",
        "reviewer_rationale",
        "supplemental_evidence_paths",
        "supplemental_evidence_sha256",
    )
    for usage_id, row in carry_by_id.items():
        prior = prior_by_id[usage_id]
        path = prior["candidate_source_path"]
        current_blob = current_files.get(path, "")
        prior_blob = prior_files.get(path, "")
        expected_state = (
            "AbsentFromBothCandidates"
            if not current_blob and not prior_blob
            else "RemovedAtC716"
            if not current_blob
            else "UnchangedFromPriorCandidate"
            if current_blob == prior_blob
            else "ChangedFromPriorCandidate"
        )
        if row["source_path"] != path or row["prior_candidate_commit"] != PRIOR_CANDIDATE:
            fail("prior source identity mismatch: " + usage_id)
        if row["prior_candidate_source_sha256"] != prior["candidate_source_sha256"]:
            fail("prior source digest mismatch: " + usage_id)
        if row["prior_candidate_source_git_blob"] != prior_blob:
            fail("prior Git blob mismatch: " + usage_id)
        if row["c716_source_state"] != expected_state or row["c716_source_git_blob"] != current_blob:
            fail("c716 source status/blob mismatch: " + usage_id)
        for field in prior_fields:
            if row["prior_" + field] != prior.get(field, ""):
                fail("prior disposition/evidence mismatch: " + usage_id + " / " + field)
        if row["reviewer_carry_forward_disposition"] or row["reviewer_carry_forward_rationale"]:
            fail("carry-forward reviewer fields must remain blank: " + usage_id)

    removal_rows = csv_rows(HERE / "removed-passkey-carry-forward-template.csv")
    prior_removal_rows = csv_rows(PRIOR_REMOVALS)
    prior_removal_by_id = {row["usage_id"]: row for row in prior_removal_rows}
    removal_by_id = {row["usage_id"]: row for row in removal_rows}
    if len(removal_rows) != 6 or len(removal_by_id) != 6 or set(removal_by_id) != set(prior_removal_by_id):
        fail("removed-Passkey template must cover exactly six prior removal rows")
    for usage_id, row in removal_by_id.items():
        prior = prior_removal_by_id[usage_id]
        path = prior["source_path"]
        if path in current_files:
            fail("removed source unexpectedly exists in c716: " + path)
        if row["source_path"] != path or row["prior_source_sha256"] != prior["prior_source_sha256"]:
            fail("removed source identity mismatch: " + usage_id)
        if row["prior_candidate_commit"] != PRIOR_CANDIDATE or row["prior_candidate_tree"] != git_tree(PRIOR_CANDIDATE):
            fail("removed row prior candidate mismatch: " + usage_id)
        if row["prior_review_disposition"] != prior["reviewer_disposition"] or row["prior_review_scope"] != prior["scope"]:
            fail("removed row prior review mismatch: " + usage_id)
        if row["c716_candidate_commit"] != candidate or row["c716_candidate_tree"] != binding["candidate_tree"]:
            fail("removed row c716 identity mismatch: " + usage_id)
        if row["c716_source_present"] != "false" or row["c716_source_git_blob"]:
            fail("removed row c716 source status mismatch: " + usage_id)
        if row["reviewer_carry_forward_disposition"] or row["reviewer_carry_forward_rationale"]:
            fail("removed row reviewer fields must remain blank: " + usage_id)

    print("PASS: exact c716 and 9972 trees; 336 carry-forward rows; 333 identical sources, 3 absent in both; six removed-Passkey rows; reviewer fields blank")


if __name__ == "__main__":
    main()
