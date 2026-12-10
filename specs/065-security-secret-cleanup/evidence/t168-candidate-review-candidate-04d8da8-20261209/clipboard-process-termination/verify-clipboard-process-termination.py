#!/usr/bin/env python3
"""Verify the candidate-bound T168 clipboard process-termination supplement."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path


root = Path(__file__).resolve().parent
repo = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None
errors = []


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args: str) -> str:
    if repo is None:
        raise RuntimeError("pass --repository <candidate-checkout>")
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


try:
    binding = load_json(root / "candidate-binding.json")
    evidence = load_json(root / "evidence-manifest.json")
except Exception as exc:
    print(f"FAIL: cannot read supplement binding: {exc}")
    sys.exit(1)

if evidence.get("schema") != "ChimaliT168ClipboardProcessTerminationSupplementV1":
    errors.append("unexpected evidence schema")
for field in ("candidate_commit", "candidate_tree", "capture_run_id"):
    if evidence.get(field) != binding.get(field):
        errors.append(f"evidence manifest {field} mismatch")
if evidence.get("candidate_binding_sha256") != sha(root / "candidate-binding.json"):
    errors.append("candidate-binding digest mismatch")

# Require both nested and enclosing integrity manifests to cover the exact file set.
actual = {
    p.relative_to(root).as_posix()
    for p in root.rglob("*")
    if p.is_file() and p.name != "SHA256SUMS.txt"
}
expected = set()
sum_file = root / "SHA256SUMS.txt"
if not sum_file.is_file():
    errors.append("nested checksum manifest missing")
else:
    for line in sum_file.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        try:
            digest, rel = line.split("  ", 1)
            path = root / rel
            expected.add(rel)
            if not path.is_file() or sha(path) != digest:
                errors.append(f"nested checksum mismatch: {rel}")
        except Exception:
            errors.append("malformed nested checksum entry")
if expected != actual:
    errors.append("nested checksum manifest does not cover the exact supplement files")

listed = evidence.get("artifacts_sha256", {})
listed_actual = {p for p in actual if p != "evidence-manifest.json"}
if set(listed) != listed_actual:
    errors.append("evidence manifest artifact list does not match supplement contents")
for rel, digest in listed.items():
    path = root / rel
    if not path.is_file() or sha(path) != digest:
        errors.append(f"evidence artifact digest mismatch: {rel}")

try:
    if git("rev-parse", f"{binding['candidate_commit']}^{{tree}}") != binding["candidate_tree"]:
        errors.append("candidate commit/tree mismatch")
    outside = [
        line
        for line in git("diff", "--name-only", binding["candidate_commit"], binding["build_commit"]).splitlines()
        if line and not line.startswith("specs/")
    ]
    if outside or binding.get("build_delta_outside_specs"):
        errors.append("build commit is not documentation/evidence-only relative to candidate")
    for path, record in binding.get("candidate_sources", {}).items():
        content = subprocess.check_output(
            ["git", "-C", str(repo), "show", f"{binding['candidate_commit']}:{path}"]
        )
        if hashlib.sha256(content).hexdigest() != record.get("sha256"):
            errors.append(f"candidate source SHA-256 mismatch: {path}")
        blob = git("rev-parse", f"{binding['candidate_commit']}:{path}")
        if blob != record.get("git_blob"):
            errors.append(f"candidate Git blob mismatch: {path}")
except Exception as exc:
    errors.append(f"candidate/source binding could not be verified: {exc}")

if len(binding.get("candidate_sources", {})) != 9:
    errors.append("expected nine candidate-bound build/harness sources")
if not (root / "build-output.txt").is_file() or "BUILD SUCCESSFUL" not in (root / "build-output.txt").read_text(encoding="utf-8-sig"):
    errors.append("successful audit APK build log is missing")
if binding.get("build_log_sha256") != sha(root / "build-output.txt"):
    errors.append("audit APK build log digest mismatch")
for apk in ("target_apk_sha256", "observer_apk_sha256"):
    value = binding.get(apk, "")
    if len(value) != 64 or any(c not in "0123456789abcdef" for c in value):
        errors.append(f"invalid APK digest: {apk}")
for rel, expected_hash in binding.get("merged_manifest_sha256", {}).items():
    if not (root / rel).is_file() or sha(root / rel) != expected_hash:
        errors.append(f"merged manifest digest mismatch: {rel}")

for name, expected_api in (("api29-mi-a2", 29), ("api35-atd", 35)):
    cohort = binding.get("observations", {}).get(name, {})
    folder = root / name
    try:
        record = load_json(folder / Path(cohort["json"]).name)
        if cohort.get("api") != expected_api or int((folder / "device-api.txt").read_text().strip()) != expected_api:
            errors.append(f"{name}: device API identity mismatch")
        if record.get("runId") != cohort.get("run_id") or record.get("case") != "process-termination":
            errors.append(f"{name}: run/case identity mismatch")
        if record.get("targetTerminationMethod") != "AmKillBackgroundProcess" or not record.get("targetProcessKilled") or record.get("targetForceStopped"):
            errors.append(f"{name}: termination was not ordinary background am kill")
        if not record.get("scheduledDeadlineObserved") or not record.get("timingVerification") == "Verified":
            errors.append(f"{name}: 30-second scheduled deadline was not verified")
        observation = record.get("observation") or {}
        if observation.get("classification") != "marker-match" or observation.get("sensitiveFlag") is not True:
            errors.append(f"{name}: synthetic sensitive marker was not observed after termination")
        if record.get("terminalOutcomeStatus") != "NoTerminalOutcomeObserved":
            errors.append(f"{name}: target terminal outcome status mismatch")
        cleanup = record.get("testCleanup") or {}
        if cleanup.get("classification") != "absent" or cleanup.get("cleanupOutcome") != "clear-request-submitted" or record.get("syntheticMarkerCleanupStatus") != "verified-absent-after-clear-request":
            errors.append(f"{name}: observer cleanup was not ownership-checked and verified")
        if record.get("cleanupSucceeded") is not True:
            errors.append(f"{name}: runner cleanup failed")
        if record.get("executionMode") == "physical-device" and expected_api == 35:
            device_model = (folder / "device-model.txt").read_text(encoding="utf-8-sig").strip()
            if "ATD" not in device_model or "Android Test ATD" not in binding.get("collector_execution_mode_caveat", ""):
                errors.append("API 35 device kind disagrees with the collector's executionMode label")
        for package in ("target", "observer"):
            uninstalled = (folder / f"uninstall-{package}.txt").read_text(encoding="utf-8-sig").strip()
            absent = (folder / f"verify-{package}-absent.txt").read_text(encoding="utf-8-sig").strip()
            if uninstalled != "Success" or absent:
                errors.append(f"{name}: {package} audit package cleanup/absence not verified")
    except Exception as exc:
        errors.append(f"{name}: observation/evidence could not be verified: {exc}")

failed = binding.get("api35_unconfirmed_attempt", {})
try:
    failed_record = load_json(root / failed["json"])
    if failed_record.get("runId") != failed.get("run_id") or failed_record.get("case") != "process-termination":
        errors.append("API 35 failed-attempt identity mismatch")
    if failed_record.get("status") != "Unverified (controller or observation failure)" or failed_record.get("failureCode") != "TargetProcessTerminationFailed" or failed_record.get("targetProcessKilled") is not False:
        errors.append("API 35 failed am-kill attempt was not accurately retained")
    if failed_record.get("cleanupSucceeded") is not True:
        errors.append("API 35 failed attempt did not complete harness cleanup")
except Exception as exc:
    errors.append(f"API 35 failed attempt could not be verified: {exc}")

if errors:
    print("FAIL: " + "; ".join(errors))
    sys.exit(1)
print("PASS: candidate/source bindings, nested hashes, API 29/API 35 observations, 30-second deadline, ownership-checked cleanup, and audit-package removal")
print("LIMIT: ordinary am kill only; no automatic cleanup after death, force-stop, production R8/signing, OEM-wide, or provider/native erasure claim")
