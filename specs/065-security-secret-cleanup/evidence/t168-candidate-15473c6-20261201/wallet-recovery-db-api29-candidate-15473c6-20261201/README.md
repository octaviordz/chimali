# Candidate-bound Android wallet recovery and encrypted database lifecycle

**Date:** 2026-12-01  
**Candidate commit:** `15473c612ff89c472805f945170854afad6d0bc3`  
**Candidate tree:** `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`  
**Checkout:** clean detached candidate checkout at `D:\temp\t168-c15473-datastore-20261201`; no source edits.  
**Device:** physical Xiaomi Mi A2 (`2ac6876`), Android 10 / API 29, fingerprint `xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys`.

## Run and result

Command:

```powershell
$env:ANDROID_SERIAL='2ac6876'
.\gradlew.bat --no-configuration-cache :feature:fido2:connectedAndroidDeviceTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.crypto.LocalProfileLifecycleTest' --console=plain
```

Gradle exited `0` (`BUILD SUCCESSFUL in 1m 40s`). The candidate-bound `LocalProfileLifecycleTest` XML reports **7 tests, 0 failures, 0 errors, 0 skipped**. It includes `emptyEncryptedRecoveryStoreInitializesAndReconstructsTheSameWalletAndDatabase`, which starts with a fresh UUID-named recovery store, obtains a generated test wallet through `WalletMasterSeedProvider`, verifies that the persisted recovery field is nonempty and does not contain a plaintext BIP39 phrase, confirms the Android Keystore wrapping alias exists, creates and reopens an encrypted SQLite3MC database, clears the provider session, and verifies recovery reproduces the same root. The suite also covers provider-owner lifecycle, wallet replacement fencing, memory-trim fencing, Android signing providers, projection rollback, and synchronous derivation fencing.

The test source and production inputs are from the exact candidate. Their SHA-256 values are recorded below. The instrumentation APK was built from the same clean checkout; it is not retained (163,188,940 bytes), only its digest is recorded.

## Synthetic data and cleanup

Each test uses a generated UUID for `hdk-device-tests/<uuid>/user-preferences.pb` and, for the database case, `hdk-device-<uuid>.db`. The `finally` blocks clear provider sessions, zero mutable root/signing buffers, close the SQL driver, delete the test database, and recursively remove the UUID-specific recovery directory. No real wallet phrase, credential, or vault data was supplied. After the run, the test APK package was not present in the device package listing. The app package `com.chimali` and diagnostic packages remained installed; I did not clear app data or remove packages.

The test asserts that Android Keystore alias `chimali_datastore_key` exists and does not delete it. Its pre-run presence was not recorded; it may be a shared production alias, so it was deliberately left untouched. This run therefore does not assert device state was restored byte-for-byte.

## Evidence limits

This is one physical API 29 device run of the debuggable Android device-test variant. It supports review of Android recovery-store, wallet-provider and encrypted-database behavior for these exercised synthetic cases. It does **not** establish Java-heap absence, erasure of DataStore/Okio/JCA/Keystore/native/provider/database copies, physical media erasure, locked/sleep/OEM behavior, other API levels, production signing/R8 behavior, or coverage of all 347 inventoried owners. It does not change any independent reviewer disposition; the original candidate disposition remains **Do not approve** with 343 unresolved rows.

## Source and result hashes

| Artifact | SHA-256 |
|---|---|
| `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/LocalProfileLifecycleTest.kt` | `CD1D41899BF83E34283C9B4238E4EE69B1CB89CAC0BF5B3DCECE38D8E0533B28` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProvider.kt` | `987EE0BAA4FF9D2ADE6285DD6E4152507BAE1835EE55E0E3221FD72D4434F57E` |
| `core/common/src/androidMain/kotlin/com/chimali/core/common/datastore/EncryptionWrapper.kt` | `992D82738640A6B7090664C90DC99A9231318E0B604A487E4BF487C013B923FB` |
| `core/common/src/commonMain/kotlin/com/chimali/core/common/datastore/UserPreferencesSerializer.kt` | `AA0299D90A255FB015C55AE60B7ED9FB839CA772A3FD39E27F7E0F610C930449` |
| `core/common/src/commonMain/kotlin/com/chimali/core/common/datastore/UserPreferencesDataStore.kt` | `478CB2114E92B0AFBB52E8FBCA1E3A007CBF800D1B7297EB2D3A517521DF1764` |
| `core/database/src/main/java/com/chimali/core/database/EncryptedDriverFactory.kt` | `9FA562C3A46AF21C4A382958024C3147C213D0E4F535E7D9F6448A2C38A7BF93` |
| `TEST-Mi-A2-API29.xml` | `9A44B26C9D72CA6176FF0E9FBA5715C264EBE3E1EC1C222879492792A1760BA1` |
| `test-result-exit-code.txt` | `5FECEB66FFC86F38D952786C6D696C79C2DBC239DD4E91B46729D73A27FB57E9` |
| Built `fido2-androidTest.apk` (not retained) | `65D34725F41C8C289E75FECDD3FE6FC2EF28043E101BB055E1B11D5E0AA3C950` |