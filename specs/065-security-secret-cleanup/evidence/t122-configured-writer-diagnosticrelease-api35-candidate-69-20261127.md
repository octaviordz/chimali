# T122 configured-writer diagnosticRelease probe — candidate 69f73b2

Date: 2026-11-27  
Candidate commit/tree: 69f73b2e4f4b65f6f53f61f948cc3585588fa85e / 6a28c41d99581b7d54fb8af2eae30d193f449793. The isolated candidate checkout was clean when the APKs were captured and when this probe was run.

## Run identity

- Device: API 35 x86_64 AOSP emulator, serial mulator-5554.
- Variant: diagnosticRelease, with test-specific application ID com.chimali.diagnosticrelease.t122probe and instrumentation package com.chimali.diagnosticrelease.t122probe.test.
- Target APK SHA-256: 874e9a8e8645e2503a6d54f13c2d80e0676f746d45e139452bce8e8c8cd9cd22.
- Instrumentation APK SHA-256: 1f05f2282ef906e7dbff6d21a4617202afe705cd668b775ac31474e26b21672a.
- R8 configuration SHA-256: 7f3c881709f04e0fabdd54da43ab8f63b74d6d3d58737875a42595f85598d814.
- R8 mapping SHA-256: 50b5077cf23a7cbd19ac2bd99325436fa7acfecedb20a69f5035fc4459cde536.
- Test source SHA-256: 81f4aa4bcdb0545f26087bff89e3f92c1d6b45f91048736ab5a2d54bb2dd1d44 (ConfiguredFidoDiagnosticPrivacyTest.kt).
- Exact test invocation passed xpectedDebug=false, plus synthetic marker SEC065_T122_DIAG_C69_20261127B and run ID SEC065_RUN_T122_C69_20261127B. The test's build-flag assertion therefore ran and confirmed the installed target was non-debuggable.
- Result: OK (2 tests), process exit code 0.
- Raw instrumentation output: vidence/candidate-69f73b2-t122-diagnosticrelease-api35-20261127/configured-fido-diagnostic-privacy-run-b.txt, SHA-256 $logHash; checked by the adjacent SHA256SUMS.txt.

## T122 matrix linkage

This probe contributes candidate-69 evidence for matrix row 10 (`U-FIDO-LOG-WRITER-001`, `LocalCrashReportingLogWriter`) through active/rotated file and fallback assertions, and row 12 (`U-FIDO-INITIALIZER-WRITER-CONFIG-001`) through logging from the initialized application target process. The corresponding direct permission warning sink is separately documented for matrix row 1 (`U-APP-STARTUP-PERMISSION-LOG-001`). These are supplemental run observations, not new independent reviewer dispositions.
## Assertions exercised

configuredWritersRedactSyntheticValuesAndOmitThrowableDetails verified the release-derived configured writer app-private output contains redacted INFO/WARN records and fixed throwable wording, and omits the synthetic marker. It also verified the run-ID-filtered default Logcat capture contains neither the synthetic run ID nor marker.

configuredFileWriterRotationAndFallbackOmitSyntheticValuesAndFailures verified active and rotated files contain redacted records and fixed throwable wording, with no synthetic marker. Its forced file-system fallback emitted only fixed wording and omitted the marker, private path and exception detail.

The instrumentation is candidate-bound and minified through the recorded R8 configuration/mapping. The APK is a test-specific diagnostic target, uses development/test signing and the .t122probe application-ID seam. This is not the production-signed product. Logcat inspection is limited to the test's logcat -d -t 500 -v brief read and run-ID filter; it is not a full-buffer/system-wide capture. The run is API 35 emulator evidence, not API 29 physical-device evidence. It does not exercise live HID, production signing, all direct emitters, or all runtime destinations/branches.

After the run, both test-specific packages were uninstalled from the emulator. The test creates and deletes its synthetic writer directory. No production user data or secret value was used.

