# T188 startup-warning R8 retention follow-up — candidate 8c8dddd

## Scope

This packet requests a T188 disposition for `USAGE-U-APP-PROGUARD-STARTUP-LOG-047-001`, the `app/proguard-rules.pro` retention rule for `MainActivityKt.logDeniedStartupPermissions`.

Candidate: `8c8dddd564f032ef61031989234a6e0c58d6c09c`  
Tree: `391f12006850df34403c5d6e980af4f2251a96dc`  
Parent: `099d315f36e85ce55b224a3b1ffa3fe527c065b9`

The exact-candidate `diagnosticRelease` run rebuilt with R8 and passed `MainActivityPermissionDiagnosticInstrumentedTest` 1/1 on physical ASUS AI2302 / Android API 35. The JUnit XML records device serial `[device serial redacted]`. The captured Logcat segment contains begin/end markers and the fixed warning; the test asserts the synthetic permission key is absent. R8 mapping retains the warning method under its original name. The diagnostic target and instrumentation APK hashes are in `apk-provenance.txt`; the instrumentation packages were absent after the Gradle run completed.

## Build and source provenance

The build used the tracked sources at candidate `8c8dddd`. The five source/configuration files in `source-bindings.csv` match their Git blobs and have snapshots in `candidate-source/`. The checkout was not clean: `Fido2DatabaseCleanup.kt` had a documentation-only worktree edit, and two untracked FIDO device-test files existed. The Gradle transcript shows the app diagnostic target and its instrumentation sources compiled; it did not compile the unrelated FIDO device-test source set. The packet does not claim a clean-checkout build.

The R8 mapping and usage outputs are large and remain in the local build outputs. Their SHA-256 digests and byte sizes are recorded; only the exact relevant mapping/usage excerpt is included. The generated APKs are also not copied into this packet; their digests and sizes are recorded.

## Limits

- `diagnosticRelease` is non-debuggable and R8-enabled but uses `devRelease` signing and a diagnostic-only R8 seam. This is not production signing or production R8 acceptance.
- The instrumentation test invokes the warning helper directly. It does not launch `MainActivity`, trigger Android’s permission callback, or verify startup ordering.
- One physical ASUS/API 35 run only. No API 29, OEM-wide, hosted integration, release, or production claim.
- This supports review of the bounded keep-rule and direct Logcat regression only. It does not establish cleanup of Android system Logcat history or eliminate copies held outside this method.

The prior d16 T168 supplement remains unchanged. Its older reports are historical and are not used as this packet’s test result.

The packet includes `r8-build.txt`, a captured successful `assembleDiagnosticRelease --rerun-tasks` build in which `:app:minifyDiagnosticReleaseWithR8` executed. After that rebuild, the focused connected test was rerun and passed; `gradle-run.txt` records the final test run against the same target APK fingerprint listed in `apk-provenance.txt`.