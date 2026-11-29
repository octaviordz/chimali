# T122 direct Logcat warning probe — candidate 69f73b2

Date: 2026-11-27  
Candidate commit/tree: `69f73b2e4f4b65f6f53f61f948cc3585588fa85e` / `6a28c41d99581b7d54fb8af2eae30d193f449793`.

## Run identity and result

- Device: API 35 x86_64 AOSP emulator `emulator-5554`.
- Target: minified `diagnosticRelease` with test-only application ID `com.chimali.diagnosticrelease.t122probe`; not the production application package or production signing.
- Target APK SHA-256: `874e9a8e8645e2503a6d54f13c2d80e0676f746d45e139452bce8e8c8cd9cd22`; instrumentation APK SHA-256: `1f05f2282ef906e7dbff6d21a4617202afe705cd668b775ac31474e26b21672a`.
- Target R8 configuration/mapping SHA-256: `7f3c881709f04e0fabdd54da43ab8f63b74d6d3d58737875a42595f85598d814` / `50b5077cf23a7cbd19ac2bd99325436fa7acfecedb20a69f5035fc4459cde536`.
- Candidate `MainActivity.kt` SHA-256: `62059b98d1b86964d582004252c348fae220f7e60dca742e5296e8241a05ac9e`; test source `MainActivityPermissionDiagnosticInstrumentedTest.kt` SHA-256: `624845a7c5933183aeb142d14662864a4928e63792f520f479463b584a3f95f9`.
- Test `deniedPermissionWarningOmitsSyntheticKeyFromLogcat`: **1/1 passed**, process exit code 0.
- Raw instrumentation output: `evidence/candidate-69f73b2-t122-diagnosticrelease-api35-20261127/mainactivity-permission-direct-logcat-run-a.txt`, SHA-256 `8aeef8f0f8edcff99872e54583c83f9de1172d9fafe2717587a805c65253331b`; the directory manifest covers both run outputs.

This test maps to candidate-e4 review matrix row 1, `U-APP-STARTUP-PERMISSION-LOG-001` (`SEC065-LOG-047`). It supplements the earlier helper probes with a candidate-69 test execution; it does not change the earlier limitation concerning the production permission callback.
## Scope of the assertion

The test calls candidate `logDeniedStartupPermissions` with a synthetic permission-name key and a logger lambda that invokes Android `Log.w`. It captures Logcat for the current process, bounds the capture between test markers, asserts the fixed denial warning appears, and asserts the synthetic permission name does not appear in that segment. Thus this provides candidate-69 minified diagnosticRelease evidence for the helper's direct Logcat sink.

It calls the helper directly; it does not launch `MainActivity`, trigger Android's permission result callback, or verify OS permission-prompt behavior. The Logcat capture is PID-scoped and limited to 100 entries. The test target uses development/test signing and the `.t122probe` package seam. API 35 emulator evidence does not establish physical API 29, production signing/runtime destinations, other direct emitters, or all failure branches.

Both test-specific packages were uninstalled after the run. No real permission names or secret values were used.

