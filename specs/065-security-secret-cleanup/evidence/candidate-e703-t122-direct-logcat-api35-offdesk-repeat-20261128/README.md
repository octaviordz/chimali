# Candidate-e703 direct-Logcat repeat — API 35

## Candidate and device

- Candidate commit/tree: `e70363d947cf8245d59dd750fe6294daf93f0a21` / `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`.
- Checkout: `D:\temp\chimali-sec065-candidate-70`; clean before build and after the repeat.
- Device: API 35 AOSP Android ATD x86_64 emulator `emulator-5554`.
- Inputs: synthetic packet markers internal to `DirectFidoPerformanceLogcatPrivacyTest`; no user credentials or app data.

## Results

- Rebuilt `diagnosticDebug` and its instrumentation APK: BUILD SUCCESSFUL; 266 actionable tasks, 4 executed, 262 up-to-date.
- Rebuilt non-debuggable `diagnosticRelease` and its instrumentation APK: BUILD SUCCESSFUL; 417 actionable tasks, 6 executed, 411 up-to-date.
- `diagnosticDebug`: exact `DirectFidoPerformanceLogcatPrivacyTest` passed 1/1.
- `diagnosticRelease`: exact `DirectFidoPerformanceLogcatPrivacyTest` passed 1/1.
- Both runs used the previously pinned exact-e703 APKs and test-source hashes. Install/instrument output is retained in the adjacent `*-install-instrumentation.txt` files; APK and source SHA-256 values are in `source-apk-hashes.json`.
- All four isolated package IDs (`com.chimali.diagnosticdebug`, `.test`, `com.chimali.diagnosticrelease`, `.test`) were uninstalled. `pm path` confirmed each absent. The normal Chimali app package was not installed, replaced, cleared, or inspected.

## Limits

This repeat covers only the direct `BaselineMeasurements` Logcat path on an API 35 AOSP emulator. It does not establish production signing/runtime destinations, physical/OEM behavior, configured writer routing, crash rotation/fallback, other emitter/failure paths, API 29 deletion behavior, or live HID. `diagnosticRelease` uses the development signing configuration. The T122 reviewer disposition accepts this probe family with limitations; the repeat does not close T122.
