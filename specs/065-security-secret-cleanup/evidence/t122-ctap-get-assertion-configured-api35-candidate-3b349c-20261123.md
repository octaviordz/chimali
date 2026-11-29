# CTAP GetAssertion configured Logcat probe — 2026-11-23

- Frozen candidate: 3b349c903db7fa495133d29e71d9ebc802980ef0; tree ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Production source: feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandler.kt, SHA-256 380d96c0f38bf60375b5c34bb0a88d6d9627b479b32016610540a66786c5ebd9.
- API 35 AOSP instrumentation initialized the candidate FIDO writers, encoded a synthetic GetAssertion request with the real candidate CborCodec, and returned no candidate credentials. The fixed NO_CREDENTIALS diagnostic appeared in process-filtered Logcat; the synthetic RP marker was absent.
- Result: 1/1 passed. Scope is this no-credential response path on the API 35 debug/test configured Logcat destination. Other handler branches, release/private-file routing and physical/OEM destinations remain UnVerified.
- Exact invocation: ANDROID_SERIAL=emulator-5554 .\gradlew.bat :feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.Ctap2GetAssertionConfiguredT122ProbeTest' --console=plain --no-daemon.
- Temporary instrumentation source was removed from the candidate after capture. Test-source SHA-256 6855F7516C4467F361DA2133A94FF9E57950468131BC4C4A45D57101ADE09899; JUnit XML SHA-256 CD7FE87BE96A0D9000EC6766BCBD1ADEFB34555BE7F1CE7B855B5945B695AC61; sanitized Logcat excerpt SHA-256 8609078D626F9263F100375075852CFCABE7249FD59FA04B11C9028F8BDAE962.
