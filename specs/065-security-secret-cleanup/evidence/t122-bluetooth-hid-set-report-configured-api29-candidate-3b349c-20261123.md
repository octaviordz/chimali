# Bluetooth HID SET_REPORT callback diagnostic on physical API 29 — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidCallbackCoordinator.kt`, candidate SHA-256 `0c72c0e9e6c8648daf5fece98d85208435c83664cce6e6e9544945a70bda91fc`.
- Exact-candidate instrumentation source: `evidence/candidate-3b-t122-hid-set-report-configured-api29-20261123/BluetoothHidSetReportConfiguredT122DeviceTest.kt`, SHA-256 `412B83191EC42BB8EEB9EF62B04F2CD3487D22A514B8E8E194944A7A61819565`. It invokes `onSetReport` with synthetic address, report identifiers and payload; payload bytes are zeroed in `finally`.
- Procedure: `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidSetReportConfiguredT122DeviceTest`, test application ID `com.chimali.fido2.t122setreport29`; physical Xiaomi Mi A2, Android 10/API 29.
- Result: 1/1 passed. Process Logcat emitted only `onSetReport received payloadLen=44`; the synthetic host address and payload marker were absent. The exact filtered observation is retained at `evidence/candidate-3b-t122-hid-set-report-configured-api29-20261123/logcat-observation.txt`.
- XML: `evidence/candidate-3b-t122-hid-set-report-configured-api29-20261123/TEST-Mi-A2-API29.xml`, SHA-256 `C1287FC058EB897100A0961B4DA9FDAB73A67DD86656A7AF774B2AF1FA6D6FDC`.
- Scope: SET_REPORT logging path only; a mocked owner receives the callback, so this does not establish real HID delivery, owner queue behavior, other callbacks, release routing, API 35 physical/OEM behavior or rotated/fallback destinations. T122 remains open. Temporary source was removed from the frozen candidate worktree after archiving.
