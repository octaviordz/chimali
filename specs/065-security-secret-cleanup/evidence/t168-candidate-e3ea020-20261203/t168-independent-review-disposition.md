# T168 Independent Security Review Disposition — Candidate `e3ea020`

- **Review Date**: 2026-12-03
- **Reviewer / Role**: Antigravity — Independent Security Reviewer (delegated independent review session; no cryptographic signature)
- **Independence Assertion**: Conducted independently against the frozen candidate packet and repository state; no candidate source files, templates, or packet manifests were modified.
- **Candidate Commit**: `e3ea020ad9e2610af0a0d21e9754615f0ec18751`
- **Candidate Tree**: `53b4aa7e157181780fe75cd285e9dd16c8838448`
- **Evidence Branch HEAD**: `5fc137dfde0df9a2faa8775cb3015a867e28caf2` (post-freeze evidence commits `a5e865b` and `5fc137d`; candidate source tree unchanged)
- **Packet Reviewed**: `specs/065-security-secret-cleanup/evidence/t168-candidate-e3ea020-20261203/independent-review-packet.md` (SHA-256 `896d0e1ba0a14f3672893203739be840ce33f7205b3f4c1202e5bbc1a4ccbb76`)
- **Packet Verification**: `verify-review-packet.py` passed (`0` errors, `28/28` unit tests OK); `SHA256SUMS.txt` verified (`3,735` entries, `0` missing, `0` mismatched).

## Overall Disposition

**Pending — Not approved for integration or release (`T168` remains open).**

## Row Tally (`t168-independent-review-response-completed.csv`)

- **Total rows**: `348` (`0` blank `reviewer_*` fields; `1,740` reviewer cells populated)
- **Accepted with limitations**: `16`
- **Unresolved**: `332`

## Summary Rationale

1. **Exact-candidate coverage & comparison (`67bfde68-3c5e-452c-a589-81780c0183b6`)**: 303 suites, 1,936 tests, 0 failures, 0 errors, 4 expected skips (`LeakCanaryMnemonicOwnerTest` under `heapAudit` variant), `68.288%` repository instruction coverage, Tier 1/Tier 2 floors and canonical comparison `Passed` (`comparison_only=true`, `promotion_eligible=false`, `integration=Unverified`, `overall_passed=false`). `:core:bluetooth` is verified `RemovedFromCandidate`.
2. **Exact-candidate `heapAudit` supplement (`heap-api29-api35-20261203/`)**: 10 runs across 5 cohorts on Mi A2 (API 29) and API 35 ATD (40 HPROFs, `java.lang.ref.Reference.referent` excluded). All 40 dumps recorded `2` strongly rooted positive-control matches and `0` strongly rooted target matches at disposal/deletion/terminal checkpoints. Unrooted terminal matches of unknown origin remain, and synthetic `heapAudit` does not prove physical erasure, native/provider/DB absence, or production R8 retention.
3. **Exact-candidate `clipboardAudit` supplement (`clipboard-process-termination-api29-api35-20261203/`)**: 6 runs (3 × API 29 Mi A2, 3 × API 35 ATD). Scheduled cleanup passed while the target process remained alive (`2` runs), but ordinary process termination (`am kill`, past 30s deadline) left the synthetic marker present on both devices (`2` `Observed`), and force-stop (`process-death`) outcomes remain `Unverified` (`2` runs; marker remained, no target terminal outcome).
4. **Exact-candidate `diagnosticRelease` Vault/Passkey wiring (`diagnosticrelease-vault-wiring-20261203/`)**: 5 `VaultPasskeyWiringTest` cases passed on both API 29 Mi A2 and API 35 ATD under minified `diagnosticRelease` (debug keystore, test-only `app/proguard-rules-diagnostic-vault.pro` seam `U-APP-DIAGNOSTIC-VAULT-R8-001`). Ordinary `release` does not load this file; this does not establish production R8 retention or release signing.
5. **Candidate-delta removals & replacements**: `CredentialListScrollBenchmark.kt` (`U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001`) and `HmacSecretProcessor.kt` (`U-FIDO-HMAC-PROCESSOR-OWNER-001`) are `RemovedFromCandidate` in `e3ea020` and remain `Unresolved` (no `e3ea020` macrobenchmark run is retained; `CredentialBoundHmacDeriver.kt` replaces `HmacSecretProcessor.kt` without canonical inventory binding or live CTAP2/HID evidence).

## Accepted Limitations (16 Rows)

1. `U-APP-MNEMONIC-LEAK-TEST-001` — Synthetic `heapAudit` instrumentation harness only.
2. `U-FIDO-LOCAL-PROFILE-DB-TEST-001` — Synthetic `LocalProfileLifecycleTest.kt` source artifact only.
3. `U-VAULT-FIXTURE-CREATED-001` — Static Vault legacy metadata test fixture (`created.json`).
4. `U-VAULT-FIXTURE-SNAPSHOT-001` — Static Vault legacy metadata test fixture (`snapshot.json`).
5. `U-VAULT-FIXTURE-UPDATED-001` — Static Vault legacy metadata test fixture (`updated.json`).
6. `U-VAULT-FIXTURE-UPDATED-NULL-001` — Static Vault legacy metadata test fixture (`updated-null.json`).
7. `U-APP-CLIPBOARD-DI-001` — Koin `clipboardModule` DI wiring in `ChimaliApplication.kt` only.
8. `U-CLIP-DI-001` — Koin DI binding definition in `ClipboardModule.kt` only.
9. `U-CLIP-OBSERVER-ACTIVITY-001` — Isolated `ClipboardObserverActivity.java` test-observer harness.
10. `U-CLIP-OBSERVER-ISOLATION-TEST-001` — Isolated `ClipboardObserverIsolationTest.kt` test-observer harness.
11. `U-APP-PROCESS-RESTART-TEST-001` — `ProductionAppProcessRestartTest.kt` test harness artifact only.
12. `U-APP-SHELL-OVERLAY-TEST-001` — `AppShellWithOverlayTest.kt` test harness artifact only.
13. `U-APP-STARTUP-PERMISSION-LOG-INSTRUMENTED-TEST-001` — `MainActivityPermissionDiagnosticInstrumentedTest.kt` test harness artifact only.
14. `U-SEC065-FIDO-013-PAIRED-LIFECYCLE-TEST` — `PairedDevicesSectionLifecycleTest.kt` test harness artifact only.
15. `U-WALLET-TRIM-CALLBACK-TEST-001` — `WalletSessionMemoryPressureCallbackTest.kt` test harness artifact only.
16. `U-APP-DIAGNOSTIC-VAULT-R8-001` — `app/proguard-rules-diagnostic-vault.pro` strictly as a `diagnosticRelease`-only test-reachability seam for `VaultPasskeyWiringTest` (not production R8 or release signing).

## Blocking Gaps Keeping `T168` Open (332 Unresolved Rows)

- Production R8/ProGuard retention and release-signed APK/AAB verification (ordinary `release` build).
- OS clipboard persistence across ordinary process termination (`am kill`) and `force-stop` on API 29 and API 35.
- Live hardware CTAP2/HID and FIDO2 `hmac-secret` / `CredentialBoundHmacDeriver` runtime verification.
- Physical memory erasure, native/SQLite/WAL/provider/storage-page absence, and non-synthetic product lifecycle coverage across Android/iOS/OEM targets.
- Hosted integration tests (`integration=Unverified` in `67bfde68-3c5e-452c-a589-81780c0183b6`).
