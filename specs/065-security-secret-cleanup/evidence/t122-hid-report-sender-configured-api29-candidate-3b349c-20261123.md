# HID report sender diagnostic on physical API 29 — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/HidReportSender.kt`, candidate SHA-256 `5cd0b00d1562499476aea397dc440d3e97d64b424dc82f53b24c03c43acc639b`.
- Exact-candidate probe source: `evidence/candidate-3b-t122-hid-report-sender-configured-api29-20261123/HidReportSenderConfiguredT122DeviceTest.kt`, SHA-256 `A90A1B6BBE49522F92B0F8AA1D87247EE9852A6E1A1030BD73D52A74EE3F9347`. It injects an `IOException` containing a synthetic marker, verifies delivery rejection, checks that the configured private crash log contains the fixed error label without exception detail, then stops the sender and coroutine scope.
- Procedure: `:feature:fido2:connectedAndroidTest` filtered to `HidReportSenderConfiguredT122DeviceTest`, test application ID `com.chimali.fido2.t122hid29`; physical Xiaomi Mi A2, Android 10/API 29.
- Result: 1/1 passed. Initializer-configured process Logcat emitted only `Failed to send HID report`; the synthetic marker was absent. The private-file assertions passed as described above.
- XML: `evidence/candidate-3b-t122-hid-report-sender-configured-api29-20261123/TEST-Mi-A2-API29.xml`, SHA-256 `EDEBE22E24635335E2884478A8BEFBF5C75BCBBA485B7A1352C43FCCEC245DE8`.
- Scope: One synthetic driver exception path on API 29. Together with the separate API 35 emulator probe, this does not establish real Bluetooth HID interaction, release routing, rotation/fallback or other OEM behavior; T122 remains open. Temporary source was removed from the frozen candidate worktree after archiving.
