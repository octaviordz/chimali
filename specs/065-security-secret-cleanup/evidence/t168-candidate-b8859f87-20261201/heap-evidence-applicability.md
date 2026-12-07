# T168 Heap Evidence Applicability — `b8859f87`

Date: 2026-12-02

## Exact relationship between the captures and this candidate

Candidate `b8859f87c101eb07edc8a6412166fadab1ec0e35` has parent `f7c404d2823d54c2d300046e2707d1c52d7d87f6`, the candidate used for the earlier heap captures. The source delta between those commits is limited to:

- `core/common/src/androidMain/kotlin/com/chimali/core/common/datastore/EncryptionWrapper.kt`
- `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/LocalProfileLifecycleTest.kt`
- `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/EncryptionWrapperAliasIsolationTest.kt`

The other four changed paths are the pre-freeze test worktree README and its two device XML reports plus checksum file. Their README records source blob hashes that do not match `b8859f87`; the fresh exact-candidate results are instead in `keystore-alias-focused-run/`.

## Source-level applicability assessment (implementation author)

The sole production-source edit moves the literal alias `chimali_datastore_key` into `DEFAULT_KEY_ALIAS` and makes the no-argument production constructor delegate to that same alias. A new `forIsolatedTesting(alias)` factory creates wrappers only for nonempty aliases with the `chimali_device_test_` prefix. The encryption/decryption and key-store operation bodies were not changed. `LocalProfileLifecycleTest` now uses UUID-scoped test aliases and deletes only the aliases registered by that test class. `EncryptionWrapperAliasIsolationTest` exercises only test-alias ownership and rejection cases. The new test factory is referenced only by those two device-test classes in the candidate tree.

The earlier five heap cohorts are implemented in `app/src/androidTestHeapAudit/.../LeakCanaryMnemonicOwnerTest.kt`; they do not use `LocalProfileLifecycleTest` or the new test factory. The app heap-audit test source and its cohort logic are unchanged between `f7c404d` and `b8859f87`. The b8859 coverage capture's report catalog confirms that four `LeakCanaryMnemonicOwnerTest` cases were skipped because this capture uses the `shrunkDebug` target, not `heapAudit`. This makes the prior captures relevant source-level context for the current candidate, but it does not make their APKs or HPROFs exact-candidate artifacts. Whether this source-equivalence is sufficient to carry any specific reviewer row forward is an independent-review decision. Do not label the old captures as built from `b8859f87`.

## Earlier heap results and limitations

The report `../t168-candidate-f7c404d-20261201/heap-api29-api35-candidate-f7c404d-20261201.md` records five synthetic cohorts on the physical Mi A2/API 29 and API 35 ATD emulator, with 20 checkpoints per device. The reference-aware inspector found the positive control strongly rooted in all 40 captures and reports the per-cohort target-marker results. The report explicitly limits conclusions to strong Java-heap reachability at those checkpoints; it does not prove zeroization, full heap absence, native/provider/Keystore/database/page-cache behavior, physical erasure, production signing/R8, or behavior with real credentials.

Raw HPROFs remain in the restricted, ACL-audited locations cited by that report and are not copied into Git. At this checkpoint the restricted archive contains 129 HPROFs totaling about 4.31 GB. Available free space is about 1.72 GB on C: and 0.62 GB on D:. No new HPROF capture was started; the exact candidate build checkout had already been cleaned up, and another 40-checkpoint batch could consume substantial space. A fresh capture would need a clean exact-candidate checkout and sufficient restricted storage.

## Required reviewer action

The packet originally requested a decision on whether source equivalence supported limited carry-forward of the `f7c404d` HPROFs. That question is superseded for these five cohorts by the exact-candidate capture below. Do not transfer any earlier reviewer dispositions automatically; the candidate-wide review remains pending.

## Exact b8859 candidate capture — 2026-12-02

All five synthetic cohorts were rebuilt from exact candidate `b8859f87c101eb07edc8a6412166fadab1ec0e35` / tree `21a4afea277fba8833bb51625c66d135eed7beea` and captured on the physical Mi A2/API 29 and API 35 ATD emulator. Each of the ten device tests passed; 40 checkpoints were captured and reference-aware analyzed, with the synthetic positive control strongly reachable in all 40. The five cohort results and limitations are documented in [heap-api29-api35-candidate-b8859f87-20261202.md](heap-api29-api35-candidate-b8859f87-20261202.md).

The new captures address exact-candidate heap applicability for those five cohorts. They do not close the 347 response rows by themselves, transfer prior review outcomes, or establish production, native/provider, storage/page-cache, physical-erasure, real-secret, or broader platform claims. Raw HPROFs and full analysis remain in the restricted paths listed in the capture report; the report provides the SHA-256 manifest digests.
