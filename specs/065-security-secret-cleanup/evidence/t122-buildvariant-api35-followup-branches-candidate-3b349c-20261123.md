# BuildVariant API 35 follow-up branch probe — 2026-11-23

- Frozen product candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `core/common/src/androidMain/kotlin/com/chimali/core/common/BuildVariant.kt`, SHA-256 `1fce595afb70d1c765f916db5a296d3c3c79624304a0c2de952777f2bfdb0371`.
- One API 35 AOSP AVD instrumentation test invoked four synthetic reflection-failure paths and asserted that configured Logcat contained each fixed message without exception details. Three messages were observed: `ActivityThread class not found`, `currentApplication method not found`, and `invocation failed`. The `IllegalAccessException` / `access denied` branch did not reproduce.
- Aggregate result was 1 test with 1 failure, specifically the missing configured Logcat message `Failed to determine build variant via reflection: access denied`. This is a partial observation, not a pass; the fourth branch remains UnVerified.
- Exact invocation: `ANDROID_SERIAL=emulator-5554 .\gradlew.bat :core:common:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.core.common.BuildVariantAllFailuresT122ProbeTest' --console=plain --no-daemon`.
- JUnit XML SHA-256: `0a33803a4106f03616588f044613b512ecfc80ae43f3e67d26a2b8e11146c417`. Sanitized three-line Logcat excerpt SHA-256: `c7df7ca9d5648ace9c043b934ea65bd6fdacf61bf3e56ef6e8d7e87eb2cf88fd`.
- The temporary test and fixture were removed. No production source or build configuration changed. Physical/OEM and release output remain outside this AVD debug/test cohort.
