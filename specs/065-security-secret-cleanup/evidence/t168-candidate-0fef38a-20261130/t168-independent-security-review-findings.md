# T168 Independent Security Review Findings — Candidate `0fef38a`

**Reviewed target**: commit `0fef38a219f01d17fe438899b45caf523c5b033f`, tree `eef13cad10e47524ed318f00be5c1036ead71a09`.
**Overall disposition**: **Do not approve** (`4` accepted with limitations, `343` unresolved).

## Reassessment of Prior Concern Areas & Behavioral Follow-Ups

1. **Clipboard test assertions & post-termination behavior — PARTIALLY RESOLVED IN SOURCE / UNSUPPORTED ON `0fef38a2` RUNTIME**
   - **Resolved in source**: `ClipboardObserverIsolationTest.kt` (`app/src/androidTest/kotlin/com/chimali/security/ClipboardObserverIsolationTest.kt`) now includes `"sensitiveFlag"` in `assertMetadataOnly` and asserts `sensitiveFlag == JSONObject.NULL || sensitiveFlag is Boolean`.
   - **Unsupported / Still Open**: No `0fef38a2`-bound Android instrumentation run of `ClipboardObserverIsolationTest` or physical-device `run-clipboard-observation.ps1` (`process-termination`, `scheduled-attempt`, `locked-sleep` post-wake removal, TalkBack) is retained. T167 physical API 29 evidence is bound to `00dfb94`, and `run-clipboard-observation.ps1` was modified in `0fef38a2`. Rows: `U-CLIP-OBSERVER-ACTIVITY-001`, `U-CLIP-OBSERVER-ISOLATION-TEST-001`, `U-CLIP-OBS-HOST-CTRL-027`.

2. **Exceptional cleanup paths — RESOLVED IN SOURCE & HOST TESTS / RUNTIME & HEAP UNVERIFIED**
   - **Resolved in source & host tests**: `DestructiveCredentialBatchReader.kt` now guards `pendingCredential` in `finally` (`pendingCredential?.eraseSensitiveText()`) and constructs `Outcome.Success(credentials)` before `transferred = true` (`CredentialRepositoryDestructiveBatchTest` passed on `0fef38a2`: 9/9). `Fido2CryptoService.kt` now constructs `Outcome.Success(...)` before clearing local `publicKey`/`signature` references (`Fido2CryptoServiceTest` passed on `0fef38a2`: 12/12).
   - **Remaining gap**: Android SQLite/SQLCipher, JCA/Keystore/provider, and heap erasure on `0fef38a2` remain unverified. Rows: `U-FIDO-DESTRUCTIVE-CREDENTIAL-BATCH-OWNER-001`, `U-FIDO-CRYPTO-SERVICE-OWNER-001`.

3. **Bluetooth exception handling — RESOLVED IN SOURCE & HOST TESTS / DEVICE RUNTIME UNVERIFIED**
   - **Resolved in source & host tests**: `BluetoothHidDeviceWrapper.kt` (lines 403, 558, 643) no longer passes `SecurityException` to `Logger.e` or `Fido2Exception.BluetoothPermissionDenied` (`BluetoothHidDeviceWrapperPermissionFailureTest` passed on `0fef38a2`: 4/4).
   - **Remaining gap**: Live Android Bluetooth HID runtime/device behavior and heap cleanup on `0fef38a2` remain unverified. Rows: `U-FIDO-BT-LOG-002`, `U-FIDO-BT-TRANSPORT-LOG-001`, `U-FIDO-EXCEPTION-MESSAGE-OWNER-001`.

4. **Test-report attribution — STILL OPEN / UNSUPPORTED**
   - Crosswalk-linked `t161` XML reports are bound to prior candidate `00dfb94`, not `0fef38a2`, and retain the 5 repeated parameterized test display names across 3 suites. Local CI on `0fef38a2` is explicitly excluded as retained candidate-bound evidence.

5. **Inaccurate inventory descriptions — STILL OPEN**
   - `t168-independent-review-response-template.csv` still carries the `Fido2Initializer` `canonical_inventory_file_rationale` on 22 non-initializer rows (e.g. `U-CORE-BUILDVARIANT-ANDROID-001`, `U-PREF-DI-ANDROID-001`), and `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` still points to the removed `feature/fido2/src/macrobenchmark/.../CredentialListScrollBenchmark.kt` path (though the replacement `macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt` resolves `com.chimali.benchmark` and asserts `"Credentials Vault"`). `t168-inventory-rationale-remediation-register-20261130.md` is an author work aid only and did not refresh the canonical inventory.

6. **FIDO `hmac-secret` / signing — MITIGATED & RESOLVED IN SOURCE & HOST TESTS / E2E DEVICE UNVERIFIED**
   - **Resolved in source & host tests**: `Ctap2ResponseBuilder.kt` no longer advertises `"hmac-secret"` in `getInfo` (`extensions=[credProtect, minPinLength]`). `Ctap2GetAssertionHandler.kt` (`encodeResponse`) no longer mutates `assertion.authData` post-signing (`Ctap2GetAssertionHandlerTest`: 20/20 passed on `0fef38a2`). `GetAssertionUseCase.kt` delegates optional extension encoding to `AssertionExtensionOutputProvider.encode(...)` before signing, and `AssertionExtensionOutputProvider` fails closed (`null`) (`GetAssertionSignedAuthenticatorDataTest`: 2/2 passed; `AssertionExtensionOutputProviderTest`: 1/1 passed on `0fef38a2`).
   - **Remaining gap**: End-to-end CTAP2 device/Keystore runtime and heap evidence on `0fef38a2` remain unverified.

7. **Vault deletion behavior — RESOLVED IN SOURCE & HOST TESTS / PERSISTENCE & UI UNVERIFIED**
   - **Resolved in source & host tests**: `VaultDecider.kt` on `VaultEvent.Deleted` now copies `title = state.title.copyOf()` and `payload = state.payload.copyOf()` rather than aliasing `initialState`'s mutable arrays (`VaultDeciderTest` passed on `0fef38a2`: 6/6).
   - **Remaining gap**: Downstream Android database, Compose UI, IME, and heap erasure during vault deletion on `0fef38a2` remain unverified.
