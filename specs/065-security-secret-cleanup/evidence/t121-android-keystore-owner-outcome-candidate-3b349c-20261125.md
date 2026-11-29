# T121 Android Keystore owner outcome — candidate 3b — API 29/API 35

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Classification: `CLS-KEY-006` (Android KeyStore alias and availability metadata).
- Production owner: `U-KEY-DATASTORE-WRAPPER-OWNER-001`; device assertion owner: `U-KEY-DATASTORE-WRAPPER-DEVICE-TEST-001`; related host assertion owner: `U-KEY-DATASTORE-WRAPPER-HOST-TEST-001`.
- Current source-inventory revision metadata remains historical for the production owner/device test rows. This report establishes candidate path/test identity and a new candidate-bound runtime observation; it does not rewrite the source inventory or transfer older run results.

## Candidate path and test identity

`EncryptionWrapper.kt` and its `EncryptionWrapperTest.kt` are the exact candidate 3b sources (SHA-256 `992d82738640a6b7090664c90dc99a9231318e0b604a487e4bf487c013b923fb` and `5926b464c542b7fbc05c329194144518a3e32e3f96f02909906cb25edfdf3318`, respectively). Candidate test APK SHA-256 and cohort details are retained in `candidate-3b-t121-key006-api29-api35-20261125/build-device-facts.txt`.

Successful command: `:core:common:connectedAndroidDeviceTest --console=plain --no-daemon`. The module contains one Android device-test class; Gradle ran it on both connected cohorts. The serial-redacted test report is `candidate-3b-t121-key006-api29-api35-20261125/device-test-report-sanitized.html`.

## Observed owner outcomes

The named test passed 1/1 on physical Xiaomi Mi A2/API 29 and 1/1 on AOSP API 35 emulator. It constructs `EncryptionWrapper`, encrypts a synthetic byte fixture, asserts the consumed plaintext array is zeroed, decrypts the returned envelope, and asserts the decrypted bytes equal the copied fixture. A `finally` block clears the test's copied plaintext and returned arrays. The Keystore alias is exercised in the test app package `com.chimali.core.common.test`; after the run that package was absent on both devices, while production package `com.chimali` remained installed. The test does not inspect the production app's alias.

Candidate host evidence complements this integration run: `EncryptionWrapperOwnershipTest` has four host cases for successful encryption/decryption, consumed-input cleanup on cipher/key-setup failures, and cleanup of copied IV/ciphertext buffers on successful and authentication-failure decryption. Its candidate XML records 4/4 passing. The candidate `Fido2ExceptionPrivacyTest` also checks that a synthetic alias passed to `KeyNotFound` does not enter the fixed exception message (1/1 host case).

## Limits and exact remaining outcomes

| Outcome / owner | Finding |
|---|---|
| Production Keystore encrypt/decrypt success | Positively exercised on API 29 and API 35 with synthetic input; consumed plaintext is zeroed and round-trip result matches. |
| App-owned buffers on injected setup/authentication failure | Candidate host helper cases pass, but the Android Keystore device test covers success only; actual provider/cipher failures remain UnVerified. |
| Fixed alias and sanitized exception | Source uses fixed alias `chimali_datastore_key`; `KeyNotFound` ignores its alias argument in the message. Candidate host exception assertion passes. |
| Provider/JCA internals, heap and retention | Android Keystore/JCA key objects and internal copies were not inspected; no heap assertion or provider erasure claim is made. The production alias/key lifetime and deletion policy remain open. |
| Test fixture aliases | `Fido2SettingsRepositoryTest` teardown evidence comes from a pre-freeze dirty-worktree run and is not promoted to candidate 3b here. Its test-package master-key alias cleanup is not evidence about the production datastore alias. |

This is a bounded implementation-side outcome map, not independent review and not a complete `CLS-KEY-006` disposition. It leaves the provider/native, heap, key-lifetime and historical inventory rows open; T121 remains unchecked. No tracked source or test was changed.