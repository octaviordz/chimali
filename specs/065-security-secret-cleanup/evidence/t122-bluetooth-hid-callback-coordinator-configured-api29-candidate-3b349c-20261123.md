# Bluetooth HID callback snapshot diagnostic on physical API 29 — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidCallbackCoordinator.kt`, candidate SHA-256 `0c72c0e9e6c8648daf5fece98d85208435c83664cce6e6e9544945a70bda91fc`.
- Exact-candidate instrumentation source: `evidence/candidate-3b-t122-hid-callback-configured-api29-20261123/BluetoothHidCallbackCoordinatorConfiguredT122DeviceTest.kt`, SHA-256 `F3F6C20E6A9E7629EF7C1940EAD46E343943F5E7492FBF0D82F8342E7C547790`. A synthetic host address is installed in owner state before invoking the diagnostic snapshot.
- Procedure: `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidCallbackCoordinatorConfiguredT122DeviceTest`, test application ID `com.chimali.fido2.t122hidcallback29`; physical Xiaomi Mi A2, Android 10/API 29.
- Result: 1/1 passed. Fido2Initializer-configured process Logcat emitted `[DIAG] HID diagnostic snapshot captured`, with the host address absent. Instrumentation assertions confirmed the same fixed output and marker omission in the app-private crash log.
- XML: `evidence/candidate-3b-t122-hid-callback-configured-api29-20261123/TEST-Mi-A2-API29.xml`, SHA-256 `DEF8C51CB31144700289BDE2B6C579E2ED727C95889D2C122D79D526865A39FE`.
- Scope: Diagnostic snapshot path only. Callback connection/bond/error branches, real Bluetooth profile behavior, release routing, rotation/fallback and API 35 physical/OEM behavior remain UnVerified; T122 remains open. Temporary source was removed from the frozen candidate worktree after archiving.
