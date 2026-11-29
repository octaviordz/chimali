# FIDO2 settings legacy migration-write failure diagnostic — candidate 3b

- Frozen candidate commit/tree: 3b349c903db7fa495133d29e71d9ebc802980ef0 / ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Production source: feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2SettingsRepositoryImpl.kt; SHA-256 FB2672C1A31D3C980FECB2E049F4C9A279D8210FCDF5273D7487BA5DA25BFBE7.
- Temporary instrumentation source SHA-256: 8E6422111B433B49750C7161EB40FF2BEF41322C9509A3C18E0075297A114EEE.
- Instrumentation APK SHA-256: 23791FBB974E196648DA07CBAE53F5AB4BAE896861743348A5A71F6FD0D392B4.

## Procedure and results

The probe stored a synthetic legacy credential-count value (42) in EncryptedSharedPreferences created with the instrumentation test package's isolated Context. A fake in-memory DataStore returned current value 37 and threw an IOException containing a synthetic marker from updateData. The repository returned 37, retained the legacy value for retry, and emitted one fixed fallback diagnostic to the configured private file and process Logcat. Assertions confirmed the synthetic failure detail was absent from both destinations. Test cleanup deleted the isolated preferences file and removed the master-key alias only if the test had created it.

Exact command, run separately per cohort:

    ANDROID_SERIAL=<serial> .\gradlew.bat :feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.repository.Fido2SettingsMigrationWriteFailureT122DeviceTest' --console=plain --no-daemon

| Cohort | Result | JUnit XML SHA-256 | Sanitized configured-output excerpt SHA-256 | Device facts SHA-256 |
|---|---|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed; zero failures/errors/skips | 7DAF50849E3C88D47AE4863753014ED0C655B7917ED19E45818EE27A92D21FE9 | D7AA15D5C824D11D715CF92B6F356BB3CA27319453004B83EA102FA3D2D97D52 | E8A17CA386ADDBC9BB365207F8BA38AF16ADDD1A57FBAB75BA5201B4E959FBEA |
| API 35 AOSP Android ATD x86_64 emulator | 1/1 passed; zero failures/errors/skips | 2B5FB424C33E5787451CA9F0D9AFADB6ABDEF6110C86CA95318A2086EA19EFF9 | 36629BB97ACE64E7FD9F048BBB9AFC46278458603A2A3820A8756660E2BB34BA | A481A023C7851ED8C66A43B9FD13C625620232BFD6A318BD0D6554052925C9E0 |

## Scope limits

This covers only an IOException from DataStore updateData during legacy count migration and the configured debug/test private and Logcat writers on these two cohorts. It does not cover release routing, legacy key-removal failure, other migration exception types, crash-file rotation/fallback, other OEMs or provider/native retention. No product source changed. T122 remains open.

Supporting artifacts are in candidate-3b-t122-fido2-migration-write-failure-api29-api35-20261123. The temporary test source was removed from the product source tree after the runs.