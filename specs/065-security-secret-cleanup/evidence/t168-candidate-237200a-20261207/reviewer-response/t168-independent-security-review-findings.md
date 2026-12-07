# Independent Security Review Findings — Candidate 237200aa

- **Candidate:** `237200aa3f4e05c346e8cb3f4be27aaff600b07a` (tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6`)
- **Capture Run:** `8910af3d-9b5a-425b-8361-8f276f6748b6`
- **Review Date:** `2026-12-07`
- **Reviewer:** Antigravity (Independent Security Reviewer)

## Candidate Delta & Prior Concern Disposition

1. **`PairedDeviceEventCoordinator` (`U-FIDO-PAIRED-HOST-SAVE-001`) — Narrowly Supported in Host Scope**
   - Synchronous subscription before construction returns, `AutoCloseable` collector cancellation, saving synthetic `InteractionSuccessful` host identity, and rejecting blank addresses are verified by `PairedDeviceEventCoordinatorTest` (`matching_suite_count = 1`). Live Bluetooth hardware, encrypted database behavior, and production R8/signing remain outside scope.

2. **`PayloadCopyOwnershipTest` (`6/6`, `988ddbaf2f26`) — Narrowly Supported for JVM `CharArray` Clearing**
   - Verifies idempotent `clearMemory()` zeroing of constructor-owned arrays for custom fields, passwords, secure notes, and credit cards (`U-VAULT-CUSTOM-FIELD-COPY-001`, `U-VAULT-PASSWORD-PAYLOAD-COPY-001`, `U-VAULT-SECURE-NOTE-PAYLOAD-COPY-001`, `U-VAULT-CREDIT-CARD-PAYLOAD-COPY-001`). Does not establish all heap copies, platform/provider buffers, native storage, or physical erasure.

3. **Clipboard Assertions, Process Termination & Force-Stop — Still Open / Unverified**
   - `U-CLIP-ERROR-001` (`reviewer-navigation/clipboard-error/`): `ClipboardErrorTest` (`1/1`) supports fixed messages, null causes, and sanitized `toString` in host scope only.
   - `runtime-supplements/clipboard-interruption-api29-api35-237200a-20261207/`: Scheduled cleanup passed while alive, but **ordinary `am kill` retains the marker past 30s on both API 29 Mi A2 and API 35 ATD (`Observed`)**, and **`force-stop` remains `Unverified`** (observer cleanup is not automatic app cleanup).

4. **Exceptional & Cancellation Cleanup Paths — Partially Supported (182 Accepted with limitations / 166 Unresolved)**
   - Host/device suites cover specific cancellation/error paths, while `166` rows lacking candidate-bound runtime/heap evidence remain `Unresolved`.

5. **Bluetooth Exception Handling & Removed `:core:bluetooth` — Narrowly Supported in Host Scope; Live HID & Stress Tests Unresolved**
   - `:core:bluetooth` removal proof passed canonical comparison. `:feature:fido2` BLE/HID host tests are `Accepted with limitations` for host scope; the 3 excluded BLE device stress tests (`fido2-not-tests.txt`) and live CTAP2/HID ceremonies remain `Unresolved`.

6. **Test-Report Attribution, Inventory Descriptions & Benchmark Path**
   - `8910af3d` recorded `306` suites / `1,953` cases (`1,948` passed, `5` optional skips in `LeakCanaryMnemonicOwnerTest`, `0` failures/errors). `CredentialListScrollBenchmark.kt` is now mapped at `macrobenchmark/src/main/...` (`U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` remains `Unresolved` with `matching_suite_count = 0`).

7. **FIDO `hmac-secret` / Signing Behavior (`reviewer-navigation/hmac-secret-boundary-237200a-20261207/`)**
   - `CredentialBoundHmacDeriver` (`U-FIDO-HMAC-PROCESSOR-OWNER-001`) is narrowly supported for local PRF HMAC derivation zeroing (`CredentialBoundHmacDeriverZeroingTest`), while CTAP `hmac-secret` remains unsupported and fail-closed (`Ctap2Fido21FlagsTest`, `AssertionExtensionOutputProviderTest`, `GetAssertionSignedAuthenticatorDataTest`). Live CTAP2/HID interoperability and provider-copy erasure remain unverified.

8. **Heap Cohorts & Supplemental Runtime Evidence (`237200a-20261207`)**
   - `heap-mnemonic-owner-237200a-20261207/`, `heap-passkey-owner-237200a-20261207/`, and `heap-vaultviewmodel-delete-237200a-20261207/` show `0` strongly rooted target matches after disposal/deletion and at terminal on API 29 & API 35, but unrooted terminal matches of unknown origin remain and byte zeroization/WAL/native/physical erasure are unverified.
   - `bouncycastle-provider-diagnosticrelease-api35-237200a-20261207/` (`U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001`), `diagnosticrelease-vault-wiring-237200a-20261207/` (`U-APP-DIAGNOSTIC-VAULT-R8-001`, `U-APP-CLIPBOARD-DI-001`), `app-shell-overlay-api29-api35-237200a-20261207/` (`U-APP-SHELL-OVERLAY-001`, `U-APP-SHELL-OVERLAY-TEST-001`), `app-process-restart-api29-api35-237200a-20261207/` (`U-APP-PROCESS-RESTART-TEST-001`), and `local-profile-lifecycle-api29-api35-237200a-20261207/` (`U-FIDO-LOCAL-PROFILE-DB-TEST-001`) are all narrowly `Accepted with limitations` within their `devRelease`/`shrunkDebug`/synthetic scopes.

## Release-Blocking / Unresolved Items

- **166 `Unresolved` inventory rows** (including `U-PREF-PROTO-SEED-001`, `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001`, `U-CORE-BUILDVARIANT-IOS-001`, `iosMain`, excluded BLE stress tests, `6` incidental source-reference leads, and unmapped production rows).
- **Clipboard persistence on process death & force-stop** (`Observed` past 30s; force-stop `Unverified`).
- **Unverified production & integration gates:** No production signing key / production R8 verification, `promotion_eligible: false` (`TransformedTargetComparisonOnly`), `integration: Unverified`, capture-time `run-as` filter cleanup `Unverified`, and no byte-level zeroization or physical storage-erasure proof.
