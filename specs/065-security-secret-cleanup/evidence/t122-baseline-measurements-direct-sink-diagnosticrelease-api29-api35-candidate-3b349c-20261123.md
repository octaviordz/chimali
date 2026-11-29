# T122 BaselineMeasurements direct sink — diagnosticRelease API 29/API 35 — 2026-11-23

## Candidate and build

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt` (candidate source; unchanged).
- Production source SHA-256: `50f7ab766b915c76ebea8c08cd56205fa76f37f2056cef68bd6d13b1af0f0119`.
- Probe source: `app/src/androidTestDiagnosticRelease/kotlin/com/chimali/security/DirectFidoPerformanceLogcatPrivacyTest.kt`; SHA-256 `908ed1cf86fef7bc1d25be268d7d55c124626cf60ef0f49112dfb030aa17b31f`.
- Build command: `:app:assembleDiagnosticRelease :app:packageDiagnosticReleaseAndroidTest --no-daemon -PchimaliTestBuildType=diagnosticRelease --console=plain`; passed with Gradle 9.6.0.
- App APK SHA-256 `0f4c28d699f4904fee5ae584205cfdc83c18329d55be4e6a8f34061dbc4bd8dd`; instrumentation APK SHA-256 `0c1f97a033d323e0027737c079ee52eb940e98bff82e19bad186d4526bdc5886`.
- `apkanalyzer manifest application-id` identified the APKs as `com.chimali.diagnosticrelease` and `com.chimali.diagnosticrelease.test`; `apkanalyzer manifest print` showed no `android:debuggable` attribute on the target, so Android's default is non-debuggable.

## Probe and observations

Ran only `DirectFidoPerformanceLogcatPrivacyTest#directPerformanceLogcatSinkEmitsOnlyFixedOperationAndTimingFields` using serial-scoped `adb install`, `am instrument`, Logcat capture, and uninstall on the physical Xiaomi Mi A2/API 29 and API 35 AOSP Android Test Device emulator. Each cohort passed 1/1. The test drives `BaselineMeasurements` with a synthetic response-packet marker and inspects only its own process's Logcat between unique start/end markers. It asserts that the fixed `MakeCredential` operation and timing fields are present and that raw, Base64, and hexadecimal marker variants are absent. A second segment verifies the fixed disconnect diagnostic and the same marker exclusions.

The retained process-scoped excerpts show the fixed direct `Log.println` outputs. The per-device runner transcripts, device/build facts, exact test source, and build/APK digests are in `candidate-3b-t122-baseline-measurements-release-api29-api35-20261123/`. Both diagnostic target and instrumentation packages were removed after each run; no log buffers were cleared.

## Limits

This validates the direct sink in the isolated, non-debuggable, minified and resource-shrunk `diagnosticRelease` variant on these two cohorts. The variant uses the development signing key and `proguard-rules-diagnostic-probe.pro`, which keeps `BaselineMeasurements` callable by the test; it therefore does not establish production signing or the unmodified production R8 mapping. It covers the tested success and disconnect outputs only, not every `BaselineMeasurements` state or other direct/configured emitters. T122 remains open.
