# Candidate `f7c404d` Physical API 29 Instrumentation Follow-Up

- **Candidate commit/tree:** `f7c404d2823d54c2d300046e2707d1c52d7d87f6` / `2be8a74e4a7dbdae4968900ff8869a16e7154842`.
- **Run date:** 2026-12-01 (America/Mexico_City; device report timestamp is UTC).
- **Device:** Xiaomi Mi A2, Android 10 / API 29, build fingerprint `xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys`, ADB serial `2ac6876`.
- **Source binding:** `LocalProfileLifecycleTest.kt` blob `8f1d9d08a97e22d4917b4d2352226aebd55b07b0`; `LeakCanaryMnemonicOwnerTest.kt` blob `b062755953dd4a4b1930596fe3970c1f7d64daf5` at the candidate commit.

## App instrumentation

Command executed from the exact candidate checkout:

```powershell
.\gradlew.bat -I C:\TEMP\chimali-build-output-routing-f7c404d-20261201.init.gradle :app:connectedAndroidTest -PchimaliTestBuildType=shrunkDebug --no-configuration-cache
```

The retained Gradle XML reports 22 cases, 0 failures, 0 errors and 4 skips across 10 classes. The four skips are heap-owner cases guarded to run only in the `heapAudit` variant. The other 18 cases passed. The app APK SHA-256 is `bf26c75f0c6dec61dc0245c7098a98613bbeee00b5d2493daa42051b5634eece`; the test APK SHA-256 is `94a6673e7a1a1eda81b1c3f745070be588c166752559d39db69169a0d8fe19dc`. The app XML digest is in this addendum's `SHA256SUMS.txt`.

The `shrunkDebug` build is a debuggable test variant; it is not ordinary production R8 behavior or production signing evidence. It does not verify process-death cleanup or native/provider/storage erasure.

## FIDO local profile instrumentation

Command executed on the same physical device:

```powershell
.\gradlew.bat -I C:\TEMP\chimali-build-output-routing-f7c404d-20261201.init.gradle :feature:fido2:connectedAndroidDeviceTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.crypto.LocalProfileLifecycleTest' --no-configuration-cache
```

`LocalProfileLifecycleTest` passed 7/7 with 0 failures, errors or skips. It exercised Android Keystore-backed `EncryptionWrapper`, encrypted recovery DataStore, wallet owner lifecycle, and SQLite3MC creation/reopen/reconstruction using synthetic fixtures. This is a single-device debug/instrumentation observation, not proof of persistent-media or provider erasure.

The test checks for the shared alias `chimali_datastore_key`; pre-run alias state was not recorded, and the test does not remove the alias. It is therefore unknown whether the test created or reused it. No alias deletion was attempted because that name is shared with the application. Treat any remaining alias and target app state as unverified. The test instrumentation package was absent from the subsequent package listing; production and older diagnostic packages remained installed.

## Retained raw reports and scope

`app-shrunkDebug-mi-a2-api29.xml` and `fido2-local-profile-mi-a2-api29.xml` are the original Gradle XML reports from this run. Their hashes are recorded locally in `SHA256SUMS.txt`. The raw reports contain only synthetic test names/results and framework skip details. These results add API 29 physical-device execution evidence; they do not change any independent reviewer disposition, close any reviewer row by themselves, or close T168.
