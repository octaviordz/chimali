# T122 delete-sequence repeat — candidate `69f73b2`, API 35

## Scope and candidate binding

- Candidate revision/tree: `69f73b2e4f4b65f6f53f61f948cc3585588fa85e` / `6a28c41d99581b7d54fb8af2eae30d193f449793`.
- Candidate source checkout: `D:\temp\chimali-t123-candidate-5148` (verified clean at the candidate commit before and after the temporary probe build).
- `CredentialManagementViewModel.kt` SHA-256: `819a8b68650ba10773ddc452fc654b9f693b7208091dd013f36561105a61aa4d`.
- Probe source: copied from `candidate-6ca-t122-api29-followup-20261126/probe-source.kt`; SHA-256 `1adb7485442253116d82205f078d6799d4bc00808cee0d694d6cbb98813b48b1`.
- Device: Android ATD x86_64 emulator `emulator-5554`, API 35. This is supplemental and does not replace the missing physical API 29 repeat.

The test used a synthetic `CredentialRepository` that returned only fixed fake delete failures and a per-run synthetic marker. It drove single-delete, delete-all, and pending-removal commit through the real `CredentialManagementViewModel`; passing invocations asserted fixed private-writer messages and absence of the synthetic marker from private output and app-process Logcat. No real account or credential data was used.

## Build and release-derived probe setup

Command run from the isolated candidate checkout with the temporary test source and diagnostic keep seam:

```powershell
.\gradlew.bat :app:assembleDiagnosticRelease :app:assembleDiagnosticReleaseAndroidTest `
  -PchimaliTestBuildType=diagnosticRelease --no-configuration-cache --max-workers=1
```

The target was non-debuggable and release-derived, minified/shrunk by R8, and development-signed. Temporary keep rules preserved the management ViewModel/state/intent types, deletion use cases, repository interface, credential ID, and result types so instrumentation could invoke the real branch across separate target/test APKs. These rules change optimization for the exercised API and do not establish production R8 or production-signing behavior. The package suffix was `.diagnosticrelease.t122probe`; only the isolated target/test packages were installed and later removed.

- Target APK SHA-256: `874e9a8e8645e2503a6d54f13c2d80e0676f746d45e139452bce8e8c8cd9cd22`.
- Instrumentation APK SHA-256: `ff35e874850e0bec916e9a982becc196cf2fc529fafbc7df3ec6d2ad2d7293da`.
- Effective R8 configuration SHA-256: `7f3c881709f04e0fabdd54da43ab8f63b74d6d3d58737875a42595f85598d814`.
- R8 mapping SHA-256: `50b5077cf23a7cbd19ac2bd99325436fa7acfecedb20a69f5035fc4459cde536`.

Each iteration used this instrumentation command with a fresh synthetic marker:

```powershell
adb -s emulator-5554 shell am instrument -w `
  -e class com.chimali.security.CredentialManagementViewModelDeleteFailureReleaseT122ProbeTest `
  -e syntheticMarker SEC065_T122_FINAL_API35_C69C_NN_20261127 `
  com.chimali.diagnosticrelease.t122probe.test/androidx.test.runner.AndroidJUnitRunner
```

## Result

The first eight invocations passed (1/1 each). Invocation 9 failed at the delete-all state assertion after the synthetic repository recorded both the single-delete and delete-all calls. The final `CredentialManagementState` had `error=null` rather than `Failed to delete all credentials`; the test timed out after 10 seconds. It stopped before pending-removal commit. The test process returned a JUnit failure even though the shell instrumentation exit code was zero.

The first eight passes establish only that their scoped synthetic assertions passed. The ninth failure is retained; it is not averaged away or classified as an instrumentation failure. A delayed initial credential-load state update is one possible explanation, but this run did not isolate the cause. A later package-mismatched attempt did not reach JUnit and is not counted as a test result. A correctly package-bound follow-up with a one-second initial-load wait passed 11/11; see `t122-api35-delete-sequence-synchronized-candidate-69f73b2-20261127.md`. That supports, but does not prove, the timing hypothesis and does not erase the earlier failure.

The two isolated packages were uninstalled successfully after the eight-pass/one-failure run, and `pm list packages` confirmed neither remained.

## Retained outputs

Raw outputs and hashes are in `evidence/candidate-69f73b2-t122-api35-repeat-20261127/`:

- `results.json`: 8 passes, 1 failure, exact candidate/device/APK/R8 identities, and successful package cleanup; SHA-256 `fcf49c828a5ec8f161cc67551de226b0857afaac6e2f886d9cf7d14d4d941eaf`.
- `run-01.txt` through `run-08.txt`: passing JUnit invocation outputs.
- `run-09.txt`: failing delete-all output; SHA-256 `fd0ff26a33105ca4bebdccddf4c2d28713cef3063c08df2067d413c2b2bc9d89`.
- `SHA256SUMS.txt`: per-file SHA-256 manifest.

## T122 disposition

This adds candidate-69 API 35 evidence and reproduces an intermittent deletion-sequence failure on a second platform level. It does not close the unexplained API 29 stall. Live HID behavior, production signing/destination behavior, and remaining emitter/branch/destination coverage also remain open. T122 stays unchecked pending root-cause disposition, reviewer reassessment, and the remaining task evidence.
