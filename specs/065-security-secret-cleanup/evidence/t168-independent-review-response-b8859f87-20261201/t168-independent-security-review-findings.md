# T168 Independent Security Review Findings — Candidate `b8859f87`

**Reviewed candidate**: `b8859f87c101eb07edc8a6412166fadab1ec0e35` / tree `21a4afea277fba8833bb51625c66d135eed7beea`
**Overall disposition**: **Pending** (`6` `accepted with limitations`, `341` `unresolved`)

## Prior-Concern Dispositions and Evidence References

1. **Clipboard test assertions and post-termination behavior — Unsupported (on `b8859f87` runtime) / Source Resolved**
   - `ClipboardObserverIsolationTest` schema/cleanup assertions and `run-clipboard-observation.ps1` post-termination wait are present in source, and `run-clipboard-observation.ps1` changed between `15473c6` and `b8859f87`. No `b8859f87`-bound physical or emulator `clipboardAudit` run is retained (prior `15473c6` API 29 `process-termination` and `force-stop` runs still observed the synthetic marker after 31s).
2. **Exceptional cleanup paths — Resolved in source & `b8859f87` host tests / Runtime & Heap Unverified**
   - `DestructiveCredentialBatchReader`, `Fido2CryptoService`, `UserPreferencesSerializer` (`withClearedBytes`), and `VaultRepositoryImpl` (`VaultRepositoryImplIntegrationTest`) pass in `candidate-run/8698d9e8-fd18-429c-9966-1e5715a0eae2/`. Exact-candidate `heapAudit` Vault deletion cohort shows `0/3` rooted at deleted/terminal checkpoints, while Android SQLCipher/Keystore/provider/native/R8 erasure remain unverified.
3. **Bluetooth exception handling — Resolved in source & `b8859f87` host tests / Live Device Runtime Unverified**
   - `BluetoothHidDeviceWrapperPermissionFailureTest` passed in `candidate-run/8698d9e8`; live Android Bluetooth HID runtime/device behavior and heap cleanup remain unverified.
4. **Test-report attribution and accuracy — Resolved**
   - `AuditTimestampMappingTest.xml` in `candidate-run/8698d9e8` now has `5/5` unique case names; `candidate-test-report-catalog.csv`, `candidate-test-suite-index.csv`, and `verify-packet.py` (`rows=347 report_links=85/347 test_sources=64 errors=0`) establish exact `b8859f87`-bound attribution across 268 XML reports (1,934 tests, 0 failures/errors, 4 `heapAudit`-gated skips).
5. **Inventory descriptions and rationale accuracy — Resolved**
   - `verify-candidate-source-inventory.py` passed (`files=732 usages=637 errors=0`); `0` non-initializer rows retain `Fido2Initializer` rationale, and `0` rows reference the removed `feature/fido2/src/macrobenchmark/...` path.
6. **FIDO `hmac-secret` and signing behavior — Resolved in source & `b8859f87` host tests / E2E Device Unverified**
   - `Ctap2ResponseBuilder` omits `hmac-secret`, `Ctap2GetAssertionHandler` does not mutate `authData` post-signing, `AssertionExtensionOutputProvider` fails closed, and `GetAssertionSignedAuthenticatorDataTest` / `Ctap2GetAssertionHandlerTest` / `AssertionExtensionOutputProviderTest` pass in `candidate-run/8698d9e8`; E2E CTAP2 device interoperability remains unverified.
7. **Vault deletion behavior — Resolved in source & `b8859f87` host tests + `heapAudit` strong reachability / Persistence & UI Unverified**
   - `VaultDecider` copies arrays on `Deleted`, `VaultRepositoryImpl.deleteItem` clears `deletedState` in `finally`, `VaultDeciderTest` and `VaultRepositoryImplIntegrationTest` pass in `candidate-run/8698d9e8`, and `b8859f87` `heapAudit` Vault repository deletion cohort shows `0/3` rooted at deleted/terminal checkpoints on API 29 & API 35; SQLCipher disk/driver/page-cache, Compose/IME, and R8 remain unverified.
8. **Test-owned Android Keystore alias isolation — Resolved (bounded to API 29 & API 35 test instrumentation)**
   - `EncryptionWrapper.forIsolatedTesting` enforces `chimali_device_test_` prefix; `keystore-alias-focused-run/focused-api35-atd.xml` (`9/9`) and `focused-mi-a2-api29.xml` (`9/9`) passed on exact `b8859f87`. Production Keystore/provider erasure and R8/signing remain unverified.

## Heap Evidence Applicability

`heap-evidence-applicability.md` and `heap-api29-api35-candidate-b8859f87-20261202.md` supersede the `f7c404d` carry-forward question: all 5 synthetic cohorts (`Mnemonic/recovery`, `Passkey identity`, `Vault note`, `Vault password/card`, `Vault repository deletion`) were rebuilt from exact `b8859f87` and analyzed with the reference-aware inspector (`095f98df...`) on Mi A2/API 29 and API 35 ATD (`40/40` HPROFs, `40/40` positive controls strongly reachable, `0` rooted target slots at disposed/deleted/terminal checkpoints). Claims remain bounded to Java-heap strong reachability of synthetic debuggable `heapAudit` fixtures.
