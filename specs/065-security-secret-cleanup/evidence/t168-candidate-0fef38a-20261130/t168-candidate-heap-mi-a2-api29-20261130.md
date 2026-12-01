# T168 Candidate Mi A2 Heap Observations — `0fef38a`

**Candidate:** `0fef38a219f01d17fe438899b45caf523c5b033f` / tree `eef13cad10e47524ed318f00be5c1036ead71a09`  
**Device:** Xiaomi Mi A2, Android 10 / API 29, serial `2ac6876`  
**Build:** isolated `heapAudit` debug-enabled variant; not production signing or production R8  
**Raw artifacts:** `D:\SEC065-heap-t168-0fef38a` (outside repository; ACL inheritance disabled, 58 directory/file entries verified to allow only current operator and SYSTEM)  
**Raw SHA-256 manifest:** `candidate-0fef38a-raw-hprof-SHA256SUMS.txt` in the restricted folder; all 16 HPROFs matched their manifest digest. Manifest SHA-256: `293df3a5a4b03666f477bf57992c2ebab17160f71d4ff5a8f0ab7c4ca6700303`.

## Candidate-bound instrumentation

Each named `LeakCanaryMnemonicOwnerTest` method ran once on the physical device and reported `OK (1 test)`. The captures include baseline and terminal checkpoints; mnemonic adds derivation, and the vault and passkey cases include active and disposed checkpoints.

| Run | Synthetic markers | Baseline | Active / derivation | Disposed | Terminal |
|---|---:|---:|---|---|---|
| `t168-mia2-vault-detail-retry1-0fef38a` | 7 | 0 rooted | 7/7 rooted | 0 rooted | 0 rooted |
| `t168-mia2-vault-password-card-0fef38a` | 21 | 0 rooted | 21/21 rooted | 0 rooted | 0 rooted |
| `t168-mia2-passkey-identity-0fef38a` | 5 | 0 rooted | 5/5 rooted | n/a | 0 rooted |
| `t168-mia2-mnemonic-0fef38a` | 4 | 0 rooted | active: 3 rooted, derivation: 0 rooted | 1 rooted | 1 rooted |

The exact synthetic positive control remained rooted in every dump, showing the inspector could detect a live expected marker. The disposed and terminal vault/password/card/passkey results had no rooted matches for their expected markers. Unrooted marker matches may remain in heap bytes; they do not prove zeroization or physical erasure.

## Unresolved provider retention

The mnemonic test did **not** demonstrate complete cleanup. One expected synthetic marker remained rooted in both disposed and terminal dumps through `sun.misc.Cleaner` → Android `KeyStore$OperationPromise` → `CompletableFuture` → `OperationResult.output` (`byte[]`). Candidate source trace: `WalletMasterSeedProvider.encryptMnemonic` (`feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProvider.kt:321-336`) clears the UTF-8 plaintext array, encoder backing array, and ciphertext array in `finally`. `EncryptionWrapper.encryptUsing` and `encryptWithCipher` (`core/common/src/androidMain/kotlin/com/chimali/core/common/datastore/EncryptionWrapper.kt:18-49`) also clear the caller plaintext, IV, and `Cipher.doFinal` output. The rooted heap path is outside those app-owned arrays, through the Android KeyStore operation result. This is a provider/runtime-bound retention; the exact correspondence to app input and its reclamation lifetime remain unresolved. Do not characterize it as a product-owned leak or as erased. The active mnemonic also had expected ViewModel/UI-owner reachability. The independent reviewer should inspect the restricted dumps and assess the provider path.

## Limits

These tests exercise isolated synthetic heap-audit owners, not every production UI/database/IME/provider path. They do not establish cleanup for API 28, API 33+, other OEMs, locked/sleep states, release signing/R8, SQLite/SQLCipher persistence, native allocations, or remote key storage. The raw dumps and marker dictionaries remain restricted; only this sanitized observation summary belongs in source control.

## Tool/build identity

- Heap capture harness source SHA-256: `534e1a4f73c0555e63a548415fa5ab3f0ec6fb8c39445285fb1a81cf2515abc2`
- Marker inspector source SHA-256: `d5f4ba6dc3b1798a3d1b9345cfc1ede50de23c4b0301d98266c36d896ab10036`
- `heapAudit` target APK SHA-256: `4f31efb03b549cffe21edacf55405a958508d3a66d2c40424fcc933ebb788d1d`
- `heapAudit` test APK SHA-256: `b9a856ae968af0b017d10ed87ab9f79769da7b775747e3c9b226f600ea9032cd`


