# T168 FIDO Ceremony Device Worktree Validation — 2026-12-01

## Scope

This is a modified-worktree device run, not candidate-bound evidence for commit 0fef38a. The physical device was the Xiaomi Mi A2 running Android 10 / API 29. The test source SHA-256 was f3dc398dde13aedb567228ca4c0dbde66467b593c590e75049d589f485ce49e6.

Command: .\gradlew.bat :feature:fido2:connectedAndroidDeviceTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.crypto.CredentialPersistenceCeremonyTest'

The two instrumentation methods passed with zero failures or errors:

- persistentCeremoniesRecoverForEverySupportedSignatureAlgorithm
- p256RegistrationAndAssertionRecoverFromEncryptedEventAndProjectionStores

The first method performs synthetic registration and assertion ceremonies for ES256, EdDSA, and ML-DSA-65, recreates/reloads the persisted repository state, and verifies signatures against the registered public keys. The tests use EncryptionWrapper backed by AndroidKeyStore for synthetic seed-recovery storage. Test challenges, database names, and recovery paths are synthetic and unique per invocation; finally blocks clear the provider session, close the database driver, delete the test database and recovery directory, and clear captured byte arrays.

The connected test report is feature/fido2/build/outputs/androidTest-results/connected/androidMain/TEST-Mi A2 - 10.xml, SHA-256 4fd319a7a6c6f51ffb6c0e1dab5fc5a32a57803c13f61c5e8fd80bcf3d20ad82.

## Limits

This run exercises application-level registration/assertion signing and AndroidKeyStore-backed seed recovery on one API 29 device. It does not exercise the raw CTAP2/BLE or HID transport, a peer requesting hmac-secret, production signing/R8, other API/OEM behavior, or heap/provider erasure. It cannot disposition the exact 0fef38a candidate because it ran from the modified worktree. Repeat the relevant test after freezing a refreshed candidate before treating it as candidate-bound review evidence.
