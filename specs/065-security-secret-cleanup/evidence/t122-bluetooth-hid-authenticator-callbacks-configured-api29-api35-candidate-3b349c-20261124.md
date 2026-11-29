# Bluetooth HID callback diagnostics — configured output on API 29 and API 35 — 2026-11-24

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate production emitter: `core/bluetooth/src/main/kotlin/com/chimali/core/bluetooth/impl/BluetoothHidAuthenticatorImpl.kt`, SHA-256 `2d9724bd70da9c924177edbb46cf1cc9eb771ebb0f791af78b0bff85a220add9`.
- Temporary probe: `evidence/candidate-3b-t122-bluetooth-hid-callbacks-api29-api35-20261124/probe-source.kt`, SHA-256 `284389e8d7f94dc43f2ed73fb8eabefb3f08f50ac4ec32c667c476278131cf37`.
- A temporary test-only dependency on `:core:bluetooth` was required by the FIDO2 device-test source set. The exact dependency patch is retained with the probe; neither artifact changes frozen production source.
- Device-test APK SHA-256: `3d48910d7a3e40bdc0a98ea9c471954720b3a8936f10129460a2960fbedd4f62` (163,221,704 bytes), built from the frozen candidate plus this test harness.
- Command: `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidAuthenticatorCallbackDiagnosticsT122DeviceTest`, serial-scoped once per device.

## Probe and observations

The test initialized `Fido2Initializer`, supplied a mocked adapter/HID profile, and captured the `BluetoothHidDevice.Callback` passed to `registerApp()`. It invoked the successful registration callback with a synthetic host whose name was `SEC065_T122_HID_SYNTHETIC_HOST_DETAIL_20261124`, then invoked the connected callback and `sendConfirmation()`. It verified that registration moved the authenticator to `ADVERTISING`, connection moved it to `CONNECTED`, and only the two fixed messages were emitted:

- `App registered and advertising`
- `Sending confirmation (skeleton)`

Both DEBUG messages appeared in configured process Logcat. They were absent from the private crash file, consistent with `LocalCrashReportingLogWriter` writing INFO and higher only. The full per-test captures were scanned for the synthetic host marker; none was found. Only Fido2-tag lines are retained to avoid unrelated device logs. Full capture digests: API 29 `DC22F38BBD71801F1F809D2286303A48B7C1113736A923BA32E6E8B347540020`; API 35 `E9AA8A4E26DA1E8407F25884BCCDC574353107F54232EB5F506EC6F343638CA7`.

- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 passed; XML SHA-256 `c858897c3a2ece08b4608e6e45113b21d30684f9c5caf9ffc3751a8e6e179390`.
- Android 15/API 35 AOSP ATD emulator: 1/1 passed; XML SHA-256 `10d2e76990074844ec92eeff18c1e7f5c4a6524335e9cccd4156bac6bb981ac8`.

A first harness iteration expected DEBUG messages in the private crash file and failed on that incorrect sink expectation; the process Logcat already showed both fixed messages. Source inspection confirmed the file writer filters below INFO. The final harness was corrected to assert the intended routing: fixed messages in Logcat and absent from the INFO-and-higher private file. Only the corrected passing XMLs are retained.

## Scope limits

This confirms the two successful callback/confirmation DEBUG messages through the configured debug/test Logcat path on API 29 and API 35, with synthetic host-name omission. No Bluetooth radio, remote host, or real profile was used. It does not verify callback timing under Android's Bluetooth stack, release Logcat routing, production signing/R8, rotation/fallback, or OEM behavior. Together with `t122-bluetooth-hid-authenticator-impl-configured-api29-api35-candidate-3b349c-20261123.md` and `t122-bluetooth-hid-advertising-permission-configured-api29-api35-candidate-3b349c-20261124.md`, all four Logger call sites in this source now have candidate-bound configured debug/test observations on these two cohorts; T122 remains open for broader emitter and destination gaps.
