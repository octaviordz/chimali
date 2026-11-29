# T122 MnemonicQrScanner word-count diagnostic — API 35 — 2026-11-24

## Candidate and source identity

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/MnemonicQrScanner.kt`, candidate SHA-256 `48dfd10d40cc0f23493e6229d3f3c5a0e3618d01060f29b8c02cd52067e07b3a`.
- Temporary instrumentation source: `candidate-3b-t122-mnemonic-qr-word-count-api35-20261124/probe-source.kt`, SHA-256 `B27FF84F189EDBDEAD0E9A34D2BB8B3167040FEC83B0215AC3229E355D91C332`.
- Temporary device-test manifest: `candidate-3b-t122-mnemonic-qr-word-count-api35-20261124/device-test-manifest.xml`, SHA-256 `6142BE4F1395A6432058D9F4DB5F0A108B17CADC5547C838B76B889CC652336B`; this requests CAMERA for the isolated test package only.

## Procedure and result

- Device: API 35 AOSP Android Test Device emulator, Android 15, build fingerprint `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`.
- The Compose test mounted the candidate `MnemonicQrScanner`, opened the emulator camera through CameraX, and supplied a synthetic one-word raw value from a mocked ML Kit barcode scanner on its first frame. It then removed the composable. The temporary test granted CAMERA to its instrumentation package and revokes it afterward if it was not initially granted.
- Result: 1/1 passed; XML SHA-256 `6101F48447F6EF929640F8BC6B25E9B4744F87BC000FA6C097290D9E6F4B3197`.
- The fixed warning `QR scan had 1 words, need 24. Continuing scanner...` reached the configured private crash file and process Logcat. The synthetic raw-value marker was absent in both destinations, asserted by the test. Sanitized, uniquely tagged excerpts: SHA-256 `A82DE2D2DE4B4F44CE80143BDFA121529B66390EFA8CA49C0B30C120B7594F80`.

## Limits

This covers the word-count validation/warning branch through CameraX on one API 35 AOSP emulator, with a synthetic ML Kit result. It does not establish real QR scanning, content classification by ML Kit, API 29/physical/OEM behavior, non-debuggable/release routing, rotation or fallback. The raw-value marker is synthetic. T122 remains open.
