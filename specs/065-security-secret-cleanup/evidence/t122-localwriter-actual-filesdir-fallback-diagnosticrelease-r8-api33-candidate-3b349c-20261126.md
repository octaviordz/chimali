# Configured local writer fallback at the isolated app files directory — API 33 — candidate 3b

## Candidate and build identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- The test ran the non-debuggable, R8-minified/resource-shrunk `diagnosticRelease` app with isolated application ID `com.chimali.diagnosticrelease`; it was development-signed. No temporary keep rule was added for `LocalCrashReportingLogWriter`.
- Physical cohort: Moto G Stylus 5G (2022), Android 13/API 33.
- Command: `:app:connectedDiagnosticReleaseAndroidTest -PchimaliTestBuildType=diagnosticRelease -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.LocalWriterActualFilesDirFallbackDiagnosticReleaseT122ProbeTest --no-configuration-cache --max-workers=1`, with `ANDROID_SERIAL=ZY22G3FJSX` set for this single-device run.
- Build result: `BUILD SUCCESSFUL`; 452 actionable tasks, 10 executed and 442 up-to-date. The test passed 1/1 with zero failures, errors or skips (0.116 seconds).
- App APK SHA-256: `E6D8283A7A002EB3FC892B25FCAAA03D6797783BB4EE8AD4D56784D26DD2DEEB`. Instrumentation APK SHA-256: `DD75E4EBD1F1F3193B0E75359E286810002D80A60872BEF2E12A3A0466EF03D6`. Binaries are not retained.

## Procedure and result

The instrumentation test preserved any existing `logs` directory inside the isolated diagnostic package, placed a regular-file blocker at that package's actual `filesDir/logs` path, and emitted a synthetic CTAPHID_INIT INFO message through the app's startup-configured logger. It captured `System.err` and asserted the fixed `CrashReportingWriter: local log unavailable` fallback while excluding the synthetic marker, app files path and filesystem error detail. PID-scoped Logcat omitted both the marker and the CTAPHID_INIT message. The test restored `System.err` and the prior logs directory in `finally`. After the run, `pm path com.chimali.diagnosticrelease` returned no installed package.

The sanitized JUnit XML, test source, build/device facts and assertion summary are in `candidate-3b-t122-localwriter-filesdir-fallback-api33-20261126/`. The test source SHA-256 is `852B66C7A018D978048A59B006EBDB2DB524261B4920E26A243B1267324F5FC1`.

## Limits

This adds physical API 33 evidence for one synthetic local-writer fallback path through the startup-configured destination. It does not establish production signing, production R8 mapping, other emitters or branches, crash-log rotation, real Bluetooth/HID, or independent semantic acceptance. The app/test package is isolated and development-signed; this result does not complete T122.
