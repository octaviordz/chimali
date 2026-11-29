# MainActivity startup permission warning — diagnosticRelease — 2026-11-23

## Candidate and build

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate production source: `app/src/main/kotlin/com/chimali/MainActivity.kt`, SHA-256 `62059b98d1b86964d582004252c348fae220f7e60dca742e5296e8241a05ac9e`.
- Built the non-debuggable, minified/resource-shrunk `diagnosticRelease` target and its instrumentation APK from the frozen candidate. This diagnostic variant uses development signing and is not the production signing/mapping configuration.
- Probe source is retained as `candidate-3b-t122-mainactivity-permission-diagnosticrelease-api29-api35-20261123/probe-source.kt`; it invokes the production `logDeniedStartupPermissions` helper with one synthetic denied permission and captures the Android `Log.w` output from the instrumentation process.

## Observations

- Physical Xiaomi Mi A2 / Android 10 / API 29: instrumentation passed 1/1 and the process-scoped capture contained the fixed warning, `Some startup permissions were denied at startup.`
- API 35 AOSP Android Test Device emulator / Android 15: instrumentation passed 1/1 and the process-scoped capture contained the same fixed warning.
- The probe asserts that the synthetic permission name does not appear in the emitted segment. The retained excerpts contain only the fixed warning. Each run's instrumentation output reports `OK (1 test)`.
- Both isolated target and instrumentation packages were uninstalled after each run and verified absent. No Logcat buffers were cleared.

## Limits

This tests the direct warning helper and `Log.w` sink with synthetic input. It does not launch `MainActivity`, trigger the OS permission prompt, prove runtime permission-denial behavior, or cover other Android versions/OEMs. The diagnostic variant's development signing and test build configuration do not establish production signing or production R8 behavior. This evidence supports only the named direct sink and cohorts; other destinations and source rows remain open. T122 remains unchecked.
