#!/usr/bin/env python3
import csv, hashlib, json, pathlib, subprocess, xml.etree.ElementTree as ET

P = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path(subprocess.run(["git", "-C", str(P), "rev-parse", "--show-toplevel"], check=True, text=True, capture_output=True).stdout.strip())

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def need(value, message):
    if not value:
        raise SystemExit("FAIL: " + message)

for line in (P / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
    if line.strip():
        expected, rel = line.split("  ", 1)
        need((P / rel).is_file() and sha(P / rel) == expected, "packet checksum: " + rel)

b = json.loads((P / "candidate-binding.json").read_text(encoding="utf-8"))
m = json.loads((P / "capture-manifest.json").read_text(encoding="utf-8"))
d = json.loads((P / "comparison-decision.json").read_text(encoding="utf-8"))
i = json.loads((P / "target-baseline/current.json").read_text(encoding="utf-8"))
tm = json.loads((P / "target-baseline/manifest.json").read_text(encoding="utf-8"))
proof = json.loads((P / "removed-module-proof.json").read_text(encoding="utf-8"))
need(m["run_id"] == b["capture_run_id"] and m["git"]["source_commit"] == b["candidate_commit"] and m["git"]["source_tree"] == b["candidate_tree"] and m["git"]["tested_tree"] == b["candidate_tree"], "candidate/capture identity")
need(sha(P / "capture-manifest.json") == b["capture_manifest_sha256"], "capture manifest digest")
need(m["decisions"]["collection"] == "Complete" and m["decisions"]["tests"] == "Passed", "capture status")
need(m["git"]["target_commit"] == i["target_commit"] == b["target_baseline"]["target_commit"], "target commit identity")
need(i["provenance"] == "TransformedTargetComparison" and i["run_id"] == tm["run_id"] == b["target_baseline"]["run_id"], "accepted target identity")
need(tm["git"]["source_commit"] == i["tested_commit"] and tm["git"]["source_tree"] == i["tested_tree"] and tm["git"]["original_target_tree"] == i["target_tree"], "transformed target identities")
need(sha(P / "target-baseline/current.json") == b["target_baseline"]["index_sha256"] and sha(P / "target-baseline/manifest.json") == b["target_baseline"]["manifest_sha256"], "baseline index/manifest digest")
need(sha(P / "target-baseline/inventory.json") == b["target_baseline"]["inventory_sha256"] and sha(P / "target-baseline/counters.json") == b["target_baseline"]["counters_sha256"], "baseline inventory/counters digest")

artifacts = {x["path"]: x["sha256"] for x in m["artifacts"]}
need(sha(P / "capture-counters.json") == artifacts["counters.json"] == b["candidate_counters_sha256"], "candidate counters")
need(sha(P / "capture-inventory.json") == artifacts["inventory.json"] == b["candidate_inventory_sha256"], "candidate inventory")
need(sha(P / "removed-module-proof.json") == artifacts["removed-module-proof.json"] == b["removed_module_proof_sha256"], "removed-module proof artifact")
need(proof["candidate_commit"] == b["candidate_commit"] and proof["candidate_tree"] == b["candidate_tree"] and proof["target_original_commit"] == i["target_commit"] and proof["target_original_tree"] == i["target_tree"], "removed-module proof identities")
need(proof["target_inventory_digest"] == sha(P / "target-baseline/inventory.json") and proof["target_counters_digest"] == sha(P / "target-baseline/counters.json"), "removed-module proof target digests")
need(len(proof["removed_modules"]) == 1 and proof["removed_modules"][0]["module_path"] == ":core:bluetooth" and proof["removed_modules"][0]["disposition"] == "RemovedFromCandidate", "removed module disposition")

for rel, expected in b["candidate_source_sha256"].items():
    blob = subprocess.run(["git", "-C", str(ROOT), "show", b["candidate_commit"] + ":" + rel], check=True, capture_output=True).stdout
    need(hashlib.sha256(blob).hexdigest() == expected == sha(P / "sources" / pathlib.Path(rel).name), "candidate source: " + rel)

need(len(b["candidate_reports"]) == 2, "expected both active implementations")
for rb in b["candidate_reports"]:
    report = P / rb["local_path"]
    need(sha(report) == rb["sha256"] == artifacts[rb["report_path"]], "report digest: " + rb["label"])
    x = ET.parse(report).getroot()
    need(x.get("name") == rb["suite_name"] and (x.get("tests"), x.get("failures"), x.get("errors"), x.get("skipped", "0")) == (str(rb["tests"]), str(rb["failures"]), str(rb["errors"]), str(rb["skipped"])), "JUnit counters: " + rb["label"])
    case_names = {c.get("name", "").removesuffix("()") for c in x.findall("testcase")}
    need(set(rb["required_cases"]).issubset(case_names), "required ownership cases: " + rb["label"])
    suite_rows = [s for s in m["suites"] if s["suite_name"] == rb["suite_name"]]
    need(len(suite_rows) == 1 and suite_rows[0]["tests"] == rb["tests"] and suite_rows[0]["successful"] == rb["tests"] and suite_rows[0]["failed"] == 0 and suite_rows[0]["errors"] == 0 and suite_rows[0]["skipped"] == 0, "manifest suite counters: " + rb["label"])

need(d["run_id"] == m["run_id"] and d["decision_type"] == "TransformedTargetComparisonOnly" and d["comparison_only"] is True and d["comparison_result"] == "Passed" and d["promotion_eligible"] is False, "comparison classification")
need(d["decisions"]["collection"] == "Complete" and all(d["decisions"][k] == "Passed" for k in ("tests", "floors", "regression")) and d["decisions"]["comparison_compatibility"] == "Compatible" and d["decisions"]["publication"] == "Pending" and d["decisions"]["integration"] == "Unverified", "comparison decision limits")
need(sha(P / "comparison-decision.json") == b["comparison_decision_sha256"], "comparison decision digest")
prior = json.loads((P / "prior-review-row.json").read_text(encoding="utf-8"))
need(prior["usage_id"] == b["review_scope"] and prior["reviewer_disposition"] == "Unresolved" and b["prior_disposition"] == "Unresolved", "historical review context")
with (P / "review-response-template.csv").open(encoding="utf-8", newline="") as stream:
    response = list(csv.DictReader(stream))
need(len(response) == 1 and response[0]["usage_id"] == b["review_scope"] and all(not response[0][k] for k in response[0] if k.startswith("reviewer_")), "single blank reviewer response row")
print("PASS: candidate/capture/tree, both SnapshotRepository implementations, source/report bindings, transformed baseline, removal proof, comparison-only decision, prior review context, and blank response template verified")
