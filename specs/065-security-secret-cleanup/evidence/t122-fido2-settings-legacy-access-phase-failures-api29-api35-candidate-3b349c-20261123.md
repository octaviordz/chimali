# FIDO2 settings legacy access-phase failures — candidate 3b

- Frozen candidate commit/tree: 3b349c903db7fa495133d29e71d9ebc802980ef0 / ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Production source: feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2SettingsRepositoryImpl.kt; SHA-256 FB2672C1A31D3C980FECB2E049F4C9A279D8210FCDF5273D7487BA5DA25BFBE7.
- Temporary instrumentation source SHA-256: E5DA3192EC35E79490454BA508317B13A9B435F84997A055773DE77A40CA6AB4.
- Instrumentation APK SHA-256 is recorded in the per-cohort device-facts files.

## Procedure and results

The probe injected a concrete synthetic SharedPreferences implementation into the repository's cachedLegacyPrefs field so it could raise failures at three distinct post-open operations without touching on-device preferences or keys. It exercised SecurityException from contains, GeneralSecurityException from getInt, and IOException from Editor.commit during legacy-key removal. Each case returned the current DataStore value 37, invalidated the cached preferences after the caught failure, emitted the fixed fallback diagnostic to the configured private writer and debug/test Logcat, and omitted the exception marker. For the removal failure, the migration had already updated DataStore to 42; the repository returned the original snapshot value 37 after catching the commit failure, and the synthetic legacy key remained present for retry.

The focused connectedAndroidTest target was run separately on each cohort; per-case 3/3 results are recorded in the JUnit XML:

| Cohort | JUnit XML SHA-256 | Sanitized output excerpt SHA-256 | Device facts SHA-256 |
|---|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 9898358FCA4E1BAB91FF0A3D8614048B0CD33C3264227E53E2FF9DC822F4D678 | CF4A518579E6F48E4621A969DBDABCD4DEA329C5AA6E48E9520E9BA4AA039A46 | 1FAA142C849D45A3C7F7901226EEFADDC01F8A99F2CBD978E1193B35A7BDA0F3 |
| API 35 AOSP Android ATD x86_64 emulator | 3C94360AC23828EAD0AADE00337F3049A120056D4CC74A085656D1D61F8666BD | 9A178665E2E20CA00746130DBF48BDA6913A52E6DEE5D8576070733F81E5923B | CA897737F3A7097589A516EF28DE3A92FEF001C04812C4E4A3C2B5F2C7C82E9F |

## Scope limits

This isolates the repository's post-open exception handlers, fallback, log output and cache invalidation. Direct field injection bypasses EncryptedSharedPreferences construction and crypto behavior; it is not evidence that the provider emits these exceptions in the same way. It does not cover normal production release mapping, other OEMs, rotation/fallback, or downstream/provider retention. No product source changed. T122 remains open.

Supporting artifacts are in candidate-3b-t122-fido2-legacy-access-phases-api29-api35-20261123. The temporary test source was removed from the product source tree after the runs.