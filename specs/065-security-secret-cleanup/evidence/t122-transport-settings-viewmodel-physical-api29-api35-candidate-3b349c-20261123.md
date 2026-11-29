# TransportSettingsViewModel exception diagnostics on physical devices — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/TransportSettingsViewModel.kt`, candidate SHA-256 `76d06ad872a9f20578905a2d92ac7bbd97cd99d56c77b9b8ff0ae3664f086b30`.
- Exact temporary probe source: `candidate-3b-t122-transport-settings-physical-api29-api35-20261123/TransportSettingsViewModelConfiguredT122ProbeTest.kt`, SHA-256 `226a6f3d3606826be1828ecf78799d9488eb7d9daecd36a94066a8d11397386d`. It exercised synthetic `IOException` during settings read and save. Each test asserted the corresponding sanitized state (`read_failed` / `write_failed`), fixed Kermit diagnostic in test-process Logcat, and absence of exception detail.
- Mi A2, Android 10/API 29: 2/2 passed; XML SHA-256 `8a54f4a3403121e99b21cb43160331077828317b6f260ed2fcea6814d655efa1`.
- ASUS AI2302, Android 15/API 35: 2/2 passed; XML SHA-256 `d88407d3a2479e95117f4a44bc668b03ef3ac2fcb19180bcbbe0a9f8456a5930`.
- This covers two settings exception paths through debug/test Kermit Logcat only. Other state transitions, release and private/rotated/fallback destinations remain UnVerified; the wider T122 matrix remains open.
