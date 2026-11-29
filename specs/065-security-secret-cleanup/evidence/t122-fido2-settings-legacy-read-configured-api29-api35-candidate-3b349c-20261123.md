# FIDO2 settings legacy-read failure diagnostic — candidate 3b

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2SettingsRepositoryImpl.kt`, SHA-256 `FB2672C1A31D3C980FECB2E049F4C9A279D8210FCDF5273D7487BA5DA25BFBE7`.
- Temporary instrumentation source: `evidence/candidate-3b-t122-fido2-settings-legacy-read-api29-api35-20261123/probe-source.kt`, SHA-256 `85929CA6C4C85AE110AE076B160BF13CE396D3AA25F2B0630A58F339F75C85A9`.
- Android device-test APK SHA-256: `06FB2CDB0DE75BF110457E9F3F3D76CD53084802D378CF26AF599A33EFB5B4FA`.

## Procedure and result

The instrumentation initialized the candidate `Fido2Initializer` writers, then used an isolated Context wrapper that throws a synthetic `SecurityException` when the repository opens legacy `fido2_settings` preferences. The repository returned the stored value `37` from an in-memory DataStore and emitted the fixed `Failed to read legacy EncryptedSharedPreferences for FIDO2 settings — treating as missing` diagnostic. The test asserted a new matching line in process Logcat, the fixed diagnostic in the configured private file, and absence of the synthetic marker from both destinations. The in-memory store avoids user settings; a unique synthetic AndroidKeyStore alias was deleted in `finally` and its absence asserted.

The focused command was run separately on each cohort:

```text
ANDROID_SERIAL=2ac6876 .\gradlew.bat :feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.repository.Fido2SettingsLegacyReadConfiguredT122DeviceTest' --console=plain --no-daemon
ANDROID_SERIAL=emulator-5554 .\gradlew.bat :feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.repository.Fido2SettingsLegacyReadConfiguredT122DeviceTest' --console=plain --no-daemon
```

| Cohort | Result | JUnit XML SHA-256 | Sanitized process Logcat SHA-256 | Device facts SHA-256 |
|---|---|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed; no failures/errors/skips | `64B5F29BAF1208E3E8CDD89FEA3237E39FB620412A11AF9B500D088B3A9F4EAD` | `6D8FA946E471E1207E0B70BB08B1F1A97A2FBEEAC145E194537D8D082FD50EB2` | `CEDC973A9B3EA5045BD0E9C26C0403FF2E43E1014870907E288A72C650100EF9` |
| API 35 AOSP Android ATD x86_64 emulator | 1/1 passed; no failures/errors/skips | `3401465B6B601066EA7DC4866FADF3538D6BECA0D1DA1157EFCBFBEAC02953EC` | `1F782A841F2C0FF1BA2999AC9FAC49BA4EA39768F4DF22EE79B100754F975A65` | `B146735E4C689BCF1FED11AD624C1D9246E20F36B380D5EAFCF749DB8909C9A1` |

The sanitized Logcat excerpts preserve only the new fixed Fido2 line; test assertions also searched the full process output for the synthetic marker. AndroidX `AndroidKeysetManager` emitted generic missing-keyset warning/stack output while opening the fresh synthetic preference file. That output did not contain the marker; it is library output and is not attributed to Chimali's configured writer.

## Scope limits

This verifies only the caught `SecurityException` branch from legacy preference access through the debug/test configured Logcat and private writer on these two cohorts. It does not cover `IOException` or `GeneralSecurityException` from legacy access, migration write/removal failures, release routing, rotation/fallback, other OEMs, or downstream/provider retention. No product source was changed. T122 remains open.
