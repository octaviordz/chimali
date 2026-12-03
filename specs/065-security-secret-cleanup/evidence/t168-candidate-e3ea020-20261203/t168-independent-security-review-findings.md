# T168 Independent Security Review Findings — Candidate `e3ea020`

- **Reviewer**: Antigravity (Independent Security Reviewer, delegated independent review session)
- **Candidate**: `e3ea020ad9e2610af0a0d21e9754615f0ec18751` (tree `53b4aa7e157181780fe75cd285e9dd16c8838448`)
- **Disposition**: **Pending** (`16` Accepted with limitations, `332` Unresolved out of `348` rows)

## 1. Prior-Concern Outcomes

1. **Clipboard assertions & process termination**:
   - DI wiring (`U-APP-CLIPBOARD-DI-001`, `U-CLIP-DI-001`) and isolated observer test components (`U-CLIP-OBSERVER-ACTIVITY-001`, `U-CLIP-OBSERVER-ISOLATION-TEST-001`) are accepted with limitations.
   - Exact-`e3ea020` `clipboardAudit` (`clipboard-process-termination-api29-api35-20261203/`) confirms scheduled cleanup passes while the app process remains alive (`2` `Passed`), but ordinary process termination (`am kill` past 30s) left the synthetic marker on both API 29 Mi A2 and API 35 ATD (`2` `Observed`), and force-stop outcomes remain `Unverified` (`2` runs). Target clipboard rows (`U-CLIP-TARGET-AUDIT-ACTIVITY-001`, `U-CLIP-OBS-HOST-CTRL-027`, etc.) remain `Unresolved`.
2. **Exceptional & cancellation cleanup (`VaultService`, `WalletMasterSeedProvider`, etc.)**:
   - `VaultPasskeyWiringTest.ownedAggregateStatesAreClearedAfterSuccessfulAndExceptionalUse` passed under `diagnosticRelease` on API 29 and API 35, and 10 `heapAudit` runs showed `0` strongly rooted target matches at disposal/deletion/terminal checkpoints. However, synthetic `heapAudit` and `diagnosticRelease` do not prove physical erasure or production R8 behavior; product owner rows remain `Unresolved`.
3. **Bluetooth exception handling & legacy-module relevance (`:core:bluetooth`)**:
   - Canonical comparison confirms `:core:bluetooth` is `RemovedFromCandidate` in `e3ea020`. No active `:core:bluetooth` source remains in the candidate.
4. **Report attribution, inventory descriptions & source paths**:
   - Packet `SHA256SUMS.txt` (`3,735` entries) and `verify-review-packet.py` (`0` errors, `28/28` tests OK) verified cleanly. All `348` rows in `t168-independent-review-response-completed.csv` preserve exact candidate paths and SHA-256 bindings.
5. **FIDO `hmac-secret` / signing / `CredentialBoundHmacDeriver`**:
   - `HmacSecretProcessor.kt` (`U-FIDO-HMAC-PROCESSOR-OWNER-001`) is `RemovedFromCandidate` in `e3ea020` and replaced by `CredentialBoundHmacDeriver.kt` + `CredentialBoundHmacDeriverZeroingTest.kt`. Because the replacement lacks canonical inventory binding, live CTAP2/HID runtime evidence, and production R8 verification, `U-FIDO-HMAC-PROCESSOR-OWNER-001` remains `Unresolved`.
6. **Vault deletion (`VaultRepositoryImpl`, `VaultService`)**:
   - `heapAudit` `vaultdelete` cohort (`e3b-api29-vault-delete-20261203`, `e3b-api35-vault-delete-20261203`) showed `0` strongly rooted target matches and `2` positive-control matches, and `VaultPasskeyWiringTest.productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection` passed under `diagnosticRelease`. Unrooted terminal matches of unknown origin remain, and storage-page/WAL/native erasure is not proved; `U-VAULT-REPOSITORY-READ-OWNER-001` and `U-VAULT-ITEM-MUTABLE-OWNER-001` remain `Unresolved`.
7. **Removed macrobenchmark (`CredentialListScrollBenchmark.kt`)**:
   - `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` is `RemovedFromCandidate` in `e3ea020` with no retained `e3ea020` macrobenchmark run. Prior `b8859f87` macrobenchmark results do not carry forward; disposition in `e3ea020` is `Unresolved`.
8. **`diagnosticRelease` R8 seam (`U-APP-DIAGNOSTIC-VAULT-R8-001`)**:
   - `app/proguard-rules-diagnostic-vault.pro` (`b427fc93b51cdde16b039298f79296052e81c1eb359b2e604275fec94b629007`) is loaded only by `diagnosticRelease` (debug keystore) to enable `VaultPasskeyWiringTest` instrumentation linkage. Accepted with limitations strictly as a diagnostic test-reachability seam; ordinary `release` R8 retention and production signing remain `Unresolved`.
