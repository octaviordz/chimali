#!/usr/bin/env python3
"""Fail-closed verifier for the candidate-bound VaultViewModel deletion heap follow-up."""
from __future__ import annotations
import hashlib, json, os, pathlib, re, subprocess, sys, xml.etree.ElementTree as ET

PACKET = pathlib.Path(__file__).resolve().parent
REPO = PACKET.parents[4]
EXPECTED_COMMIT = "a06cf6400fae57c991cbf2a4be97ded66fce269f"
EXPECTED_TREE = "aeed8e59a53375f9da513773564584bb4ac2cd26"
TEST_NAME = "vaultViewModelDeleteClearsSyntheticListedItemOwners"


def sha(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def require(ok: bool, reason: str) -> None:
    if not ok:
        raise ValueError(reason)


def git_blob(commit: str, path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(REPO), "show", f"{commit}:{path}"])


def verify() -> None:
    manifest = json.loads((PACKET / "evidence-manifest.json").read_text(encoding="utf-8"))
    candidate = manifest["candidate"]
    require(manifest["schema"] == "chimali.t168.candidate-heap-viewmodel-delete.v1", "unexpected evidence schema")
    require(candidate["commit"] == EXPECTED_COMMIT and candidate["tree"] == EXPECTED_TREE, "candidate identity mismatch")
    run = json.loads((PACKET.parent / "candidate-run" / "manifest.json").read_text(encoding="utf-8"))
    require(run["run_id"] == candidate["capture_run"] and run["git"]["source_commit"] == EXPECTED_COMMIT and run["git"]["source_tree"] == EXPECTED_TREE, "coverage capture identity mismatch")
    source = manifest["cohort"]["source_path"]
    blob = git_blob(EXPECTED_COMMIT, source)
    require(hashlib.sha256(blob).hexdigest() == manifest["cohort"]["source_sha256"], "test source is not bound to candidate commit")
    require(manifest["cohort"]["test_method"].endswith("#" + TEST_NAME), "unexpected heap test method")
    require(manifest["cohort"]["variant"] == "heapAudit", "unexpected test variant")
    raw = pathlib.Path(manifest["analysis"]["raw_artifact_directory"])
    require(raw.is_dir() and manifest["analysis"]["raw_hprof_files_in_git"] is False and manifest["analysis"]["marker_values_in_git"] is False, "restricted raw directory or privacy flags missing")
    require(manifest["analysis"]["raw_artifact_directory_inheritance_disabled"] is True, "raw directory ACL inheritance is enabled")
    if os.name == "nt":
        acl = subprocess.run(["icacls", str(raw)], capture_output=True, text=True, check=False)
        require(acl.returncode == 0, "cannot inspect restricted raw directory ACL")
        text = acl.stdout.lower()
        principals = {x["identity"].lower() for x in manifest["analysis"]["raw_artifact_acl"]}
        require(len(principals) == 2 and all(p in text for p in principals), "restricted raw ACL principal mismatch")
        require(not any(x in text for x in ("everyone:", "builtin\\users:", "authenticated users:")), "broad raw directory ACL detected")
    require(manifest["analysis"]["inspector_source_sha256"] == hashlib.sha256(git_blob(EXPECTED_COMMIT, manifest["analysis"]["inspector_source_path"])).hexdigest(), "analyzer source digest mismatch")
    expected_stages = {"baseline", "active", "deleted", "terminal"}
    require(len(manifest["runs"]) == 2, "expected exactly two device cohorts")
    for item in manifest["runs"]:
        api = str(item["device"]["api_level"])
        require(item["device"]["api_level"] in (29, 35), "unexpected device API")
        require(item["test_result"]["captured_checkpoints"] == 4 and len(item["test_result"]["raw_artifacts"]) == 4 and len(item["test_result"]["sanitized_analyses"]) == 4, f"{api}: expected four bound stages")
        xml_path = PACKET / item["test_result"]["junit_xml"]
        require(sha(xml_path) == item["test_result"]["junit_sha256"], f"{api}: JUnit digest mismatch")
        suite = ET.parse(xml_path).getroot()
        require(suite.tag == "testsuites" and suite.attrib.get("tests") == "1" and suite.attrib.get("failures") == "0" and suite.attrib.get("errors") == "0" and suite.attrib.get("skipped") == "0", f"{api}: JUnit test did not pass cleanly")
        case = suite.find(".//testcase")
        require(case is not None and case.attrib.get("name") == TEST_NAME, f"{api}: JUnit case mismatch")
        summary = json.loads((PACKET / item["test_result"]["capture_summary"]).read_text(encoding="utf-8"))
        require(summary["instrumentationExitCode"] == 0 and not summary["cleanupErrors"] and len(summary["stages"]) == 4, f"{api}: capture did not complete cleanly")
        require(sha(PACKET / item["test_result"]["capture_summary"]) == item["test_result"]["capture_summary_sha256"], f"{api}: capture summary digest mismatch")
        require(sha(PACKET / item["test_result"]["instrumentation_log"]) == item["test_result"]["instrumentation_sha256"], f"{api}: instrumentation digest mismatch")
        raw_by_stage = {x["stage"]: x for x in item["test_result"]["raw_artifacts"]}
        reports = {x["stage"]: x for x in item["test_result"]["sanitized_analyses"]}
        require(set(raw_by_stage) == expected_stages and set(reports) == expected_stages, f"{api}: stage set mismatch")
        require(sha(raw / f"{item['run_id']}_expected-markers.txt") == item["test_result"]["expected_marker_dictionary_sha256"], f"{api}: marker dictionary digest mismatch")
        stage_counts: dict[str, dict[int, int]] = {}
        for stage in sorted(expected_stages):
            r = raw_by_stage[stage]
            raw_path = raw / r["file"]
            require(raw_path.is_file() and raw_path.stat().st_size == r["bytes"] and sha(raw_path) == r["sha256"], f"{api}/{stage}: raw HPROF mismatch")
            report = PACKET / reports[stage]["path"]
            require(report.is_file() and sha(report) == reports[stage]["sha256"], f"{api}/{stage}: sanitized report mismatch")
            body = report.read_text(encoding="utf-8-sig")
            require("B64:" not in body and "CONTROL:" not in body, f"{api}/{stage}: marker values may have leaked")
            counts = {int(n): int(rooted) for n, rooted in re.findall(r"marker=(\d+) kind=[^ ]+ hits=\d+ rooted=(\d+)", body)}
            require(set(counts) == {1, 2, 3, 4}, f"{api}/{stage}: expected three target markers and one positive control")
            require(counts[4] >= 1, f"{api}/{stage}: positive control was not strongly rooted")
            if stage == "active":
                require(all(counts[n] >= 1 for n in (1, 2, 3)), f"{api}: target markers were not observed rooted while active")
            if stage in ("deleted", "terminal"):
                require(all(counts[n] == 0 for n in (1, 2, 3)), f"{api}/{stage}: a synthetic target remained strongly rooted")
            stage_counts[stage] = counts
        require(item["test_result"]["instrumentation_exit_code"] == 0, f"{api}: instrumentation failed")
        for key in ("path", "sha256"):
            cleanup = manifest["audit_package_cleanup"]["api29" if item["device"]["api_level"] == 29 else "api35"]
            require((PACKET / cleanup["path"]).is_file() and sha(PACKET / cleanup["path"]) == cleanup["sha256"], f"{api}: cleanup receipt hash mismatch")
    require(not list(PACKET.rglob("*.hprof")), "raw HPROF unexpectedly included in packet")
    require(not list(PACKET.rglob("*expected-markers.txt")), "raw marker dictionary unexpectedly included in packet")
    print("PASS: candidate binding, two JUnit runs, eight raw HPROF digests, eight sanitized analyses, root-control expectations, privacy, and ACL checks")


if __name__ == "__main__":
    try:
        verify()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)



