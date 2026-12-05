# Independent Security Review Findings — Candidate 2cf0a99

- **Candidate:** `2cf0a99fd0a6cd834fa78d54af3f46afd49a9fce` (tree `e31e5db2b5642527429d2e9aa5380389d98a961f`)
- **Capture Run:** `d7160b74-d02b-4149-8a40-a119394ddae7`
- **Review Date:** `2026-12-05`
- **Reviewer:** Antigravity (Independent Security Reviewer)

## Findings by Reassessment Area

1. **Clipboard Assertions, Process Termination & Force-Stop**
   - `U-CLIP-ERROR-001` (`ClipboardError.kt`) is narrowly supported by `ClipboardErrorTest` (`1` host test, `0` failures, report SHA-256 `2b1c478a85eb59ad2d7705bc1c538c5a2dc4dcb7a2724c5a358c2041d2565bdb` / focused receipt `aedcb4bb15538e5a8f7c7ee32d77044471e33adc40c5b5c17fd2467880436404`), confirming fixed messages, null causes, and marker/exception-type omission in `toString()`.
   - Six exact-candidate `clipboardAudit` observations (`clipboard-api29-api35-20261205/`) confirm scheduled 30s cleanup on API 29 Mi A2 and API 35 ATD, but **ordinary process termination leaves the synthetic marker past the 30s deadline on both devices**, and **force-stop app cleanup remains `Unverified`**. Production R8/signing and OEM clipboard-history/provider retention are unverified.

2. **Exceptional & Cancellation Cleanup Paths**
   - Host unit tests cover specific cancellation/error-cleanup paths (e.g., `WalletMasterSeedProviderTest`, `P256ParentKeyDerivationTest`, `RequestEntityOwnershipFailureTest`, `CborCodecTest`, `VaultPasskeyWiringTest` on `shrunkDebug`).
   - However, `264` inventory rows—including many `androidMain`/`main`/`commonMain` error, cancellation, and UI/draft paths with `matching_suite_count = 0`—lack candidate-bound runtime or heap verification and remain `Unresolved`.

3. **Bluetooth Error Handling & Removed `:core:bluetooth` Module**
   - The candidate capture includes a bound removed-module proof recording `:core:bluetooth` as `RemovedFromCandidate`, preserving published target counters (`304/365` instructions, `12/21` branches) and computing candidate aggregates from remaining modules.
   - Active `:feature:fido2` Bluetooth/BLE/HID rows with passing host tests (`AndroidFidoBleGattServerHostPrivacyTest`, `FidoBleLifecycleTest`, `FidoBleGattContractTest`, `BleNotificationWriterTest`, `BleSessionOwnerTest`, `BluetoothHidCallbackCoordinatorTest`, `BluetoothHidDeviceWrapperIncomingReportTest`, `BluetoothHidReportSenderPrivacyTest`, `BluetoothHidTransportImplTest`, `HidReportParserTest`) are `Accepted with limitations` for host/contract scope only. Three device stress/discovery tests (`FidoBleReconnectStressDeviceTest`, `FidoBleAdvertiserDiscoveryDeviceTest`, `FidoBlePhysicalCorpusClientDeviceTest`) were excluded via `fido2-not-tests.txt` and remain `Unresolved`, as do live hardware CTAP2/HID ceremonies.

4. **Test-Report Attribution & Exact-Candidate Report Audit**
   - `test-report-attribution-audit.json` scans all `269` candidate-run JUnit XML files: `304` suites, `1,937` cases, `0` failures, `0` errors, `4` skips (all in `LeakCanaryMnemonicOwnerTest`, superseded by dedicated `heapAudit` runs), `0` malformed XMLs, and `0` duplicate `(classname, name)` pairs within any report.
   - Attribution is consistent for the retained reports; this audit confirms report integrity and naming, not assertion adequacy across unmapped rows.

5. **Inventory Descriptions, Reinspected Usages & Proposal-Hash Mismatches**
   - `inventory-refresh-summary.json` discloses `5` historical `proposal_hash_mismatch` files (`UserPreferencesSerializer.kt`, `UserPreferencesSerializerTest.kt`, `LocalProfileLifecycleTest.kt`, `PrfKeyDerivationZeroingTest.kt`, `AuthenticationConsentStateOwnershipTest.kt`) and `2` reinspected usages (`U-FIDO-LOCAL-PROFILE-DB-TEST-001`, `U-FIDO-PRF-DERIVATION-TEST-OWNER-001`).
   - `U-FIDO-LOCAL-PROFILE-DB-TEST-001` (`LocalProfileLifecycleTest.kt`, `ac1f24a30d94`) is supported by `7` passing cases in the API 35 ATD connected XML (`2203b068cea7`), `Accepted with limitations`. `U-PREF-SERIALIZER-001` (`UserPreferencesSerializer.kt`, `b9746dec26df`) has `matching_suite_count = 0` and remains `Unresolved`. Two removed-file rows (`HmacSecretProcessor.kt`, `CredentialListScrollBenchmark.kt`) have empty `candidate_source_sha256` and remain `Unresolved`.

6. **FIDO `hmac-secret` Support & Signed Assertions**
   - Host tests (`Ctap2Fido21FlagsTest`, `AssertionExtensionOutputProviderTest`, `GetAssertionSignedAuthenticatorDataTest`) and `AssertionExtensionOutputProvider.kt` (`ebfa5961ebaf`) confirm `hmac-secret` is deliberately omitted from `GetInfo` and returns no extension output while signing normal assertions (`37`-byte authData, clear extension flag, ECDSA signature). Accepted for narrow host fail-closed behavior only; CTAP2/HID hardware interoperability is unverified.

7. **Synthetic Vault Deletion & Storage-Erasure Limits**
   - `VaultPasskeyWiringTest.productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection` passed on API 35 ATD `shrunkDebug` (`24` cases, `0` failures/errors, `4` skips, report `4ee9755ab906`), and `heapAudit` `vaultdelete` (`c2f-api29-vault-delete-20261205`, `c2f-api35-vault-delete-20261205`) showed `0` strongly rooted synthetic matches post-deletion.
   - **Blocking / Unresolved Limits:** `shrunkDebug` disables R8 optimization/obfuscation; unrooted terminal heap matches remain (and appear in baseline dumps); `U-VAULT-ITEM-MUTABLE-OWNER-001` remains `Unresolved` because `heapAudit` used a proxy `VaultService` without exercising production `VaultService.clearMemory`; and database page/WAL, native/provider, OS backup, and physical-media erasure are unverified.

## Release-Blocking / Unresolved Items

- **264 `Unresolved` inventory rows** lacking candidate-bound runtime, heap, or test evidence (including `iosMain`, excluded BLE device tests, removed-path rows, `UserPreferencesSerializer.kt`, `U-VAULT-ITEM-MUTABLE-OWNER-001`, and `U-SEC-MASTER-SEED-PROVIDER-API-001`).
- **Clipboard persistence on process death:** Ordinary process termination retains copied synthetic markers past the 30s deadline; force-stop cleanup is `Unverified`.
- **Unverified production & integration gates:** No production release R8/signing verification, no hosted CI integration (`integration: Unverified`), `promotion_eligible: false` (`TransformedTargetComparisonOnly`), and no byte-level zeroization or physical storage-erasure proof.
