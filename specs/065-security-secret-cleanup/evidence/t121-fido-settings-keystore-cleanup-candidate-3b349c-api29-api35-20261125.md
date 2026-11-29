# T121 FIDO settings fixture Keystore cleanup — candidate 3b — API 29/API 35

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Classification: `CLS-KEY-006` (Android KeyStore alias and availability metadata).
- Inventory usage: `U-SEC065-FIDO-018-SETTINGS-KEY-TEST`.
- The source-inventory row retains historical assessment metadata. This report is new candidate-bound fixture evidence; it does not rewrite the inventory row or transfer the earlier 2026-11-16 dirty-worktree run.

## Exact candidate run

The frozen candidate test source hash is `65e599dfa0cfc3a76e9c734e1cc6c5da5b3b1eacce1ec7e1a667116242387623`. The test APK identity and hash are in `candidate-3b-t121-fido-settings-keystore-api29-api35-20261125/candidate-build-facts.txt`.

The exact class was invoked from the assembled candidate APK with `adb shell am instrument -w -e class com.chimali.fido2.data.repository.Fido2SettingsRepositoryTest com.chimali.fido2.test/androidx.test.runner.AndroidJUnitRunner`. It passed 6/6 on physical Xiaomi Mi A2/Android 10/API 29 and 6/6 on the AOSP Android 15/API 35 emulator. Serial-sanitized runner results are retained in `candidate-3b-t121-fido-settings-keystore-api29-api35-20261125/instrumentation-results-sanitized.txt`.

## Candidate assertions and scope

Each test uses a UUID-isolated instrumentation-package `EncryptedSharedPreferences`/DataStore fixture. Fixture teardown clears the isolated preferences and DataStore file, loads AndroidKeyStore, deletes the synthetic AndroidX master-key alias when present, and asserts that alias is absent. All six test methods passed on both cohorts, so the teardown assertion ran on each completed case.

The Android test package `com.chimali.fido2.test` was absent before installation, uninstalled successfully on both cohorts after the run, and was absent afterward. Production `com.chimali` remained installed. No production app data or production Keystore alias was inspected, changed or deleted.

## Limits

This establishes cleanup for the test package’s synthetic AndroidX alias only. It is not evidence that the production datastore alias `chimali_datastore_key` is deleted, that production keys have a deletion policy, or that Android Keystore/provider/native copies or heap roots are erased. The test covers its fixture setup/teardown cases, not T121’s entire classification or owner-outcome scope. Independent semantic review remains pending; T121 remains open.