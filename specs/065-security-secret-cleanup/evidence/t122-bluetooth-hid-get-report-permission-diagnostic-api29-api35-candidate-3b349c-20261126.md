# Bluetooth HID GET_REPORT permission-denial diagnostic — candidate 3b

## Scope

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidCallbackCoordinator.kt`, candidate SHA-256 `0c72c0e9e6c8648daf5fece98d85208435c83664cce6e6e9544945a70bda91fc`.
- The probe invoked the candidate `hidCallback.onGetReport()` callback with a mocked HID profile whose `replyReport()` throws a synthetic `SecurityException` containing a unique marker. `Fido2Initializer.init()` configured the app's diagnostic writers. The callback emitted the fixed `onGetReport: BLUETOOTH_CONNECT permission denied` ERROR.
- The test asserted that the fixed label was appended to the configured app-private crash log and that neither the synthetic host-address marker nor exception-message marker appeared in the appended output. PID-filtered `Fido2` Logcat contained the fixed ERROR on both cohorts and neither marker.
- Temporary test source SHA-256: `3AC45A12DA6379968D692F53AE1AB910EA8A915EB5A7445891B66CB068DE47CD`. Test APK SHA-256: `6987DE207E7681A908D0A9E3294856AF20A78DE609920CD2FFFDFC3B70309A42` (163,255,542 bytes). The temporary test source was removed from the candidate worktree after capture; the archived copy is in the adjacent bundle.

## Results

- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 passed. XML SHA-256 `6E0E6A7BBCB1F9DA6B6CBF3FC0C96073B992FC4A5E1EAB9066FE5699FDEC0E9A`.
- Android 15/API 35 AOSP ATD emulator: 1/1 passed. XML SHA-256 `EEFA02C2DD4ECB4ED6F52B7AD282A0F28F644111DEDE980AE12C449D21CEE3D9`.
- PID-filtered Logcat excerpts, device facts and the exact temporary test source are retained in `candidate-3b-t122-hid-ongetreport-permission-api29-api35-20261126/`.

## Limits

This is a synthetic exception-injection test through the real callback implementation. It does not establish an Android platform permission denial, live Bluetooth/HID behavior, release/R8 routing, production signing, rotation/fallback, or other callback branches. The API 35 cohort is an emulator. This adds one configured debug/test branch observation; it does not establish coverage or safe routing for all 43 logger call sites in the coordinator. T122 remains open.
