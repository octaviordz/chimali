# Release-derived configured writer, rotation and fallback — API 29 — 2026-11-23

## Candidate and build

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Built `:app:assembleDiagnosticRelease :app:packageDiagnosticReleaseAndroidTest --no-daemon -PchimaliTestBuildType=diagnosticRelease --console=plain` from the frozen candidate. The target is non-debuggable, R8-minified and resource-shrunk. The isolated variant uses development signing rather than production signing.
- Target APK SHA-256 `0F4C28D699F4904FEE5AE584205CFDC83C18329D55BE4E6A8F34061DBC4BD8DD`; instrumentation APK SHA-256 `0C1F97A033D323E0027737C079EE52EB940E98BFF82E19BAD186D4526BDC5886`.
- Existing candidate test source `app/src/androidTest/kotlin/com/chimali/security/ConfiguredFidoDiagnosticPrivacyTest.kt` SHA-256 `7E4704C37E2173A861613F8FFBD1DE2D37C87CE803AAFDFC54F90E857F94BF67`.

## API 29 results

On the physical Xiaomi Mi A2 / Android 10 / API 29:

- `configuredWritersRedactSyntheticValuesAndOmitThrowableDetails` passed 1/1. The real `ChimaliApplication`/`Fido2Initializer` configured writer emitted the startup record and fixed INFO/WARN/ERROR forms to app-private storage; synthetic message, tag, throwable, cause and stack markers were absent. The run ID and markers were absent from Logcat, as expected for the non-debuggable target.
- `configuredFileWriterRotationAndFallbackOmitSyntheticValuesAndFailures` passed 1/1. Current and rotated crash files contained redacted records and fixed throwable wording without the marker; simulated private-directory failure emitted the fixed fallback text without synthetic values, private path or exception details.
- Both isolated packages were uninstalled and verified absent. No Logcat buffers were cleared. The Play Protect prompt asked to upload the APK for scanning; “Don't send” was selected, so the package was not uploaded.

## Limits

This adds physical API 29 coverage for the named configured writer, rotation and filesystem-fallback cases. It does not establish production signing, other Android versions/OEMs, every diagnostic emitter or failure edge, or native/iOS behavior. T122 remains open.
