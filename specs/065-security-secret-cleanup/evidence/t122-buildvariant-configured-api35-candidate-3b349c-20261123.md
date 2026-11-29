# BuildVariant configured Logcat probe — 2026-11-23

- Frozen product candidate: 3b349c903db7fa495133d29e71d9ebc802980ef0; tree ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Production source: core/common/src/androidMain/kotlin/com/chimali/core/common/BuildVariant.kt, SHA-256 1fce595afb70d1c765f916db5a296d3c3c79624304a0c2de952777f2bfdb0371.
- Probe: API 35 AOSP emulator, Android device-test instrumentation. The test forced the ClassNotFoundException branch with a synthetic detail marker and observed the fixed message in process-filtered Logcat. The synthetic detail was absent.
- Result: 1/1 passed. This is limited to one reflection-failure branch and the configured debug/test Logcat destination; the other reflection branches, release routing, and physical/OEM output remain UnVerified.
- Exact invocation: ANDROID_SERIAL=emulator-5554 .\gradlew.bat :core:common:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.core.common.BuildVariantConfiguredT122ProbeTest' --console=plain --no-daemon.
- Temporary instrumentation source was removed from the frozen candidate after capture. Test source SHA-256 2DC785402635F9285BD155765F330364FFF068F272A3DE0EF3238AE6D6A2BC88; JUnit XML SHA-256 8A42BB105E199FBF6BBAD2E9BFBFA9D1FDAEE0E2F7E2E09D3001F3B6D806D566; sanitized Logcat excerpt SHA-256 050328C8314318B0640933CD25A4841E84B47195A919A8224CF2F3CDCEDACF3F.
