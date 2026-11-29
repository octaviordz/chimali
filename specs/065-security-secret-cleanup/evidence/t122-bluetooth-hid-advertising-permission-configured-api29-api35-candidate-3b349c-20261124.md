# Bluetooth HID advertising permission failure — configured output on API 29 and API 35 — 2026-11-24

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate production emitter: `core/bluetooth/src/main/kotlin/com/chimali/core/bluetooth/impl/BluetoothHidAuthenticatorImpl.kt`, SHA-256 `2d9724bd70da9c924177edbb46cf1cc9eb771ebb0f791af78b0bff85a220add9`.
- Temporary probe: `evidence/candidate-3b-t122-bluetooth-hid-advertising-permission-api29-api35-20261124/probe-source.kt`, SHA-256 `861992785bd1604b530d8ae42a645c5e3c1606d3fe6c7f88749aca06b7fe567b`.
- Command: :feature:fido2:connectedAndroidTest filtered to BluetoothHidAuthenticatorAdvertisingPermissionT122DeviceTest, run serial-scoped once per device.
- A temporary test-only dependency on `:core:bluetooth` was required by the FIDO2 device-test source set. The exact patch is retained beside the probe; neither is a candidate product-source change.
- Test APK: `feature/fido2/build/outputs/apk/androidTest/fido2-androidTest.apk`, SHA-256 `40b53d13ff57618c97b5e0f0da6cde205365785c8c07ba8e1af45c2fca01c811` (163,221,704 bytes). It was built from the frozen candidate plus the temporary test harness.

## Probe and observations

The test initialized `Fido2Initializer` in the device-test target context, constructed the candidate `BluetoothHidAuthenticatorImpl` with a mocked adapter, supplied a mocked `BluetoothHidDevice`, and made `registerApp()` throw a `SecurityException` containing the unique synthetic marker `SEC065_T122_HID_ADVERTISING_PERMISSION_20261124`. It confirmed exactly one registration attempt and that authenticator state stayed `IDLE`. The test read only the appended portion of the app-private crash log and asserted that it contained the fixed message `Bluetooth permission denied when starting advertisement` and did not contain the marker.

The configured Logcat capture contained the same fixed message on each cohort. The complete per-test capture was checked for the unique marker; none was found. Only Fido2-tag lines are retained to avoid storing unrelated device logs. The full capture digests were API 29 `B5BE023613A66EB47E826734B5A9D20D63A4DF2FD7D1DB261E279FBB6206179E` and API 35 `DD765C1119E7054F3CD6633773772EF523EE741E7683727315EDA6DF45CCF696`.

- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 passed, no failures/errors/skips. XML SHA-256 `47a1e01bef003d3838fad070ba36fe6ea0763598178598adbb2306e8a7fb22d`.
- Android 15/API 35 AOSP ATD emulator: 1/1 passed, no failures/errors/skips. XML SHA-256 `b17ea6f05d8c3c136af62ddcd1af9d79ef88bd0496fb073fe4b41dd687acca40`.

Sanitized Logcat excerpts and the XML/source hashes are retained in the bundle directory listed above.

## Scope limits

This is configured debug/test-path evidence for the `startAdvertising()` `registerApp()` permission-failure branch. The mocked Bluetooth profile means no radio, host, or real peer interaction occurred. It does not establish production signing/R8 routing, asynchronous registration callback behavior, the confirmation message, crash rotation/fallback, or OEM-specific output. The constructor-time `getProfileProxy()` failure is covered separately by `t122-bluetooth-hid-authenticator-impl-configured-api29-api35-candidate-3b349c-20261123.md`. T122 remains open.
