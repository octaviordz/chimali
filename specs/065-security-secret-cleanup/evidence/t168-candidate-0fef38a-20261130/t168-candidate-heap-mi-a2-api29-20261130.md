# T168 Candidate Mi A2 Heap Observations — `0fef38a` (Corrected Analysis)

> **Correction added 2026-12-01:** The original analysis below treated `java.lang.ref.Reference.referent` as a strong edge and reported a mnemonic provider-retention path. That was an analyzer false positive; the provider-retention interpretation is withdrawn. All 16 HPROFs were reanalyzed with a reference-aware inspector. The corrected results and method are recorded in [`t168-candidate-0fef38a-reference-aware-heap-correction-20261201.md`](t168-candidate-0fef38a-reference-aware-heap-correction-20261201.md). The original output files remain preserved in the restricted directory.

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
| `t168-mia2-mnemonic-0fef38a` | 4 | 0 rooted | active: 3 rooted, derivation: 0 rooted | 0 rooted | 0 rooted |

The exact synthetic positive control remained rooted in every dump, showing the inspector could detect a live expected marker. The disposed and terminal vault/password/card/passkey results had no rooted matches for their expected markers. Unrooted marker matches may remain in heap bytes; they do not prove zeroization or physical erasure.

## Superseded preliminary provider-retention interpretation

The preliminary analyzer reported one marker rooted in disposed and terminal dumps through `sun.misc.Cleaner` → Android `KeyStore$OperationPromise` → `CompletableFuture` → `OperationResult.output` (`byte[]`). Reference-aware reanalysis showed that this path traversed `java.lang.ref.Reference.referent`, which is not a strong edge. The corrected analysis found 0/4 rooted marker slots in both disposed and terminal captures. The provider/runtime-retention conclusion above is withdrawn. Unrooted matches remain of unknown origin/lifetime; this result does not prove zeroization, provider/native erasure, or physical erasure. See the correction addendum for the corrected analyzer hash and integrity manifest.

## Limits

These tests exercise isolated synthetic heap-audit owners, not every production UI/database/IME/provider path. They do not establish cleanup for API 28, API 33+, other OEMs, locked/sleep states, release signing/R8, SQLite/SQLCipher persistence, native allocations, or remote key storage. The raw dumps and marker dictionaries remain restricted; only this sanitized observation summary belongs in source control.

## Tool/build identity

- Heap capture harness source SHA-256: `534e1a4f73c0555e63a548415fa5ab3f0ec6fb8c39445285fb1a81cf2515abc2`
- Marker inspector source SHA-256: `d5f4ba6dc3b1798a3d1b9345cfc1ede50de23c4b0301d98266c36d896ab10036`
- Reference-aware reanalysis inspector SHA-256: `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22`
- `heapAudit` target APK SHA-256: `4f31efb03b549cffe21edacf55405a958508d3a66d2c40424fcc933ebb788d1d`
- `heapAudit` test APK SHA-256: `b9a856ae968af0b017d10ed87ab9f79769da7b775747e3c9b226f600ea9032cd`


