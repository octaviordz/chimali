import hashlib
import json
import pathlib
import shutil
import subprocess


ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parents[4]
CANDIDATE = "703dc5e15aa780c0badae3d9ca947f819b348b07"
TREE = "d0b8bf74853fafe0738914872dfbd56e637161af"
CAPTURE_RUN = "72820c5a-475c-4810-9cb7-56cc9161613a"
TEMP = pathlib.Path(r"D:\temp")
API29 = "t168-703-api29-process-term-20261210"
API35 = "t168-703-api35-process-term-20261210"
API29_REPEAT = "t168-703-api29-process-term-repeat-20261210"
SOURCE_PATHS = [
    "app/build.gradle.kts",
    "app/src/clipboardAudit/AndroidManifest.xml",
    "app/src/clipboardAudit/java/com/chimali/security/ClipboardTargetCopyActivity.kt",
    "app/src/androidTestClipboardAudit/AndroidManifest.xml",
    "app/src/androidTest/java/com/chimali/security/ClipboardObserverActivity.java",
    "app/src/androidTest/kotlin/com/chimali/security/ClipboardObserverIsolationTest.kt",
    "tools/security/run-clipboard-observation.ps1",
    "tools/security/clipboard-observation-classification.ps1",
    "gradle/wrapper/gradle-wrapper.properties",
]


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_file(path: pathlib.Path) -> str:
    return sha_bytes(path.read_bytes())


