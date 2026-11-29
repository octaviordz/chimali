# PRF derivation configured Logcat probe — 2026-11-23

- Frozen candidate: 3b349c903db7fa495133d29e71d9ebc802980ef0; tree ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Production source: feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/PrfKeyDerivation.kt, SHA-256 a03bbd60079334237ac9f5c203241eafe1cf98472c54d35dd2b9999a00f484eb.
- API 35 AOSP instrumentation initialized candidate FIDO writers and exercised successful derivation, first-output unavailability, and optional second-output unavailability with a synthetic credential identifier. The three fixed messages appeared in process-filtered Logcat; the identifier was absent.
- Result: 1/1 passed. Coverage is limited to these PRF diagnostic paths on API 35 debug/test Logcat. Unexpected exceptions, release/private-file routing, other call sites and physical/OEM destinations remain UnVerified.
- Exact invocation: ANDROID_SERIAL=emulator-5554 .\gradlew.bat :feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.PrfKeyDerivationConfiguredT122ProbeTest' --console=plain --no-daemon.
- Temporary instrumentation source was removed from the candidate after capture. Test source SHA-256 5D6B3858750468D12DE11330084D1CB5C224C7A55C1100A1FCE4D533E9B2DA23; JUnit XML SHA-256 FB71FA8F2DC9ACC83EDDB03505E4DAD35DDA52040386E10B0AD4D65B36C29568; sanitized Logcat excerpt SHA-256 D8E8D3631982284A3D87DCD3D93470D159FE484E40F648D231E1ED8C837818EB.
