# T122 Android lookup trace sink API 35 probe — 2026-11-23

## Candidate source and test build

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Product source `AndroidLookupTraceEventSink.kt`: SHA-256 `3c60b71de8a090fa92c2e2e79f583dbdc36400df126332fc95ec17a8c311c0b4`.
- `PrivacyScrubbingLogWriter.kt`: SHA-256 `a85df698762a984a2eaf5d76f25b4312dc7535b79c79e8f3c91d38e6839e8518`.
- Temporary Android device-test source retained at `t122-probe-sources-candidate-3b349c-20261123/AndroidLookupTraceEventSinkT122DeviceProbeTest.kt`, SHA-256 `5f83214a163f30ebf885f045af8b2d8157548fcc0373931f4c26d1f731dd14e5`.
- Test APK SHA-256: `404fcea7d6a27538f364d50b29da26ea3148098cab20cf9623fe462677472e72`.
- Command: `ANDROID_SERIAL=emulator-5556 .\gradlew.bat :feature:fido2:connectedAndroidDeviceTest -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.util.performance.AndroidLookupTraceEventSinkT122DeviceProbeTest`.
- The only selected target was AVD `sec065_candidate3b_aosp35`, API 35 (`emulator-5556`), build fingerprint `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`. Gradle reported `Running tests on devices: sec065_candidate3b_aosp35(AVD) - 15`.
- The probe source was added temporarily to `androidDeviceTest`, then removed. The frozen worktree is clean at the exact candidate commit; no product source changed. The test APK and candidate source identity are retained here for provenance.

## Result and destination

- Result: 1 test passed; 0 failures, errors or skips. The XML report is `candidate-3b-t122-device-api35-results-20261123/TEST-sec065_candidate3b_aosp35(AVD) - 15.xml`, SHA-256 `75984d4d654b29402f175987ff20bc020a0d2e3153c440a524c8039fd49db502`.
- The test configured `PrivacyScrubbingLogWriter(LogcatWriter())`, called the exact candidate mapping and terminal sink with synthetic process UUID `SEC065_T122_LOOKUP_SINK_20261123_A7D3` and numeric cookies, and used the resulting Android Logcat output as evidence.
- The per-test Logcat file `candidate-3b-t122-device-api35-results-20261123/logcat-com.chimali.fido2.util.performance.AndroidLookupTraceEventSinkT122DeviceProbeTest-emitSyntheticLookupCorrelationToAndroidLogcat.txt` has SHA-256 `168b8c863d4a373067c8456c30c720a22ebd256db342bc75c3c1a7072b3286b7`. It captured exactly the expected mapping and terminal fields under tag `Fido2`, with no throwable or extra diagnostic fields.
- After the run, the isolated AVD had no Chimali test package or instrumentation registration installed. No user device, app data, or Logcat buffer was cleared.

## Scope limit

This is an API 35 AOSP emulator observation of the exact candidate sink through the `PrivacyScrubbingLogWriter` plus Android `LogcatWriter` path. It does not invoke `Fido2Initializer`, establish its complete app initialization or release-mode local-file wiring, test OEM/physical devices, or exercise `Trace.beginAsyncSection`/`endAsyncSection` and resumed/suspended lifecycle paths. Those remain Unverified; T122 remains open.
