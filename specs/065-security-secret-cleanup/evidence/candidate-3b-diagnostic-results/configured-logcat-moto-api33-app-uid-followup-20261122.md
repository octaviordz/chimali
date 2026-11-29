# Candidate 3b Moto configured-writer Logcat UID follow-up

- Candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Device: physical Moto G Stylus 5G (2022), Android 13/API 33, serial `ZY22G3FJSX`.
- App APK SHA-256: `1E0F00E51089C2FE01B8684115ABFC4505E8EBC7E33436B7757E960B43D9300F`.
- Instrumentation APK SHA-256: `0C1F97A033D323E0027737C079EE52EB940E98BFF82E19BAD186D4526BDC5886`.
- Test: `ConfiguredFidoDiagnosticPrivacyTest.configuredWritersRedactSyntheticValuesAndOmitThrowableDetails`, invoked with `expectedDebug=false` and unique synthetic marker/run ID.

## Result

JUnit again reported one failure at the broad assertion `Release FIDO diagnostics must not reach Logcat`. The app-private INFO/WARN redaction and throwable-omission assertions execute before that assertion and passed.

After installation, Android assigned UID `10782`/`1010782` to `com.chimali.diagnosticrelease` and UID `10783`/`1010783` to `com.chimali.diagnosticrelease.test`. A retained-buffer query scoped to those four UIDs found **zero** occurrences of the synthetic marker or run ID. A separate full-buffer query found one matching line, emitted by `adbd` PID `20863`; no matching app/test UID output was found. This confirms that the global run-ID filter can fail on the instrumentation command record even when the app and test packages do not emit the marker.

## Disposition and cleanup

The process-scoped no-marker observation passes for this run. The broad configured-writer JUnit result remains **Failed**, and the Moto configured-Logcat test disposition remains **Unverified** until the test filter is scoped to the app/test process. The app-private destination assertions remain passed. No raw Logcat was retained and no Logcat buffer was cleared. Both diagnostic packages were uninstalled and verified absent; the normal `com.chimali` package remained installed. No app data or clipboard content was read or changed.
