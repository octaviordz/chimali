# T122 CredentialRepository diagnosticRelease same-DEX probe — API 29 — 2026-11-24

## Candidate and build scope

- Frozen candidate source: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source under observation: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImpl.kt`; candidate SHA-256 `789b70cb0e5a6573bdf6cf5fdb14d2af9a76b0b7836502f6b3a4a102fe4a627c`.
- Device: physical Xiaomi Mi A2, Android 10 / API 29, serial `2ac6876`.
- Target package: `com.chimali.diagnosticrelease`; instrumentation package: `com.chimali.diagnosticrelease.test`.
- Build command: `./gradlew -PchimaliTestBuildType=diagnosticRelease :app:assembleDiagnosticRelease :app:assembleDiagnosticReleaseAndroidTest`.
- `diagnosticRelease` inherits the release build with minification and resource shrinking enabled; target was non-debuggable. No broad temporary R8 keep rules were added. The existing diagnostic-probe rule keeps `BaselineMeasurements` for the existing direct-sink probe.
- This build adds a temporary, non-exported, manifest-declared provider in the diagnosticRelease source set. The provider runs the repository probe in the app DEX and returns sanitized observations through Android's `ContentProvider.call` API. The test APK does not link to repository/database classes or generated methods across R8 outputs. The provider makes these selected branches reachable in this test build; therefore this is not proof that the exact frozen product APK has the same reachability graph or that R8 retains otherwise unreachable branches.

## Probe and observations

The repository's aggregate event failures and selected in-memory SQL failures ran with a synthetic `IOException` marker and an isolated SQLDelight in-memory database. Instrumentation passed 1/1. The provider asserted fixed repository error wording and marker exclusion. The app-private crash file contained all 11 fixed diagnostic labels (including two authentication-event records), with the marker absent. The target reported `target_debuggable=false`.

The target process had zero `Fido2` tag lines for the selected fixed labels; the marker was absent from the target process Logcat capture. The instrumentation's separate `T122SameDexCapture` tag is used only to retain sanitized evidence and is not an app diagnostic destination.

The PID-scoped Android `SQLiteLog` capture contained eight generic missing-table/SQL-syntax lines. The synthetic marker and its uppercase-hex form were absent. These platform messages are not attributed to the app's Kermit writer.

The generated R8 mapping maps `CredentialRepositoryImpl` to `df0` and `Fido2Database` to `vz0`, demonstrating that the same-DEX target was minified. The temporary provider remains named because it is a manifest entry point.

## Limits and conclusion

This is stronger than the earlier cross-APK probe and the broad-keep-seam attempt: it exercises selected paths after normal diagnosticRelease minification without broad application or SQLDelight keep rules. It covers only the named aggregate and SQL failure branches on this API 29 device. The added provider changes reachability and the diagnostic package/signing are test-only, so it does not establish ordinary product APK reachability, release signing, other repository branches, rotation/fallback for this path, other OEMs, provider/native retention, or iOS behavior. Those remain UnVerified; T122 stays open.

## Retained artifacts

The `candidate-3b-t122-credential-repo-diagnosticrelease-samedex-api29-20261124` folder contains device/build facts, exact build and instrumentation outputs, sanitized process/private-writer/SQLite observations, temporary provider and test sources, manifest overlay, the diagnostic R8 rule, and mapping confirmation. App APK SHA-256: `B305DC8F861FE4278CB6684DB5AA3038EB5627847DCC2A619E183026A7C73822`; instrumentation APK SHA-256: `764FC309B21B22B11749FA9869335E8D86B97171C4BED5176FFB21F305B51331`. These artifacts include a temporary in-app test provider and are not candidate release APKs.
