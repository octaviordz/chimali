# T168 Candidate API 35 Heap Observations — `0fef38a`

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
| Passkey credential identity (5 markers) | 0 rooted | 5/5 rooted | n/a | **1 marker remains rooted** |
| Mnemonic lifecycle (4 markers) | 0 rooted | active: 3 markers rooted; derivation: 0 rooted | 0 rooted | 0 rooted |

The exact synthetic positive control remained rooted in every dump (two matching heap objects), exercising the inspector’s positive detection path. In disposed and terminal captures, exact marker bytes still had unrooted heap matches for some cohorts. Unrooted matches do not establish zeroization or physical erasure.

## Remaining rooted passkey marker

The passkey identity terminal HPROF contains two rooted `char[]` instances matching one expected synthetic identity marker. The inspected root path runs through `sun.misc.Cleaner` to `com.android.icu.charset.CharsetEncoderICU.allocatedInput`. This is a Java-heap reachability observation for this emulator run; it does not establish the marker’s external origin, native/provider lifetime, or reclamation timing. The reviewer should reassess the passkey identity owner and test rows using the restricted HPROF, and retain this as unresolved unless a narrower conclusion is supported.

## Mnemonic and platform comparison

Three expected mnemonic markers were rooted during the active UI/session checkpoint: the ViewModel mnemonic words and cached provider/derived key material. The derivation checkpoint had no rooted expected markers; disposed and terminal checkpoints also had no rooted expected marker. This differs from the API 29 Mi A2 capture, where a mnemonic marker remained rooted after disposal through JDK Cleaner / Android KeyStore `OperationPromise` output. The API 35 result does not resolve that API 29 provider-bound observation, establish provider erasure, or prove the same lifetime on other runtimes.

## Limits

These were synthetic owner tests on an Android Test Device emulator, not a physical handset or production credential flow. They do not establish cleanup for physical devices, other Android/OEM versions, production signing/R8, native allocations, Android provider internals, SQLite/SQLCipher persistence, IME copies, or remote key storage. Raw HPROFs and marker dictionaries remain outside Git in the restricted directory; only this sanitized summary is intended for the repository.

## Tool and build identity

- Candidate capture harness source SHA-256: `534e1a4f73c0555e63a548415fa5ab3f0ec6fb8c39445285fb1a81cf2515abc2`
- Heap marker inspector source SHA-256: `d5f4ba6dc3b1798a3d1b9345cfc1ede50de23c4b0301d98266c36d896ab10036`
- `heapAudit` target APK SHA-256: `4f31efb03b549cffe21edacf55405a958508d3a66d2c40424fcc933ebb788d1d`
- `heapAudit` instrumentation APK SHA-256: `b9a856ae968af0b017d10ed87ab9f79769da7b775747e3c9b226f600ea9032cd`
- Four run summaries and their instrumentation output are retained beside the raw HPROFs. Each summary binds the test method, serial, HPROF paths, per-dump hashes, and successful one-test result.
