# Independent Security Review Findings — Candidate d16d1526

- **Candidate:** `d16d1526bbbabce5454528f84f1b8f0891486e53` (tree `da06f9a54bc4324f91f1e1b666e79377bb2d4c39`)
- **Capture Run:** `3d40a43e-33b4-43fd-9bf4-a2c959488763`
- **Review Date:** `2026-12-07`
- **Reviewer:** Antigravity (Independent Security Reviewer)

## Findings & Prior Concern Disposition

1. **Release Signing Change (`app/build.gradle.kts`) — Resolved for Fail-Closed Config Gate; Production Key/R8 Unverified**
   - `app/build.gradle.kts` removes the public Android debug keystore fallback from `release`, gates `productionRelease` on all four `CHIMALI_RELEASE_*` environment variables, and fails closed in `validateProductionReleaseSigning` on partial/missing configuration or the public debug keystore (verified pre-commit by `tools/security/test-release-signing-policy.ps1`). `diagnosticRelease` remains `devRelease`-signed. Because no production signing key was available, actual `productionRelease`-signed packaging and production R8 behavior remain **Unverified**.

2. **Clipboard Lifecycle, Process Termination & Force-Stop — Still Open / Unverified**
   - `runtime-supplements/clipboard-interruption-api29-api35-d16d1526-20261207/` confirms on both physical API 29 Mi A2 and API 35 ATD that ordinary process termination leaves the synthetic marker present after the 30-second deadline (`Observed`), and `force-stop` leaves the marker present with no app terminal cleanup outcome (**Unverified**). Observer clearing is ownership-checked test cleanup, not automatic app cleanup.

3. **Exceptional & Cancellation Cleanup Paths — Partially Supported (174 Accepted with limitations / 174 Unresolved)**
   - Host/device suites cover specific cancellation/error paths (`WalletMasterSeedProviderTest`, `P256ParentKeyDerivationTest`, `RequestEntityOwnershipFailureTest`, `CborCodecTest`, `VaultDetailOwnershipTest`, `VaultPasskeyWiringTest`), while `174` rows lacking candidate-bound runtime/heap evidence remain `Unresolved`.

4. **Bluetooth Exception Handling & Removed `:core:bluetooth` — Narrowly Supported in Host Scope; Live HID & Stress Tests Unresolved**
   - Candidate-bound `:core:bluetooth` removal proof passed canonical comparison. `:feature:fido2` BLE/HID host tests are `Accepted with limitations` for host/contract scope; the 3 excluded BLE device stress tests (`fido2-not-tests.txt`) and live CTAP2/HID ceremonies remain `Unresolved`.

5. **Report Attribution, `MasterSeedProvider` API & `user_preferences.proto` Audit**
   - `3d40a43e` executed `305` suites / `1,947` cases (`1,942` passed, `5` optional skips in `LeakCanaryMnemonicOwnerTest`, `0` failures/errors).
   - `U-SEC-MASTER-SEED-PROVIDER-API-001` (`reviewer-navigation/master-seed-provider-api/`): `Accepted with limitations` for narrow Android host scope (`WalletMasterSeedProviderTest` `17/17` passed via `MasterSeedProvider` interface covering all 9 methods with mocked dependencies/in-memory DataStore).
   - `U-PREF-PROTO-SEED-001` (`reviewer-navigation/user-preferences-proto-audit/`): Remains **Unresolved** (`user_preferences.proto` is unwired in Gradle, has schema drift vs Kotlin `@ProtoNumber` fields 9-10, external consumers are not ruled out, and `encryptedWalletSeed` String/storage erasure is unverified).

6. **FIDO Signing / `hmac-secret` Behavior — Narrowly Supported (Unsupported & Fail-Closed)**
   - `Ctap2Fido21FlagsTest`, `AssertionExtensionOutputProviderTest`, and `GetAssertionSignedAuthenticatorDataTest` confirm `hmac-secret` is omitted from `GetInfo` and returns no extension output while signing normal assertions. `U-FIDO-HMAC-PROCESSOR-OWNER-001` (removed path) remains `Unresolved`; live CTAP2/HID interoperability is unverified.

7. **Vault Deletion, `app-session-trim`, `app-clipboard-di` & `LocalProfileLifecycleTest`**
   - `heap-vaultviewmodel-delete-d16d1526-20261207/`: `vaultViewModelDeleteClearsSyntheticListedItemOwners` passed `1/1` on API 29 & API 35 with `0` strongly rooted target matches post-delete/terminal (`U-APP-MNEMONIC-LEAK-TEST-001`, `U-VAULT-LIST-STATE-OWNER-001`, `U-VAULT-ITEM-MUTABLE-OWNER-001`, `U-VAULT-REPOSITORY-READ-OWNER-001` `Accepted with limitations`; unrooted matches of unknown origin and DB/WAL/native/physical erasure remain unverified).
   - `app-session-trim-api29-api35-d16d1526-20261207/` (`U-APP-SESSION-TRIM-001`, `1/1` each): `Accepted with limitations` for direct `onTrimMemory` fencing only (OS delivery before process death unverified).
   - `app-clipboard-di-api29-api35-d16d1526-20261207/` (`U-APP-CLIPBOARD-DI-001`, `5/5` each, `1` direct DI case): `Accepted with limitations` for Koin DI binding/module order only.
   - `local-profile-lifecycle-api29-api35-d16d1526-20261207/` (`U-FIDO-LOCAL-PROFILE-DB-TEST-001`, `7/7` each): `Accepted with limitations` for synthetic device-test scope only.

## Release-Blocking / Unresolved Items

- **174 `Unresolved` inventory rows** (including `U-PREF-PROTO-SEED-001`, `U-CORE-BUILDVARIANT-IOS-001`, `iosMain`, excluded BLE stress tests, removed/moved paths, `7` incidental source-reference leads, and unverified release packaging rows).
- **Clipboard persistence on process death & force-stop** (`Observed` marker past 30s; force-stop `Unverified`).
- **Unverified production & integration gates:** No production signing key / production R8 verification, `promotion_eligible: false` (`TransformedTargetComparisonOnly`), `integration: Unverified`, capture-time `run-as` filter cleanup `Unverified`, and no byte-level zeroization or physical storage-erasure proof.
