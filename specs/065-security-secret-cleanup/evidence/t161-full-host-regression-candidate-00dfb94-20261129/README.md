# T161 Candidate 00dfb94 Host and Device Verification

- Candidate commit: `00dfb94b8cbf41214b93302b99f5924e2cc34a38`
- Candidate tree: `1ff8840a2709104eae2eb42a68e91d25304881c3`
- Tests ran from a clean detached Git worktree at that exact commit and tree.
- Gradle: 9.6.0; Gradle daemon JDK: JetBrains 21; Kotlin: 2.3.21; AGP: 9.5.1.
- Host tasks, executed with `--no-daemon --no-configuration-cache --rerun-tasks --console=plain`:
  - `:core:security:testAndroidHostTest` — 75 tests / 13 reports
  - `:core:data:testDebugUnitTest` — 56 tests / 9 reports
  - `:feature:fido2:testAndroidHostTest` — 1,373 tests / 176 reports
  - Total: 1,504 tests / 198 XML reports; zero failures, errors, or skips.
- Physical device test: `:app:connectedDiagnosticReleaseAndroidTest` with `-PchimaliTestBuildType=diagnosticRelease` and class `com.chimali.security.DirectFidoPerformanceLogcatPrivacyTest` — 1/1 passed on Xiaomi Mi A2, Android 10/API 29 (serial `2ac6876`). It verified that the non-debuggable, R8-minified diagnosticRelease target suppresses direct performance Logcat output for synthetic passkey and disconnect cases.
- APK SHA-256: target `a90b0c44a7f7fc113f6ece546dec158553da42b3fb4abf805f327e39c989a64c`; instrumentation `67dd45dabd0e2d3ef5aa749a3c6b4a222a82e2e5aa29f37d4206c6c497358841`.
- Device XML SHA-256: `75d451ccd5758245b8dcbbfecf51fa57da941ff72fa4c314ada15f94b77bb73a`.
- Limits: development signing, a single API 29 device and one diagnostic-release test class. This does not establish production signing, complete T122 coverage, live HID, other OEM/runtime destinations, T121/T123 source review/publication, or release readiness. Prior T121–T123 evidence remains bound to its stated candidates until separately reconciled.