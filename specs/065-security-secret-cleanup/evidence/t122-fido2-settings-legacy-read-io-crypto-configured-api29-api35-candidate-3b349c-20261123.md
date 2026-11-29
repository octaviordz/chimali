# FIDO2 settings legacy-read IOException and GeneralSecurityException diagnostics — candidate 3b

- Frozen candidate commit/tree: 3b349c903db7fa495133d29e71d9ebc802980ef0 / ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Production source: feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2SettingsRepositoryImpl.kt; SHA-256 FB2672C1A31D3C980FECB2E049F4C9A279D8210FCDF5273D7487BA5DA25BFBE7.
- Temporary device-test source SHA-256: D5BE958E02A41B1CF8225EBA28474567061207E7430C7D5746938C29B19D6B89.
- Android test APK SHA-256: 602B77076E72655D5FF58A0A0F935CD0F30AD274C41EE5AEC269E1A7D6D95F6B.

## Procedure and results

The synthetic test injected IOException and GeneralSecurityException while the repository opened legacy fido2_settings. Each branch returned the current value from an in-memory DataStore and was required to emit exactly one fixed fallback diagnostic to the configured private writer and process Logcat. The test asserted that the exception-specific synthetic marker was absent from both destinations. Each run created a unique synthetic AndroidKeyStore alias and deleted it in finally, then asserted it was absent.

Exact command, run separately on each cohort:

    ANDROID_SERIAL=<serial> .\gradlew.bat :feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.repository.Fido2SettingsLegacyReadConfiguredT122DeviceTest' --console=plain --no-daemon

| Cohort | Result | JUnit XML SHA-256 | Sanitized Logcat excerpt SHA-256 | Device facts SHA-256 |
|---|---|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 2/2 passed; zero failures/errors/skips | D870385000B5DD5B6E55362A338128298406F13E1B829C4BE3A8B740B7C57477 | 500D048A5162B2D00D561002FEC25ECC9859E9D8917078C55E8F9ACC26225991 | 642F5DA3EC7EF96E211A199CEB327373D37E6E25AF2CC4FCF3B027374D7046EE |
| API 35 AOSP Android ATD x86_64 emulator | 2/2 passed; zero failures/errors/skips | 6F651474FFCE27B30C895FB6F3CB10FC45D808CFF30A73996491C77DD4FA2D74 | 815E01810E249A6509EA48C9F36DAAF6EFDE396B6976A83F799EB14044B09BAE | 721A988153B44057A7FAB0A1D501750D9D54C4338E2015FE5C389F494BCA7D15 |

AndroidX AndroidKeysetManager emitted a generic missing-keyset warning/stack trace while opening the fresh synthetic preferences on API 35. The synthetic exception markers were absent; those library lines are not attributed to Chimali's configured writer.

## Scope limits

This covers only the IOException and GeneralSecurityException branches while opening legacy preferences through the debug/test configured private writer and Logcat on these two cohorts. It does not cover SecurityException (documented in the companion report), exceptions from contains/read/migration writes/removal, release routing, rotation/fallback, other OEMs or provider/native retention. No product source was changed. T122 remains open.

Supporting artifacts are in candidate-3b-t122-fido2-settings-legacy-io-crypto-api29-api35-20261123. The temporary instrumentation source is retained there; it was removed from the product source tree after the runs.