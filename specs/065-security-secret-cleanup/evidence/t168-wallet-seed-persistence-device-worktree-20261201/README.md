# T168 Wallet Seed Persistence Device Run — Modified Worktree

**Date:** 2026-12-01  
**Device:** Physical Xiaomi Mi A2, Android 10 / API 29, ADB serial `2ac6876`  
**Command:** `:feature:fido2:connectedAndroidDeviceTest -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.crypto.LocalProfileLifecycleTest` with `ANDROID_SERIAL=2ac6876`  
**Scope:** Synthetic on-device lifecycle tests from the modified worktree. This is not candidate-bound evidence.

## Result

The complete `LocalProfileLifecycleTest` class passed: 7 tests, 0 failures, 0 errors, 0 skipped. The retained XML is `local-profile-lifecycle-test-mi-a2-api29.xml`.

The test `emptyEncryptedRecoveryStoreInitializesAndReconstructsTheSameWalletAndDatabase` uses the production `WalletMasterSeedProvider` and `EncryptionWrapper`; it verifies a fresh recovery store is empty, seed initialization persists a nonempty value without BIP39 phrase spaces, an Android Keystore wrapping key exists, and the same wallet/database state is reconstructed. The class also covers replacement, ownership fencing, and memory-trim lifecycle behavior using test data.

## Exact inputs

- Base HEAD: commit `0fef38a219f01d17fe438899b45caf523c5b033f`, tree `eef13cad10e47524ed318f00be5c1036ead71a09`.
- The serializer under test is modified in this worktree; source SHA-256: `aa0299d90a255fb015c55ae60b7ed9fb839ca772a3fd39e27f7e0f610c930449`.
- Test source SHA-256: `cd1d41899bf83e34283c9b4238e4ee69b1cb89cac0bf5b3dcece38d8e0533b28`.
- Android device-test APK SHA-256: `5da1b9b2b5dd335ca4a140561e7dc032e439ae1844a5d7dcac41e0cea2463aba`.
- Result XML SHA-256: `21a3e0e54839475d6ce3ac0208076038bb9b8631fa307d857fefdc36e8d3b64f`.

## Limits

This provides one synthetic physical-device observation of the provider-managed persistence path. It does not prove that every `UserPreferences` writer stores ciphertext, that arbitrary plaintext values are rejected by the generic serializer, or that device backups, filesystem blocks, immutable strings, other Android/OEM versions, iOS, heap/provider/native buffers, production signing/R8, or release behavior are secure. The test uses a debuggable Android device-test build. No app package remained installed after the Gradle run. Candidate `0fef38a` and its prior reviewer response are unchanged; a refreshed candidate and independent reassessment are still required.
