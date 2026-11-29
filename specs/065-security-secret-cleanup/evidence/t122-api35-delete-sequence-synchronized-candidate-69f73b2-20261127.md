# T122 synchronized delete-sequence repeat — candidate `69f73b2`, API 35

This is a follow-up to [the unsynchronized API 35 run](t122-api35-delete-sequence-repeat-candidate-69f73b2-20261127.md), which passed eight invocations and then failed at delete-all with `error=null`.

## Candidate and test identity

- Candidate revision/tree: `69f73b2e4f4b65f6f53f61f948cc3585588fa85e` / `6a28c41d99581b7d54fb8af2eae30d193f449793`.
- Candidate checkout: `D:\temp\chimali-t123-candidate-5148`.
- Production ViewModel source SHA-256: `819a8b68650ba10773ddc452fc654b9f693b7208091dd013f36561105a61aa4d`.
- Device: API 35 Android ATD x86_64 emulator `emulator-5554`.
- Probe test remains based on `candidate-6ca-t122-api29-followup-20261126/probe-source.kt` and uses only synthetic repository failures and synthetic markers.
- The temporary diagnostic source waits 1,000 ms after constructing the ViewModel, asserts `isLoading` is false, then applies single-delete, delete-all, and pending-removal commit failures. The delete-all timeout message also includes the fixed private-log excerpt for diagnosis.

## Build and package identity

The app and instrumentation APKs were built from the candidate checkout with matching `.diagnosticrelease.t122probe` target/test identities. The non-debuggable release-derived app was R8-minified and development-signed. Temporary keep rules retained the `CredentialManagement*`, `CredentialId*`, `Outcome*`, `DomainError*`, deletion use case, and repository APIs for the probe. These keep rules alter optimization and do not establish production R8 or signing behavior.

Gradle invocation:

```powershell
.\gradlew.bat :app:assembleDiagnosticRelease :app:assembleDiagnosticReleaseAndroidTest `
  -PchimaliTestBuildType=diagnosticRelease --no-configuration-cache --max-workers=1
```

Android package manager registered `com.chimali.diagnosticrelease.t122probe.test/androidx.test.runner.AndroidJUnitRunner` against target `com.chimali.diagnosticrelease.t122probe` before the run. Both APK installs succeeded.

- Target APK SHA-256: `874e9a8e8645e2503a6d54f13c2d80e0676f746d45e139452bce8e8c8cd9cd22`.
- Instrumentation APK SHA-256: `1f05f2282ef906e7dbff6d21a4617202afe705cd668b775ac31474e26b21672a`.

Each of 11 invocations used the same class and a fresh marker:

```powershell
adb -s emulator-5554 shell am instrument -w `
  -e class com.chimali.security.CredentialManagementViewModelDeleteFailureReleaseT122ProbeTest `
  -e syntheticMarker SEC065_T122_FINAL_API35_SYNC_C69_NN_20261127 `
  com.chimali.diagnosticrelease.t122probe.test/androidx.test.runner.AndroidJUnitRunner
```

## Results and limits

All 11 invocations passed 1/1. Each asserted the fixed diagnostics and absence of its synthetic marker from the private writer and app-process Logcat. Both isolated packages were uninstalled successfully, and package-manager inspection confirmed neither remained.

This follow-up is consistent with the initial-load timing affecting the intermittent observation, but it does **not** prove that diagnosis or erase the prior unsynchronized failure. It is API 35 emulator evidence only; the physical API 29 repeat, live HID behavior, production signing/destinations, and remaining emitter/branch/destination coverage are still open. T122 remains unchecked.

Raw outputs and hashes are in `evidence/candidate-69f73b2-t122-api35-sync-20261127/`; `SHA256SUMS.txt` pins `results.json` and all 11 JUnit outputs. The `results.json` SHA-256 is `fd70ff9256c58656d80f829c93f72af4e5b243dd56a11b9fd60a7d0b746341b6`.
