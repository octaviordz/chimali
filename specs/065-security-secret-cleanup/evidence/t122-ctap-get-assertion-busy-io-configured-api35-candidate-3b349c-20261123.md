# CTAP GetAssertion busy and I/O failure Logcat probe — 2026-11-23

- Frozen candidate: 3b349c903db7fa495133d29e71d9ebc802980ef0; tree ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Production source: feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandler.kt, SHA-256 380d96c0f38bf60375b5c34bb0a88d6d9627b479b32016610540a66786c5ebd9.
- API 35 AOSP instrumentation exercised the busy-lock return and a synthetic IOException during credential lookup after initializing candidate FIDO writers. Both fixed diagnostics appeared in process-filtered Logcat, and the synthetic exception and RP markers were absent. Protocol responses were checked (CHANNEL_BUSY and generic error).
- Result: 1/1 passed. Combined with the separate no-credential probe, three handler paths now have configured API 35 debug/test Logcat evidence. Other branches, release/private-file routing and physical/OEM output remain UnVerified.
- Exact invocation: ANDROID_SERIAL=emulator-5554 .\gradlew.bat :feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.Ctap2GetAssertionMoreBranchesT122ProbeTest' --console=plain --no-daemon.
- Temporary instrumentation was removed from the candidate after capture. Test source SHA-256 0969FC7A1E63291FD6C2866DCC9AE4B8328760630DBC8562237C89FE768BFFC1; JUnit XML SHA-256 6246F2D10A0DBA8A843E16DA568A08B33D329C037897DBCEA695B1D520865730; sanitized Logcat excerpt SHA-256 E059522B1A2106416AAD4E802CEA84DA17150EB4A630F8C05DE3542C7882993C.
