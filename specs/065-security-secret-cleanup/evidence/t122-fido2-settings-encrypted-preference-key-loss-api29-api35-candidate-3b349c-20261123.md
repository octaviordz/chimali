# T122 FIDO2 encrypted-preference key loss — 2026-11-23

- Candidate product revision: `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Product source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2SettingsRepositoryImpl.kt`, SHA-256 `fb2672c1a31d3c980fecb2e049f4c9a279d8210fcdf5273d7487ba5da25bfbe7`; unchanged from the frozen candidate.
- Probe source: `candidate-3b-t122-fido2-encrypted-preference-key-loss-api29-api35-20261123/probe-source.kt`, SHA-256 `03258C7CA90A1AAE1B80F5FCFE6AD38A49C34AE3D2EA1A37471284C599DD7B4C`. Temporary instrumentation source was used only to run the probe and is not product code.
- Isolation: the run used unique test application ID `com.chimali.t122fido2keyloss20261123`, absent before execution. It created a synthetic encrypted preference containing integer value 42 and marker key `SEC065_T122_KEY_LOSS_DETAIL_20261123`, deleted only that package's newly created AndroidKeyStore master-key alias, recreated the alias, and directly attempted to open the old encrypted preference file.
- Provider observation: reopening surfaced Tink `InvalidProtocolBufferException` (`IOException`). The revised test asserts this exact exception type. The direct provider failure was then followed by the repository path, which returned the current synthetic DataStore value 37 and emitted the fixed legacy-read fallback diagnostic.
- Cohorts: physical Xiaomi Mi A2 / Android 10 / API 29 and AOSP Android Test Device emulator / Android 15 / API 35. Both corrected runs passed 1/1.
- Privacy assertions: the fixed fallback diagnostic appeared in the configured private log and process-filtered Logcat exactly once; the marker stored in the encrypted preference was absent from both. Raw Logcat was not retained because its generated path exceeded the Windows shell reader limit; assertions executed in each test passed.
- Cleanup: the preference file and test-created alias were removed in `finally`; AndroidKeyStore aliases were checked against the pre-test set. Gradle removed the isolated test package, and package-list checks found no matching package on either cohort.
- APK: device-test APK SHA-256 `3AE4D7E4D0B338D4D8C97603D70B99EA810EFB58A478FBBE7398B744ACC28738`.
- Limits: this is a synthetic key-loss/read-fallback case through debug/test configured outputs. It does not establish release routing, log rotation/fallback, other provider failures, or other OEM behavior. The source-to-evidence reconciliation for T122 remains incomplete; T122 stays unchecked.

See retained JUnit XML, probe source, assertion summaries, and device facts in `evidence/candidate-3b-t122-fido2-encrypted-preference-key-loss-api29-api35-20261123/`.
