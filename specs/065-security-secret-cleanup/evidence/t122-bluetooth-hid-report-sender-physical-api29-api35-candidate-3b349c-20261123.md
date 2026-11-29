# Bluetooth HID report sender failure diagnostic on physical devices — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidReportSender.kt`, candidate SHA-256 `c649136713b365ca23a536f1e365143edf662b9cf691548551e01d98c680bfae`.
- Exact temporary probe source: `candidate-3b-t122-bluetooth-hid-report-sender-physical-api29-api35-20261123/BluetoothHidReportSenderConfiguredT122ProbeTest.kt`, SHA-256 `e4d97830b1b2d9bca24877db0a99a08f8fa6e3e568ba274b56dc28c35670d318`. A mocked HID profile threw a synthetic `IllegalStateException` while receiving a synthetic report. The probe asserted the fixed failure diagnostic reached test-process Logcat, the exception marker was absent, caller input remained unchanged and the staged report copy was zeroed.
- Mi A2, Android 10/API 29: 1/1 passed; XML SHA-256 `5208424270a06e5e2eea69c51e7abc2e0079edd285d618c68380e253f83076c5`.
- ASUS AI2302, Android 15/API 35: 1/1 passed; XML SHA-256 `ba1fdbf02a6a030899f0382a0ee4a96f033a2c850cac850527a0af327a24db6c`.
- This is a synthetic provider-failure branch through debug/test Kermit Logcat, not a Bluetooth profile/device integration test. Other sender outcomes, release routing and the remaining T122 source/destination matrix remain UnVerified. T122 remains open.
