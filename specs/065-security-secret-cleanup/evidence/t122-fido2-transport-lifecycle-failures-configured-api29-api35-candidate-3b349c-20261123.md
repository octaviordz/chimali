# FIDO2 transport lifecycle failure diagnostics on API 29 and API 35 — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/service/Fido2TransportService.kt`, candidate SHA-256 `49b53662bd1eb2af38236e1c6ce3ea68970e93172819bf4ebe4c6009a4481006`.
- Exact-candidate instrumentation source: `evidence/candidate-3b-t122-transport-lifecycle-api29-api35-20261123/Fido2TransportLifecycleDiagnosticsConfiguredT122DeviceTest.kt`, SHA-256 `3B2E7016300724095F5B7CD3F5141F2A080B7131C2C9AA57BB229E36F5FA2AFE`. It sends one synthetic `IllegalStateException` through each lifecycle enum: CONNECT, DISCONNECT, RETRY_CLEANUP and RETRY_CONNECT.
- Procedure: `:feature:fido2:connectedAndroidTest` filtered to `Fido2TransportLifecycleDiagnosticsConfiguredT122DeviceTest`, using `Fido2Initializer` configured writers.
- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 passed. All four fixed messages reached process Logcat and the private crash log; the exception marker was absent. XML SHA-256 `D4E69D4FFF42193B499A25663B5BEB4005D07E3A43D5DC55453699F7D6994028`.
- Android 15/API 35 AOSP emulator `dev35_aosp_atd_x86_64_Pixel_2 (AVD)`: 1/1 passed with the same four fixed labels in both destinations and no exception marker. XML SHA-256 `734815623A589B05FBABCE451D951180863D00B623C60244DAF109BF39274A60`.
- Scope: Four lifecycle failure-label branches through configured debug/test Logcat and private-file writers. Service start/stop/retry scheduling, permission handling, release routing, rotation/fallback and physical API 35/OEM behavior remain UnVerified; T122 remains open. Temporary source was removed from the frozen candidate worktree after archiving.
