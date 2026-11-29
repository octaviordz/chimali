# U2F APDU diagnostic on physical API 29 — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/U2fApduCommandHandler.kt`, candidate SHA-256 `b1398deb49827e5a57f6cce1f66d77b7cd0d3a552ce8d41725a0e22f24f95df7`.
- Exact-candidate probe source: `evidence/candidate-3b-t122-u2f-configured-api29-20261123/U2fApduConfiguredT122DeviceTest.kt`, SHA-256 `1C25D95B08B58D0468E2E4C3B3516F48356D4B438B8548D4500CAF41C1F932BB`. It initializes `Fido2Initializer`, dispatches an unknown U2F INS with a synthetic payload marker, and zeros the payload in `finally`.
- Procedure: `:feature:fido2:connectedAndroidTest` filtered to `U2fApduConfiguredT122DeviceTest`, test application ID `com.chimali.fido2.t122u2f29`; physical Xiaomi Mi A2, Android 10/API 29.
- Result: 1/1 passed. Process Logcat captured the configured fixed payload-length and unknown-INS labels; the synthetic marker was absent. The retained filtered observation is `evidence/candidate-3b-t122-u2f-configured-api29-20261123/logcat-observation.txt`.
- XML: `evidence/candidate-3b-t122-u2f-configured-api29-20261123/TEST-Mi-A2-API29.xml`, SHA-256 `8F4F58498B77E942A2860842D006FB2546EDD11AE9D729CAE4A098CDE72C6CA5`.
- Scope: Unknown-INS branch now has configured debug/test Logcat evidence on physical API 29 and an API 35 emulator. Other U2F branches, release/private-file routing and physical transport remain UnVerified; T122 remains open. Temporary source was removed from the frozen candidate worktree after archiving.
