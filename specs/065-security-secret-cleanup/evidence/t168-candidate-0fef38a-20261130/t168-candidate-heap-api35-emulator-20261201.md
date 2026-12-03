# T168 Candidate API 35 Heap Observations — `0fef38a` (Corrected Analysis)

> **Correction added 2026-12-01:** The original analysis treated `java.lang.ref.Reference.referent` as a strong edge and reported a passkey marker rooted through Cleaner/ICU. That was an analyzer false positive; the rooted passkey interpretation is withdrawn. All 16 HPROFs were reanalyzed with a reference-aware inspector. Corrected results and method are in [`t168-candidate-0fef38a-api35-reference-aware-heap-correction-20261201.md`](t168-candidate-0fef38a-api35-reference-aware-heap-correction-20261201.md); original output is preserved in the restricted directory.

**Candidate:** commit `0fef38a219f01d17fe438899b45caf523c5b033f` / tree `eef13cad10e47524ed318f00be5c1036ead71a09`
**Device:** Android Test Device emulator, x86_64, API 35, serial `emulator-5554`
**Build:** isolated `heapAudit` debug-enabled variant; not production signing or production R8
**Raw artifacts:** `D:\SEC065-heap-t168-api35-0fef38a` (outside the repository)
**Raw HPROF manifest:** `candidate-0fef38a-api35-raw-hprof-SHA256SUMS.txt`, SHA-256 `315854b38be3e4cf8de198ef853e06350130597e9fbabfd9304deca45649be14`; all 16 listed HPROFs matched.
**Access check:** 54 files/directories recursively inspected; no ACL identity outside the current operator and SYSTEM. The raw capture directory and its child inspection directory have protected ACLs.

## Candidate-bound instrumentation

All four named `LeakCanaryMnemonicOwnerTest` methods ran on `emulator-5554` and reported `OK (1 test)`. Sixteen HPROFs were inspected: baseline, active, disposed, and terminal for vault detail and password/card; baseline, active, and terminal for passkey identity; and baseline, derivation, active, disposed, and terminal for mnemonic lifecycle.

| Synthetic cohort | Baseline | Active / derivation | Disposed | Terminal |
|---|---:|---:|---:|---:|
| Vault note and stored item (7 markers) | 0 rooted | 7/7 rooted | 0 rooted | 0 rooted |
| Vault password and card (21 markers) | 0 rooted | 21/21 rooted | 0 rooted | 0 rooted |
| Passkey credential identity (5 markers) | 0 rooted | 5/5 rooted | n/a | 0 rooted |
| Mnemonic lifecycle (4 markers) | 0 rooted | active: 3 markers rooted; derivation: 0 rooted | 0 rooted | 0 rooted |

The exact synthetic positive control remained rooted in every dump (two matching heap objects), exercising the inspector’s positive detection path. In disposed and terminal captures, exact marker bytes still had unrooted heap matches for some cohorts. Unrooted matches do not establish zeroization or physical erasure.

## Superseded preliminary passkey-retention interpretation

The preliminary analyzer reported two rooted `char[]` matches in the passkey terminal HPROF through `sun.misc.Cleaner` and `CharsetEncoderICU.allocatedInput`. That path traversed `java.lang.ref.Reference.referent` and was not a strong root path. Reference-aware reanalysis found 0/5 target marker slots strongly reachable at terminal. The earlier rooted-passkey interpretation is withdrawn. Unknown-origin unrooted matches remain and do not establish erasure.

## Mnemonic and platform comparison

Three expected mnemonic markers were rooted during the active UI/session checkpoint: the ViewModel mnemonic words and cached provider/derived key material. The derivation checkpoint had no rooted expected markers; disposed and terminal checkpoints also had no rooted expected marker. Reference-aware reanalysis of the earlier API 29 Mi A2 capture likewise found 0/4 mnemonic slots strongly reachable at disposal and terminal; its initial KeyStore Cleaner/provider-retention interpretation was also withdrawn. These corrected observations do not establish provider erasure or general behavior on other runtimes.

## Limits

These were synthetic owner tests on an Android Test Device emulator, not a physical handset or production credential flow. They do not establish cleanup for physical devices, other Android/OEM versions, production signing/R8, native allocations, Android provider internals, SQLite/SQLCipher persistence, IME copies, or remote key storage. Raw HPROFs and marker dictionaries remain outside Git in the restricted directory; only this sanitized summary is intended for the repository.

## Tool and build identity

- Candidate capture harness source SHA-256: `534e1a4f73c0555e63a548415fa5ab3f0ec6fb8c39445285fb1a81cf2515abc2`
- Heap marker inspector source SHA-256: `d5f4ba6dc3b1798a3d1b9345cfc1ede50de23c4b0301d98266c36d896ab10036`
- Reference-aware reanalysis inspector SHA-256: `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22`
- `heapAudit` target APK SHA-256: `4f31efb03b549cffe21edacf55405a958508d3a66d2c40424fcc933ebb788d1d`
- `heapAudit` instrumentation APK SHA-256: `b9a856ae968af0b017d10ed87ab9f79769da7b775747e3c9b226f600ea9032cd`
- Four run summaries and their instrumentation output are retained beside the raw HPROFs. Each summary binds the test method, serial, HPROF paths, per-dump hashes, and successful one-test result.
