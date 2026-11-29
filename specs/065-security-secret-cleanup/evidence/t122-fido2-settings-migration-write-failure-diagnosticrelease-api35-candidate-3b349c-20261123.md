# FIDO2 settings migration-write failure — diagnosticRelease API 35

- Candidate production commit/tree: 3b349c903db7fa495133d29e71d9ebc802980ef0 / ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Production source: feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2SettingsRepositoryImpl.kt; SHA-256 FB2672C1A31D3C980FECB2E049F4C9A279D8210FCDF5273D7487BA5DA25BFBE7.
- Instrumentation source SHA-256: 6A2B1F3A9AD6B0EA43FAADD4B89D735FB2741DC60E90CE2B0946564C30022024.
- diagnosticRelease APK SHA-256: 4FD9AB8CD4DFC12B02ABB2EBE1B704D2A9964F0A98E5F6EC6512B0731524153B.
- diagnosticRelease instrumentation APK SHA-256: F06D2FE5CDB07D82367E64F86EA5F214B637EC85861CD27C686A13469FE5B96B.

## Procedure and result

The test used the non-debuggable, minified diagnosticRelease application identity on an API 35 AOSP Android ATD emulator. It stored a synthetic legacy credential-count value in the isolated diagnosticRelease package, injected a DataStore update IOException with a synthetic marker, and verified the repository returned the current DataStore value, retained the legacy value for retry, and wrote the fixed fallback diagnostic to its private log. Assertions confirmed the marker was absent from the private log and process Logcat, and the fixed warning was absent from Logcat. The test passed 1/1 with zero failures/errors/skips.

Command:

    ANDROID_SERIAL=emulator-5554 .\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest -PchimaliTestBuildType=diagnosticRelease '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.Fido2SettingsMigrationWriteFailureReleaseT122DeviceTest' --console=plain --no-daemon

Test result XML SHA-256: D04D4F15AD0034CEF3BB7565C2BDA105D27CEC6DA0E6FE87B890D70116C69954.

## Build and interpretation limits

A temporary app androidTest dependency and temporary R8 keep seams for Fido2SettingsRepositoryImpl, UserPreferences, AndroidX security-crypto and DataStore APIs were required so the release-derived instrumentation could call the minified target. Their exact pre-cleanup hashes and scope are retained in the device/build facts. All temporary test sources, dependency changes and keep rules were removed after the run; no product source or final build configuration changed. This demonstrates private-only routing for this named branch in the diagnosticRelease test harness; it does not establish normal production R8 mapping, production signing, release crash-file rotation/fallback, other migration branches, other cohorts or provider/native retention. T122 remains open.

Supporting artifacts are in candidate-3b-t122-fido2-migration-write-failure-diagnosticrelease-api35-20261123. The isolated diagnosticRelease and instrumentation packages were removed by the test task after the run.