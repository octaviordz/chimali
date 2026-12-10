import argparse
import hashlib
import json
import pathlib
import subprocess


ROOT = pathlib.Path(__file__).resolve().parent


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def sha(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(repo: pathlib.Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def observation(rel: str, run_id: str, api: int, model: str, device_kind: str) -> None:
    data = json.loads((ROOT / rel).read_text(encoding="utf-8-sig"))
    if data.get("runId") != run_id or data.get("case") != "process-termination":
        fail(f"wrong observation identity: {rel}")
    if data.get("status", "").startswith("Observed") is False or data.get("failureCode") is not None:
        fail(f"observation did not succeed: {rel}")
    if data.get("targetProcessKilled") is not True or data.get("scheduledDeadlineObserved") is not True:
        fail(f"termination or 30-second deadline was not observed: {rel}")
    observed = data.get("observation") or {}
    cleanup = data.get("testCleanup") or {}
    if observed.get("classification") != "marker-match" or observed.get("sensitiveFlag") is not True:
        fail(f"synthetic clip was not observed with sensitive metadata: {rel}")
    if cleanup.get("cleanupOutcome") != "clear-request-submitted" or cleanup.get("classification") != "absent":
        fail(f"ownership-checked observer cleanup was not verified absent: {rel}")
    if data.get("cleanupSucceeded") is not True:
        fail(f"post-run cleanup did not succeed: {rel}")
    if data.get("executionMode") != "device" or data.get("deviceKind") != device_kind:
        fail(f"collector device provenance mismatch: {rel}")
    if data.get("targetTerminationMethod") != "AmKillBackgroundProcess" or data.get("terminalOutcomeStatus") != "NoTerminalOutcomeObserved":
        fail(f"run does not demonstrate ordinary process termination without target terminal outcome: {rel}")
    if data.get("timingVerification") != "Verified":
        fail(f"scheduled-deadline timing was not verified: {rel}")
    identity = (ROOT / rel.replace("observation.json", "device-identity.txt")).read_text(encoding="utf-8-sig")
    if f"api={api}" not in identity or f"model={model}" not in identity:
        fail(f"device identity does not match expected cohort: {rel}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True)
    args = parser.parse_args()
    repo = pathlib.Path(args.repository).resolve()
    binding = json.loads((ROOT / "candidate-binding.json").read_text(encoding="utf-8"))
    candidate = binding["candidate_commit"]
    tree = git(repo, "rev-parse", f"{candidate}^{{tree}}")
    if tree != binding["candidate_tree"]:
        fail("candidate tree mismatch")
    manifest = json.loads((ROOT.parent / "candidate-run" / "manifest.json").read_text(encoding="utf-8-sig"))
    if manifest["run_id"] != binding["candidate_capture_run_id"] or manifest["git"]["source_commit"] != candidate:
        fail("candidate capture binding mismatch")
    if sha(ROOT.parent / "candidate-run" / "manifest.json") != binding["candidate_capture_manifest_sha256"]:
        fail("candidate capture manifest digest mismatch")

    for path, entry in binding["source_files"].items():
        candidate_blob = git(repo, "rev-parse", f"{candidate}:{path}")
        candidate_bytes = subprocess.check_output(["git", "-C", str(repo), "show", f"{candidate}:{path}"])
        if candidate_blob != entry["git_blob"] or hashlib.sha256(candidate_bytes).hexdigest() != entry["sha256"]:
            fail(f"source identity mismatch: {path}")
    for device_key, expected in (("api29-mi-a2", (29, "Mi A2", "physical-device")), ("api35-atd", (35, "Android ATD built for x86_64", "emulator"))):
        item = binding["observations"][device_key]
        observation(item["artifact"], item["run_id"], *expected)

    failed = json.loads((ROOT / binding["excluded_attempt"]["artifact"]).read_text(encoding="utf-8-sig"))
    if failed.get("failureCode") != "ObserverPreflightFailed" or failed.get("targetReady") is not None or failed.get("targetProcessKilled") is not False:
        fail("excluded API 29 preflight attempt unexpectedly progressed to clipboard publication/termination")
    if "not installed" not in binding["excluded_attempt"]["reason"]:
        fail("preflight limitation is not explained")

    for package in ("api29-mi-a2", "api35-atd"):
        lifecycle = (ROOT / package / "post-run-package-lifecycle.txt").read_text(encoding="utf-8-sig")
        if "pm path com.chimali.clipboardaudit => absent" not in lifecycle or "pm path com.chimali.clipboardaudit.test => absent" not in lifecycle:
            fail(f"audit packages not verified absent: {package}")

    sums = ROOT / "SHA256SUMS.txt"
    checked = 0
    for line in sums.read_text(encoding="utf-8").splitlines():
        digest, rel = line.split("  ", 1)
        path = (ROOT / pathlib.PurePosixPath(rel)).resolve()
        if not path.is_file() or sha(path) != digest:
            fail(f"checksum mismatch or missing artifact: {rel}")
        checked += 1
    print(f"PASS: candidate {candidate[:8]}; API 29/API 35 process-termination observations; cleanup receipts; {checked} supplement checksums")


if __name__ == "__main__":
    main()
