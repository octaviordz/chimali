# T122 BaselineMeasurements diagnosticRelease test mismatch — candidate 69f73b2

Date: 2026-11-27  
Candidate commit/tree: `69f73b2e4f4b65f6f53f61f948cc3585588fa85e` / `6a28c41d99581b7d54fb8af2eae30d193f449793`.

## Observation

The candidate's `diagnosticRelease` instrumentation source set contains `DirectFidoPerformanceLogcatPrivacyTest`, whose test requires `operation=MakeCredential` to appear in Logcat. I installed the candidate-69 `diagnosticRelease` target/instrumentation pair and ran that exact test on API 35 emulator `emulator-5554`. The test failed at that assertion: **1 test, 1 failure**. The runner's shell exit code was 0 despite the JUnit `FAILURES!!!` result, so the failure is determined from the reported test output.

The target's `BaselineMeasurements.reportAccepted` and `disconnect` use `if (isDebug)` guards. `diagnosticRelease` is non-debuggable; the missing direct Logcat message is consistent with the intended release suppression. The defect exposed here is the release test's expectation: it reuses the debug-branch assertion instead of asserting that the direct sink remains silent in the non-debuggable build. This is a test-coverage defect, not evidence that sensitive content leaked.

- Target APK SHA-256: `874e9a8e8645e2503a6d54f13c2d80e0676f746d45e139452bce8e8c8cd9cd22`.
- Instrumentation APK SHA-256: `1f05f2282ef906e7dbff6d21a4617202afe705cd668b775ac31474e26b21672a`.
- Debug source set test source SHA-256: `908ed1cf86fef7bc1d25be268d7d55c124626cf60ef0f49112dfb030aa17b31f`; release source set contains identical bytes.
- Raw JUnit transcript: `evidence/candidate-69f73b2-t122-direct-performance-api35-20261127/direct-fido-performance-release-mismatch.txt`, SHA-256 `06f74bcd318b0e1c336206025abd58a8d6cdc0d3730855f59e97e2b5e340965a`.
- The passing candidate-69 `diagnosticDebug` counterpart is recorded in `t122-baseline-measurements-debug-logcat-api35-candidate-69-20261127.md`; it verifies the true/debug branch and synthetic marker suppression.

A candidate refresh is needed to correct the `diagnosticRelease` test to verify silence and assert the non-debuggable `isDebug` branch. Until that refresh and its exact candidate review, T122 release-branch coverage remains incomplete. Both test-specific packages were uninstalled after this run.
