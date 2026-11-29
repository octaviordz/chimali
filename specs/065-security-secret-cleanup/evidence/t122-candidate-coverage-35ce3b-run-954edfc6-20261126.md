# Refreshed candidate coverage capture — 2026-11-26

## Candidate and harness

- Product candidate: commit `35ce3b6b156bb33be842a360be3e918d6972eda3`, tree `7da64e73fc857541414ff440e78f779ca88a2790`; clean before and after capture.
- Coverage harness: commit `f5868abf57e9229e21a524ecaf0c2102fc8510bd`, tree `d354e816509617d11078d1dd58c3b7b0cd40e2ac`; clean. This harness keeps Android test exclusion files in `/data/local/tmp` so a Gradle test-package reinstall cannot remove them mid-run.
- Run ID: `954edfc6-e7a8-428c-8445-b7bc54f3deed`.
- Comparison target: `99b2dd619625be9ac84f52e2fc976e83ea6dc6d8`.
- Device: API 35 x86_64 Android ATD emulator `emulator-5554`. The isolated `com.chimali.shrunk` test app was installed from the exact APK and its data cleared before capture.
- Toolchain: JDK 21.0.10, Gradle 9.6.0, AGP 9.5.1, Kotlin 2.3.21, JaCoCo 0.8.15.

## Procedure and result

The capture used the harness's pinned `tools/coverage/capture.ps1`, which invokes the policy-derived required Android device tasks, applicable host-test tasks, `hdkHostCoverage`, and `hdkCoverageAnalyze`:

```powershell
$env:GRADLE_USER_HOME='C:\cov\gradle-home-sec065-r2'
$env:JAVA_HOME='D:\packages\gradle\jdks\jetbrains_s_r_o_-21-amd64-windows.2'
$env:PATH="$env:JAVA_HOME\bin;$env:PATH"
$env:TEMP='C:\cov\temp-sec065'
$env:TMP='C:\cov\temp-sec065'
pwsh -NoProfile -File 'D:\octav\source\repos\.worktrees\chimali\sec065-t123-harness-df6b\tools\coverage\capture.ps1' `
  -RepositoryRoot 'C:\w\sec065-t123' `
  -SourceRevision '35ce3b6b156bb33be842a360be3e918d6972eda3' `
  -Purpose Candidate `
  -TargetRevision '99b2dd619625be9ac84f52e2fc976e83ea6dc6d8' `
  -HarnessRoot 'D:\octav\source\repos\.worktrees\chimali\sec065-t123-harness-df6b' `
  -DeviceSerial 'emulator-5554' `
  -OutputRoot 'C:\cov\sec065-t123-policy-d3945ef'
```

Capture completed successfully in 6m48s: collection `Complete`, tests `Passed`, and comparison compatibility `Compatible`. The manifest records all three required device tasks, the optional app device task, and all applicable host-test tasks as executed without failure; the two policy-listed app test classes and eight FIDO research/stress classes were excluded. Across 266 retained JUnit XML files, 1,894 tests passed with zero failures, errors, or skips. The repository aggregate records 106,442 covered / 50,466 missed instructions and 6,245 covered / 3,777 missed branches. `hdkCoverageAnalyze` emitted canonical counters and a production inventory.

The corrected wrapper branches have a focused JUnit report: `BluetoothHidDeviceWrapperPermissionFailureTest` passed both tests (false proxy retry and stale-unregister permission denial); its report SHA-256 is `7572f9e66f394ba4b217d4d4462db9208776dff8f4efad368446e8a1409eb24b`. The source/test mapping and retained report are also recorded in `evidence/t121-bluetooth-wrapper-permission-tests-candidate-35ce3b-20261126.md`.

The capture manifest leaves floors/regression `Unverified` until the separate pinned verifier runs. That verifier confirmed **policy floors Passed** for every applicable module, including the Tier 2 onboarding module at 20.6% instructions. The overall decision is still `FAIL`: comparison compatibility is `Missing` and regression is `Failed` because the Candidate purpose requires an accepted comparison bundle and none is available. The accepted-target capture failed 32 of 87 FIDO device tests and produced no valid comparison counters. Publication is `Pending`, hosted integration is `Unverified`, and the authorized hosted-runner waiver remains in force; no hosted job was started. This capture demonstrates no live HID interaction, production signing, or runtime diagnostic destination.

The separate pinned verifier command was:

```powershell
pwsh -NoProfile -File tools/coverage/verify.ps1 `
  -RunBundle 'C:\cov\sec065-t123-policy-d3945ef\954edfc6-e7a8-428c-8445-b7bc54f3deed' `
  -PolicyPath 'D:\octav\source\repos\.worktrees\chimali\sec065-t123-harness-df6b\tools\coverage\policy.json' `
  -ChangedPathsFile 'C:\cov\sec065-t123-policy-d3945ef\954edfc6-e7a8-428c-8445-b7bc54f3deed\changed-paths.txt' `
  -OutputDirectory 'C:\cov\sec065-t123-policy-d3945ef\assessments-35ce-candidate'
```

It exited 1 for the missing baseline comparison after writing the decision. Retained decision artifacts: `evidence/candidate-35ce3b-coverage-assessment-954edfc6-20261126/decision.json` (SHA-256 `ff357bf7a8a36bda78079a4044bab38ae21a9acadf7d3fdeade6da0d016d243e`) and `decision.md` (SHA-256 `c0f0a602e0c6826108db275a4350af50a493826ca15a7b47205ab4fe72cf1486`).

The complete 3,713-entry run bundle is retained outside the repository at `C:\cov\sec065-t123-policy-d3945ef\954edfc6-e7a8-428c-8445-b7bc54f3deed`. Core artifact SHA-256 values:

| Artifact | SHA-256 |
|---|---|
| `manifest.json` | `6ce89a5f43350de3e61b867c278e456bfb104ae9329ad425c805cb18a66d636e` |
| `counters.json` | `94023abd1f6f54e840da3eedd2b24ccb76d6cfd78f3d857fb53177f5f623abf6` |
| `inventory.json` | `a2bef6ad249b7a5a8732106afa85b7fc4b0dd31af115889c39e4cc463b542afa` |
| `summary.md` | `1c366f96d43c15602db30f96804a4822b71a488af342289e25e3fc4a2ff3b98a` |
| `reports/repository.xml` | `00af63cbc85f5b77e1313d8cc4d8e3ac2d8e938eaecc404797170428c73c15dc` |

This record is supplemental candidate verification for the refreshed review handoff. It does not transfer prior review dispositions to the new candidate or claim T122/T123 completion.
