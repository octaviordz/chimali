# FidoBleGattServer unauthenticated request diagnostic — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/FidoBleGattServer.kt`, SHA-256 `d001f88c68f0e4c2e8db0398e18958557110a4ba7ac4dada2c6cbecc0c96b286`.
- Exercised candidate test: `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/FidoBleGattContractTest.kt`, SHA-256 `3ce541c142a2d88f8b87802464e42d9555e3f2d31eaf6421157479af0b4e0633`.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.transport.FidoBleGattContractTest' --console=plain --no-daemon` (Windows, Gradle 9.6.0, JDK 25).
- Result: all 17 tests passed. The source-specific `unauthenticated request diagnostics omit platform bond state` case injects synthetic bond-state `777`, captures Kermit output with `CapturedDiagnostics`, confirms the fixed rejection message was emitted and confirms the synthetic state marker was absent.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.data.transport.FidoBleGattContractTest.xml`, SHA-256 `cc3fe491602e92da13e46e49cecbbe474a13ec70385356260646f27e38a1f7b7c`.
- Scope: host-only evidence for this fixed unauthenticated-request warning. Bluetooth GATT runtime, production Android diagnostic destination and physical/OEM behavior remain Unverified. No candidate source changes were made.