def git(repo: pathlib.Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def copy(src: pathlib.Path, relative: str) -> pathlib.Path:
    dst = ROOT / relative
    dst.parent.mkdir(parents=True, exist_ok=True)
    if relative == "build-output.txt":
        text = src.read_text(encoding="utf-8", errors="replace")
        dst.write_text("\n".join(line.rstrip(" \t") for line in text.splitlines()) + "\n", encoding="utf-8")
    else:
        shutil.copy2(src, dst)
    return dst


def read_observation(relative: str) -> dict:
    return json.loads((ROOT / relative).read_text(encoding="utf-8-sig"))


def main() -> None:
    if git(REPO, "rev-parse", f"{CANDIDATE}^{{tree}}") != TREE:
        raise SystemExit("candidate tree identity mismatch")
    run_manifest = json.loads((ROOT.parent / "candidate-run" / "manifest.json").read_text(encoding="utf-8-sig"))
    if run_manifest["run_id"] != CAPTURE_RUN or run_manifest["git"]["source_commit"] != CANDIDATE:
        raise SystemExit("candidate capture identity mismatch")

    source_records = {}
    for rel in SOURCE_PATHS:
        candidate_blob = subprocess.check_output(["git", "-C", str(REPO), "rev-parse", f"{CANDIDATE}:{rel}"], text=True).strip()
        candidate_bytes = subprocess.check_output(["git", "-C", str(REPO), "show", f"{CANDIDATE}:{rel}"])
        working_bytes = (REPO / rel).read_bytes()
        if candidate_bytes != working_bytes:
            raise SystemExit(f"working source does not match exact candidate: {rel}")
        source_records[rel] = {"git_blob": candidate_blob, "sha256": sha_bytes(candidate_bytes)}

    api29_dir = TEMP / "t168-703-api29-process-term-20261210"
    api35_dir = TEMP / "t168-703-api35-process-term-20261210"
    copy(api29_dir / f"clipboard-observation-{API29_REPEAT}.json", "api29-mi-a2/observation.json")
    copy(api29_dir / "device-identity.txt", "api29-mi-a2/device-identity.txt")
    copy(api29_dir / "package-lifecycle.txt", "api29-mi-a2/post-run-package-lifecycle.txt")
    copy(api29_dir / f"clipboard-observation-{API29}.json", "attempts/api29-preflight-not-installed/observation.json")
    copy(api35_dir / f"clipboard-observation-{API35}.json", "api35-atd/observation.json")
    copy(api35_dir / "device-identity.txt", "api35-atd/device-identity.txt")
    copy(api35_dir / "package-lifecycle.txt", "api35-atd/post-run-package-lifecycle.txt")
    copy(TEMP / "t168-703-clipboard-audit-build-20261210.txt", "build-output.txt")

    target_apk = REPO / "app/build/outputs/apk/clipboardAudit/app-clipboardAudit.apk"
    observer_apk = REPO / "app/build/outputs/apk/androidTest/clipboardAudit/app-clipboardAudit-androidTest.apk"
    host_commit = git(REPO, "rev-parse", "HEAD")
    host_tree = git(REPO, "rev-parse", "HEAD^{tree}")
    host_diff = git(REPO, "diff", "--name-only", CANDIDATE).splitlines()
    non_spec_delta = [p for p in host_diff if not p.startswith("specs/")]
    if non_spec_delta:
        raise SystemExit(f"build checkout contains non-spec source delta from candidate: {non_spec_delta}")

    binding = {
        "schema": "ChimaliT168ClipboardProcessTerminationSupplementV1",
        "candidate_commit": CANDIDATE,
        "candidate_tree": TREE,
        "candidate_capture_run_id": CAPTURE_RUN,
        "candidate_capture_manifest_sha256": sha_file(ROOT.parent / "candidate-run" / "manifest.json"),
        "build_checkout_commit": host_commit,
        "build_checkout_tree": host_tree,
        "build_checkout_non_spec_delta_from_candidate": non_spec_delta,
        "build_command": ".\\gradlew.bat --no-daemon --console=plain -PchimaliClipboardAudit=true :app:assembleClipboardAudit :app:assembleClipboardAuditAndroidTest",
        "build_output_sha256": sha_file(ROOT / "build-output.txt"),
        "target_apk": {"path": "app/build/outputs/apk/clipboardAudit/app-clipboardAudit.apk", "bytes": target_apk.stat().st_size, "sha256": sha_file(target_apk)},
        "observer_apk": {"path": "app/build/outputs/apk/androidTest/clipboardAudit/app-clipboardAudit-androidTest.apk", "bytes": observer_apk.stat().st_size, "sha256": sha_file(observer_apk)},
        "source_files": source_records,
        "observations": {
            "api29-mi-a2": {"run_id": API29_REPEAT, "artifact": "api29-mi-a2/observation.json", "serial": "2ac6876", "api": 29, "model": "Mi A2"},
            "api35-atd": {"run_id": API35, "artifact": "api35-atd/observation.json", "serial": "emulator-5554", "api": 35, "model": "Android ATD built for x86_64"},
        },
        "excluded_attempt": {"run_id": API29, "artifact": "attempts/api29-preflight-not-installed/observation.json", "classification": "Unverified", "reason": "Observer preflight failed because audit packages were not installed; no target publication or process termination occurred."},
        "scope": "Synthetic clipboard/process observation only; not the production password-copy path, force-stop, OS history/sync, OEM-wide behavior, production R8/signing, or memory/provider erasure.",
    }
    (ROOT / "candidate-binding.json").write_text(json.dumps(binding, indent=2) + "\n", encoding="utf-8")
    (ROOT / "source-digests.json").write_text(json.dumps(source_records, indent=2) + "\n", encoding="utf-8")
    (ROOT / "README.md").write_text(
        f"""# Candidate {CANDIDATE[:8]} clipboard process-termination supplement

This supplement is bound to candidate `{CANDIDATE}` / tree `{TREE}` and its full API 35 capture `{CAPTURE_RUN}`. The audit APKs were rebuilt from a docs-only descendant checkout; every listed build/harness source file matches the candidate Git blob and SHA-256. APK binaries are not included; their byte counts and SHA-256 digests are recorded in `candidate-binding.json`.

## Observations

- Physical Xiaomi Mi A2, API 29, run `{API29_REPEAT}`: the synthetic sensitive clip remained observable as `marker-match` after ordinary `am kill` and after the scheduled 30-second deadline. The independent observer then requested ownership-checked clearing and observed `absent`; cleanup succeeded.
- Android Test ATD, API 35, run `{API35}`: same bounded result; the clip remained as `marker-match` with `sensitiveFlag=true` after ordinary `am kill` and the deadline, then the ownership-checked observer clear was verified absent. `device-identity.txt` confirms this was an emulator.
- An initial API 29 invocation `{API29}` is retained under `attempts/`. It failed preflight because the audit packages were not yet installed; it did not publish a clip or terminate the target and is excluded from the successful cohort.

These results document the process-dependent limit of a scheduled cleanup attempt. They do not claim the app clears clipboard contents after process termination. This is synthetic audit-harness behavior, not an end-to-end test of the production `PasswordDetailScreen` / clipboard manager path. No real password or credential was copied. Both audit packages were removed after the test runs; a separate repeat install/uninstall receipt confirms they are absent now.

## Verification

Run `python -B verify-clipboard-process-termination.py --repository <candidate-checkout>`. `SHA256SUMS.txt` covers each file in this supplement except itself. The enclosing candidate packet manifest also covers these files.
""",
        encoding="utf-8",
    )

    sums = []
    for path in sorted((p for p in ROOT.rglob("*") if p.is_file() and p.name not in {"SHA256SUMS.txt", "evidence-manifest.json"}), key=lambda p: p.relative_to(ROOT).as_posix()):
        sums.append(f"{sha_file(path)}  {path.relative_to(ROOT).as_posix()}")
    (ROOT / "SHA256SUMS.txt").write_text("\n".join(sums) + "\n", encoding="utf-8")
    manifest = {p.relative_to(ROOT).as_posix(): sha_file(p) for p in sorted(ROOT.rglob("*")) if p.is_file() and p.name not in {"SHA256SUMS.txt", "evidence-manifest.json"}}
    (ROOT / "evidence-manifest.json").write_text(json.dumps({"schema": "ChimaliT168ClipboardSupplementManifestV1", "files": manifest}, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"candidate": CANDIDATE, "artifacts": len(manifest), "api29": read_observation("api29-mi-a2/observation.json")["status"], "api35": read_observation("api35-atd/observation.json")["status"]}, indent=2))


if __name__ == "__main__":
    main()
