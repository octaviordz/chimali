# T168 Independent Security Review Findings — Candidate `3e971cb2`

## 1. Preference Ciphertext Storage & Migration (`U-PREF-MODEL-001`, `U-PREF-PROTO-SEED-001`, `U-WALLET-MASTER-SEED-PROVIDER-OWNER-001`)

- **`UserPreferences.kt` (`U-PREF-MODEL-001` -> `Accepted with limitations`):**
  - Adds `@ProtoNumber(11) val encryptedWalletSeedCiphertext: ByteArray = byteArrayOf()` with array-safe `equals`/`hashCode` (`contentEquals`/`contentHashCode`) and `<redacted>` `toString()`.
  - `UserPreferencesSerializerTest` (`10/10` in `457aa80b`) verifies serialization compatibility and redaction. `WalletRecoveryPreferenceMigrationTest.legacyBase64RecoveryPayloadMigratesToMutableBytesAndClearsString` passed `1/1` on API 35 ATD (`457aa80b`, report SHA-256 `b8ab8b6203a95e74bd77115712529dc180c534f864806b3eee119c01be49a5fb`) and `1/1` on physical Mi A2 / API 29 (`supplemental-api29-migration/TEST-Mi A2 - 10.xml`).
  - **Limits:** DataStore retains `ByteArray` snapshot copies until overwritten/GC'd; legacy field 3 exists transiently as an immutable `String` when migrating existing persisted data; physical-media/WAL/heap erasure and production R8/signing remain unverified.
- **`WalletMasterSeedProvider.kt` (`U-WALLET-MASTER-SEED-PROVIDER-OWNER-001` -> `Accepted with limitations`):**
  - `encryptMnemonic` now returns `ByteArray` directly without Base64-`String` encoding; `readEncryptedMnemonicCiphertext()` performs one-time Base64 decode/migration to field 11, clears `encryptedWalletSeed = ""`, and zeroes temporary `decoded` / `encrypted` / `plaintext` / `encoded` arrays in `finally`. Covered by `WalletMasterSeedProviderTest` (`21/21`), API 35 & API 29 migration (`1/1` each), and the `Mnemonic/activity disposal` heap cohort (`13/3 -> 12/0 -> 10/0`).
- **`user_preferences.proto` (`U-PREF-PROTO-SEED-001` -> `Unresolved`):**
  - Defines `bytes encrypted_wallet_seed_ciphertext = 11` and marks field 3 migration-only, but `.proto` remains unwired in the checked-in Gradle build and storage/WAL/heap erasure are unverified.

## 2. Other `ChangedSinceReview` & `c9a3b40` Focused Rows

- **Retained `Accepted with limitations`:** `U-CTAP-ASSERTION-CREDENTIAL-ID-RESPONSE-001`, `U-CTAP-GETASSERTION-BASE64-TEMP-001`, `U-CTAP-GETASSERTION-LOG-001` (`Ctap2GetAssertionHandlerTest` `20/20`), `U-FIDO-AUTH-SUCCESS-OWNER-001`, `U-FIDO-LOCAL-PROFILE-DB-TEST-001`, `U-VAULT-LIST-RENDERING-TEST-001`, `U-WALLET-TRIM-CALLBACK-TEST-001` (`WalletSessionMemoryPressureTest` `3/3`), `U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001`, `U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001`, `U-CORE-DOMAIN-SNAPSHOT-REPOSITORY-CONTRACT-001`.
- **Upgraded (`Unresolved` -> `Accepted with limitations`):**
  - `U-APP-SESSION-TRIM-001`: callback delivery and owner fencing verified via `WalletSessionMemoryPressureTest` (`3/3`) and `LocalProfileLifecycleTest` (separating callback delivery from byte-level/OS secret erasure).
  - `U-CRYPTO-AES-GCM-API-001` (`AesGcmEncryptedMetadataServiceTest` `16/16`) and `U-CRYPTO-HMAC-API-001` (`HmacMetadataLookupTokenServiceTest` `5/5`): bounded synthetic JVM host interface scope.
- **Retained `Unresolved`:** `U-FIDO-ASSERTION-OBJECT-001`, `U-FIDO-AUTH-PROMPT-STATE-OWNER-001` (no new exact-candidate device/heap evidence resolving prior gaps).

## 3. Exact-`3e971cb` Heap Cohort Supplement (40 HPROFs, API 29 & API 35)

- **Harness rows upgraded (`Unresolved` -> `Accepted with limitations`):** `U-APP-HEAP-AUDIT-APPLICATION-001`, `U-APP-HEAP-AUDIT-MANIFEST-001`, `U-APP-HEAP-AUDIT-VARIANT-001` (10/10 `heapAudit` runs exited 0 across Mi A2 API 29 and ATD API 35; isolated debuggable test-harness scope only).
- **Cohort rows updated within `Accepted with limitations`:** `U-APP-MNEMONIC-LEAK-TEST-001`, `U-SEC-MNEMONIC-ERASABLE-OWNER-001`, `U-SEED-DERIVE-001`, `U-WALLET-MASTER-SEED-PROVIDER-OWNER-001`, `U-CORE-PASSKEY-CREDENTIAL-MODEL-OWNER-001`, `U-VAULT-LIST-STATE-OWNER-001`, `U-VAULT-ITEM-MUTABLE-OWNER-001`, `U-VAULT-PASSWORD-PAYLOAD-COPY-001`, `U-VAULT-CREDIT-CARD-PAYLOAD-COPY-001`, `U-VAULT-SECURE-NOTE-PAYLOAD-COPY-001`, `U-VAULT-SENSITIVE-PAYLOAD-CONTRACT-001` (0 strongly rooted target matches at terminal, `3/2` positive control rooted; unrooted matches of unknown origin and 5 canonical `androidTest` skips preserved).

## 4. Removed Legacy Passkey Paths (6 Rows)

- All 6 rows in `removed-row-response-completed.csv` (`Accept carry-forward`, `Accepted with limitations`) remain removed in `3e971cb` (`MissingBoth` for the 3 overlapping main rows), with active passkey handling remaining in `feature/fido2`.
