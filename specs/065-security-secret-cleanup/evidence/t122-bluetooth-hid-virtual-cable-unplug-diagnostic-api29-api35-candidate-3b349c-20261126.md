# Bluetooth HID virtual-cable unplug diagnostic — candidate 3b

## Scope

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidCallbackCoordinator.kt`, candidate SHA-256 `0c72c0e9e6c8648daf5fece98d85208435c83664cce6e6e9544945a70bda91fc`.
- The probe invoked candidate `hidCallback.onVirtualCableUnplug()` with a mocked paired device and an active synthetic session. `Fido2Initializer.init()` configured diagnostic writers. The callback emitted the fixed DEBUG label `onVirtualCableUnplug device=paired device`.
- The test asserted session-generation advancement, incoming-report queue cleanup, and transition to `Advertising`. PID-filtered `Fido2` Logcat contained the fixed DEBUG label on both cohorts without the unique synthetic host-address marker. The INFO-and-higher private writer did not receive the DEBUG label or marker.
- Temporary test source SHA-256: `EE7959877677487A356A2F00284A1BCC7F41A86EEE7CA04812CC3661DE2C802E`. Test APK SHA-256: `1420750BDB18BC8E8F962595AE1517866E6F813B7EFB8E78F9734C317E40E5EB` (163,253,882 bytes). The APK was produced in the ignored candidate-worktree build output and was not copied into the evidence bundle. The archived test source and run records are in `candidate-3b-t122-hid-virtual-cable-unplug-api29-api35-20261126/`.

## Results

- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 passed. XML SHA-256 `8829BF8D0688D3BAA60559E292258375BAECE8097245C6DC00AFE2B143DDCF4C`.
- Android 15/API 35 AOSP ATD emulator: 1/1 passed. XML SHA-256 `4C17465B8F73DD55A804C75BAAF7310FD06B4A5F53B449905DA71103DDBDE32D`.

## Limits

This is one mocked callback observation with debug/test writers. It does not establish live HID/Bluetooth behavior, physical permission or callback behavior from Android's stack, release/R8 routing, production signing, rotation/fallback, or the other coordinator callbacks. The API 35 cohort is an emulator. T122 remains open.
