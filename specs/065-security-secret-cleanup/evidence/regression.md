# Regression and Local CI Evidence

## Pre-removal dirty worktree execution (historical)

- **Requirement:** FR-008/009; FR-010 through FR-014; T041
- **Scope:** Actual-change focused regressions plus repository local validation. This is a dirty exploratory worktree, not a frozen product candidate.
- **Revision:** Commit `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57` plus current uncommitted changes; exact file hashes are in `source-inventory.json`.
- **Named procedure:** `SEC065-REGRESSION` and repository `tools/local-ci.ps1 -NoFix`.
- **Environment:** Windows host, repository Gradle wrapper, connected API 35 emulator `emulator-5554`; local CI compile/test work ran on host. No hosted workflow was invoked.
- **Expected and observed result:** `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.bluetooth.HidReportParserTest'` passed 19 tests. A focused rerun of `Ctap2GetAssertionMalformedSelectorTest` and `RequiredRegistrationVerificationIntegrationTest` passed after correcting mocked HID encoders to return independent packet copies. Full local CI passed KtLint, Detekt, Release lint, compile-all, unit tests, and Android Host Tests; the FIDO2 host suite completed 1,233 tests with zero failures. The script printed its explicit notice that hosted integration remains Unverified.
- **Date:** 2026-11-14
- **Limitations:** Host and local checks only; no physical-device clipboard cohort, full HPROF content/root inspection, iOS runtime, hosted integration or independent review is established. Test-report XML is retained under module `build/test-results` directories; these are generated, reproducible local outputs, not controlled raw security captures.
- **Status:** Passed (current-tree local implementation/regression scope)
- **Artifact link:** `feature/fido2/build/reports/tests/testAndroidHostTest/index.html`; `build/reports/problems/problems-report.html`; command log was observed in the current execution.

## Intermediate post-removal run (historical)

- **Requirement:** FR-001/002/008/009; T005/T031/T033/T041
- **Scope:** FIDO source rebuild and prescribed local CI after removing the unreachable legacy credential crypto services and their two direct host suites.
- **Revision:** Commit `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57` plus current uncommitted changes; current source inventory contains 632 files and 71 usage records.
- **Named procedure:** `:feature:fido2:testAndroidHostTest`; `.\tools\local-ci.ps1 -NoFix`.
- **Environment:** Windows host; Gradle 9.6.0; JDK 25 launcher. No hosted workflow was invoked.
- **Expected and observed result:** FIDO Android main/host test compilation and KSP regeneration succeeded; generated Koin Kotlin/Java source search found no legacy service classes or bindings. All 1,218 remaining FIDO host tests across 163 XML reports passed with 0 failures, errors, or skips. Local CI passed KtLint, Detekt, Release lint, Compile All, Unit Tests, and KMP Android Host Tests; the script repeated that hosted integration remains Unverified.
- **Date:** 2026-11-14
- **Limitations:** Dirty exploratory tree only; not candidate-bound. Physical clipboard cohorts, full HPROF content/root inspection, iOS runtime, hosted integration, configured destination matrix and independent review remain open. Two legacy direct-source suites (15 tests total) were removed with their classes and are not included in the current suite count.
- **Status:** Passed (current-tree local implementation/regression scope)
- **Artifact link:** `feature/fido2/build/reports/tests/testAndroidHostTest/index.html`; `feature/fido2/build/generated/ksp/android/androidMain/kotlin/org/koin/ksp/generated/`; current source inventory.

## Failure diagnosis retained

The first full host run had six failures in the two selector/registration suites because mock HID encoders returned an alias to the input response payload. Production immediately erases that payload after framing. The mock now returns `payload.copyOf()`, matching the encoder’s output ownership contract. Both suites passed focused, and the subsequent full Android Host Test stage passed.


## Current-tree regression after SEC065-CTAP-007

- **Requirement:** NFR-SEC-041; TR-AUTH-031; FR-003/004/008/009/010; T009/T012/T041
- **Scope:** Raw-CBOR extension input retention and terminal cleanup, plus repository local CI after the decoder allowlist correction.
- **Revision:** Commit `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57` plus current uncommitted changes; current source inventory has 632 files and 73 usages.
- **Named procedure:** `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.crypto.CborCodecTest'`; `.\tools\local-ci.ps1 -NoFix`.
- **Environment:** Windows host; Gradle 9.6.0; JDK 25 launcher. No hosted workflow was invoked.
- **Expected and observed result:** The raw-CBOR salt owner regression fails before the fix because `saltEnc` is discarded, then passes after adding the consumed protocol key to the decoder allowlist. The full 18-case `CborCodecTest` class passes. Local CI passes KtLint, Detekt, Release lint, Compile All, Unit Tests and KMP Android Host Tests; the current FIDO host suite has 1,220 tests across 163 XML reports, with 0 failures, errors or skips. The script explicitly leaves hosted integration Unverified.
- **Date:** 2026-11-14
- **Limitations:** Dirty exploratory tree only; not candidate-bound. Full GetAssertion lifecycle/replay, provider copies, HPROF roots, physical clipboard cohorts, iOS runtime, hosted integration and independent review remain open.
- **Status:** Passed (current-tree local implementation/regression scope)
- **Artifact link:** `evidence/ctap-extension-salt-cleanup.md`; `feature/fido2/build/reports/tests/testAndroidHostTest/index.html`; `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CborCodecTest.xml`.

## Consumer handoff regression and refreshed local CI

- **Requirement:** NFR-SEC-041; TR-AUTH-031; FR-003/004/009/010; T009/T041
- **Scope:** Decode a synthetic nested `extensions.hmac-secret.saltEnc` CBOR request; pass the resulting owner through `HmacSecretProcessor`; verify borrower readability, root-copy erasure and outer request cleanup; rerun current repository local CI.
- **Revision:** Commit `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57` plus current uncommitted worktree; not frozen.
- **Named procedure:** `HmacSecretProcessorZeroingTest.sensitive CBOR salt owner remains readable through HMAC processing then request cleanup erases it`; `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.crypto.HmacSecretProcessorZeroingTest'`; `tools/local-ci.ps1 -NoFix`.
- **Environment:** Windows 11 host; Gradle 9.6.0; JDK 25 launcher; no hosted workflow invoked.
- **Expected and observed result:** All 5 `HmacSecretProcessorZeroingTest` cases passed. The same decoded salt owner remained readable through the actual processor call and was zeroed by request cleanup; the processor-owned root copy was zeroed. Refreshed local CI passed KtLint, Detekt, Release lint, Compile All, Unit Tests and KMP Android Host Tests. Current FIDO host XML totals: 163 reports, 1,220 tests, 0 failures, 0 errors and 0 skips.
- **Date:** 2026-11-14
- **Limitations:** Host tests and local build checks only; not frozen-candidate evidence. The production `handleRaw` device path, provider/native copies, HPROF root attribution, physical clipboard matrix, iOS runtime, hosted integration and independent review remain unverified.
- **Status:** Passed (focused consumer ownership and current-tree local regression)
- **Artifact link:** `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.HmacSecretProcessorZeroingTest.xml`; `feature/fido2/build/reports/tests/testAndroidHostTest/index.html`; observed `tools/local-ci.ps1 -NoFix` command result.

## Clipboard interruption outcome and final local checks

- **Requirement:** BRD NFR-SEC-050; TR-CLIP-010; FR-006/007; T019/T021/T023/T041
- **Scope:** Record cancellation of a scheduled Android cleanup while the process remains available, ensure the Vault caller gives truthful unconfirmed feedback, and rerun the repository local checks.
- **Revision:** Commit `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57` plus current dirty worktree; not frozen.
- **Named procedure:** `:core:common:testAndroidHostTest --tests 'com.chimali.core.clipboard.AndroidClipboardManagerServiceTest'`; `:feature:vault:testDebugUnitTest --tests 'com.chimali.feature.vault.internal.VaultClipboardOwnershipTest'`; `tools/local-ci.ps1 -NoFix`.
- **Environment:** Windows host; Gradle 9.6.0; JDK 25 launcher; mocked clipboard metadata and virtual scheduler; no hosted workflow invoked.
- **Expected and observed result:** Clipboard service host suite passed 28 cases; Vault clipboard ownership suite passed with the new interrupted-outcome case. Full local CI passed KtLint, Detekt, Release lint, Compile All, Unit Tests and KMP Android Host Tests. An interrupted scheduled job records `Interrupted`, submits no clear request in the regression, and the caller says cleanup could not be confirmed.
- **Date:** 2026-11-14
- **Limitations:** Host/current-tree evidence only. Process death cannot record terminal status; physical cohorts, preview/TalkBack behavior, heap review, hosted integration and independent security review remain open.
- **Status:** Passed (focused host and current-tree local regression)
- **Artifact link:** `core/common/build/test-results/testAndroidHostTest/TEST-com.chimali.core.clipboard.AndroidClipboardManagerServiceTest.xml`; `feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultClipboardOwnershipTest.xml`; `evidence/clipboard-host.md`; local `tools/local-ci.ps1 -NoFix` result.

## Database metadata output cleanup follow-up

- **Requirement:** FR-003/004/010; SEC065-DB-007/008/009.
- **Scope:** Encrypted metadata buffers returned during PasskeyCredentialDao writes, RelyingPartyDao writes and searchable metadata migration.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.database.CredentialAuditSchemaTest' --tests 'com.chimali.fido2.data.database.SearchableMetadataMigrationTest'`.
- **Environment:** Windows host; Gradle 9.6.0; JDK 25 launcher; SQLDelight JDBC in-memory SQLite.
- **Expected and observed result:** Credential DAO audit regression passed (1 case); searchable migration suite passed (9 cases); 0 failures, errors or skipped. Each test checks that app-owned output arrays are zero after synchronous SQLDelight writes and stored rows retain independent expected bytes. The new migration assertions failed before correction for both encrypted metadata arrays.
- **Date:** 2026-11-14.
- **Limitations:** Host/JDBC evidence only. Production encrypted-driver/native copies, provider retention, persisted file behavior and heap roots remain open.
- **Status:** Passed (focused host regressions only).
- **Artifact link:** `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.database.CredentialAuditSchemaTest.xml`; `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.database.SearchableMetadataMigrationTest.xml`; `evidence/db-dao-metadata-cleanup.md`; `assessment.md#SEC065-DB-009`.

## Encrypted metadata API ownership contract

- **Requirement:** NFR-SEC-041; TR-AUTH-031; FR-003/004/010; SEC065-CRYPTO-001.
- **Scope:** Shared `EncryptedMetadataService` contract and `AesGcmEncryptedMetadataService` caller-visible array ownership.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** `:core:security:testAndroidHostTest --tests 'com.chimali.core.security.impl.AesGcmEncryptedMetadataServiceTest'`.
- **Environment:** Windows host; Gradle 9.6.0; JDK 25 launcher; JCA AES/GCM provider.
- **Expected and observed result:** All 12 tests passed with zero failures/errors/skips. New ownership case confirms plaintext/AAD/ciphertext inputs remain unchanged during calls; ciphertext and decrypted plaintext are independent arrays that can be erased separately.
- **Date:** 2026-11-14.
- **Limitations:** Host test and source-contract review only. JCA/provider internal copies, native memory and heap-root retention remain unverified.
- **Status:** Passed (scoped API/adapter ownership behavior).
- **Artifact link:** `core/security/build/test-results/testAndroidHostTest/TEST-com.chimali.core.security.impl.AesGcmEncryptedMetadataServiceTest.xml`; `assessment.md#SEC065-CRYPTO-001`; `core/security/src/commonMain/kotlin/com/chimali/core/security/api/EncryptedMetadataService.kt`.

## Unused memory utility removal

- **Requirement:** FR-002/003/009; T005/T033; SEC065-CRYPTO-002.
- **Scope:** `MemoryUtils` production reachability, misleading immutable-String cleanup helpers, and remaining CBOR protocol tests in `CryptoUtilsTest`.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** Repository-wide source reference search followed by `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.crypto.CryptoUtilsTest'`.
- **Environment:** Windows host; Gradle 9.6.0; JDK 25 launcher; KSP Android main and host-test compilation.
- **Expected and observed result:** Search found no production callers; only `CryptoUtilsTest` directly used the class. Removed the unused `@Single` utility and its memory-helper cases while retaining the CBOR shape checks. All 4 remaining `CryptoUtilsTest` cases passed; Gradle regenerated Android main KSP outputs and compiled the FIDO host-test source set.
- **Date:** 2026-11-14.
- **Limitations:** Source-reachability and host-test evidence only. Historical performance/conformance records may describe the former file; this does not assess other open FIDO memory owners or prove heap absence.
- **Status:** Passed (bounded dead-code removal).
- **Artifact link:** `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CryptoUtilsTest.xml`; `assessment.md#SEC065-CRYPTO-002`; `docs/hdk-conformance-and-enhancements-corrections.md`.

## Unused authenticator-data helper removal

- **Requirement:** FR-002/003/008/009; T005/T033; SEC065-CRYPTO-003.
- **Scope:** Production reachability of `AuthenticatorDataBuilder`, its former direct privacy test, and the actual CTAP response test path.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** Repository-wide source reference review followed by `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.crypto.CryptoUtilsTest' --tests 'com.chimali.fido2.ctap2.Ctap2ProtocolTest'`.
- **Environment:** Windows host; Gradle 9.6.0; JDK 25 launcher; KSP Android main and host-test compilation.
- **Expected and observed result:** No production FIDO call sites existed; actual CTAP handlers and `Ctap2ResponseBuilder` use separate protocol paths. Removed the unused `@Single` builder and its direct privacy test. The retained CBOR utility suite passed 4 cases and CTAP protocol suite passed 9, with zero failures/errors/skips.
- **Date:** 2026-11-14.
- **Limitations:** Source-reachability and host tests only. The prior T051 capture is historical evidence for the then-present source and does not describe current product behavior; configured runtime destination evidence for other paths remains open.
- **Status:** Passed (bounded dead-code removal and adjacent protocol regression).
- **Artifact link:** `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.CryptoUtilsTest.xml`; `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2ProtocolTest.xml`; `assessment.md#SEC065-CRYPTO-003`.

## Registration authenticator-data and signing-input cleanup

- **Requirement:** NFR-SEC-041; TR-AUTH-031; FR-003/004/010; T070; SEC065-CRYPTO-004.
- **Scope:** RP-ID hash conversion, packed self-attestation authenticator-data assembly, signer input lifecycle, and success/failure output transfer.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest'`.
- **Environment:** Windows host; Gradle 9.6.0; JDK 25 launcher; Android main and host-test compilation.
- **Expected and observed result:** All 40 cases pass. Unicode RP hash remains correct in the signed bytes, and the mock snapshots the signing input before return while the test confirms the borrowed signing-input array is all zero afterward.
- **Date:** 2026-11-14.
- **Limitations:** Application-owned buffers only. Crypto provider copies, all heap roots, and post-terminal heap state remain unverified under T015.
- **Status:** Passed (focused host regression).
- **Artifact link:** `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest.xml`; `assessment.md#SEC065-CRYPTO-004`.

The current inventory maps SEC065-CRYPTO-004 to the active registration attestation owner and its signer-input regression; this mapping does not close T005 or the broader crypto/heap boundary.

## Database integrity diagnostic class-name removal

- **Requirement:** FR-008/009; T033/T035; SEC065-LOG-038.
- **Scope:** Raw Kermit output from all `EncryptedDriverFactory.verifyIntegrity` exception catches.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** `:core:database:testDebugUnitTest --tests 'com.chimali.core.database.EncryptedDriverFactoryTest'`.
- **Environment:** Windows host; Gradle 9.6.0; JDK 25; Android debug unit-test runtime.
- **Expected and observed result:** The unique runtime class marker reached the captured raw Kermit output before correction. After replacing dynamic class names with a fixed failure label, all 9 factory tests pass and the integrity check continues to fail closed.
- **Date:** 2026-11-14.
- **Limitations:** Host source-emission evidence only; configured Android destinations and the broader diagnostic inventory remain open.
- **Status:** Passed (focused host regression).
- **Artifact link:** `core/database/build/test-results/testDebugUnitTest/TEST-com.chimali.core.database.EncryptedDriverFactoryTest.xml`; `assessment.md#SEC065-LOG-038`.

## Onboarding storage error mapping

- **Requirement:** FR-008/009; T072; SEC065-ERR-008.
- **Scope:** `IOException` handling in `OnboardingViewModel.finishOnboarding`.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** `:feature:onboarding:testDebugUnitTest`.
- **Environment:** Windows host; Gradle 9.6.0; JDK 25; Android debug unit-test runtime.
- **Expected and observed result:** A unique exception marker and synthetic private path reached `OnboardingUiState.errorMessage` before correction. The ViewModel now uses a fixed failure message; all 7 tests pass, preserving selection state and resetting `isSaving`.
- **Date:** 2026-11-14.
- **Limitations:** Focused user-facing state evidence only; other exception-to-UI owners and wider audit gates remain open.
- **Status:** Passed (focused host regression).
- **Artifact link:** `feature/onboarding/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.onboarding.presentation.viewmodel.OnboardingViewModelTest.xml`; `assessment.md#SEC065-ERR-008`.

## Vault DomainError-to-UI mapping

- **Requirement:** FR-008/009; T073; SEC065-ERR-009.
- **Scope:** All ten `DomainError.message` mappings in `VaultViewModel` UI state.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** `:feature:vault:testDebugUnitTest`.
- **Environment:** Windows host; Gradle 9.6.0; JDK 25; Android debug unit-test runtime.
- **Expected and observed result:** A unique crypto error marker and synthetic private path reached the save error state before correction. All ten branches now store fixed user-facing wording; all 89 unit tests pass, with state and mutation behavior preserved.
- **Date:** 2026-11-14.
- **Limitations:** Host UI-state evidence only; configured destinations and other error-to-UI owners remain open.
- **Status:** Passed (focused regression and full Vault unit suite).
- **Artifact link:** `feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml`; `assessment.md#SEC065-ERR-009`.

## MakeCredential deferred terminal cleanup

- **Requirement:** FR-003/010; T009/T074; SEC065-CTAP-008.
- **Scope:** Exceptional exit after publishing a registration event to `Fido2UiEventBus` and before awaiting the UI result.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerValidationTest'`.
- **Environment:** Windows host; Gradle 9.6.0; JDK 25; Android host-test runtime, real CBOR codec and event bus.
- **Expected and observed result:** A throwing synthetic keepalive callback left the registration request cached before correction. The wait block now cancels an active deferred in `finally`; event-bus completion removes the pending request, and outer request cleanup erases decoded text owners. All 23 validation cases pass.
- **Date:** 2026-11-14.
- **Limitations:** Host lifecycle behavior only; process interruption, device concurrency and heap-root evidence remain open.
- **Status:** Passed (focused host regression).
- **Artifact link:** `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerValidationTest.xml`; `assessment.md#SEC065-CTAP-008`.

## GetAssertion deferred terminal cleanup

- **Requirement:** FR-003/010; T009/T075; SEC065-CTAP-009.
- **Scope:** Exceptional exit after publishing an authentication event and before a UI result completes.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest'`.
- **Environment:** Windows host; Gradle 9.6.0; JDK 25; Android host-test runtime, real CBOR codec and event bus.
- **Expected and observed result:** A throwing synthetic keepalive callback left the authentication request cached before correction. Dispatch, callback and wait now execute inside a cleanup `try/finally` that cancels an active deferred; event-bus completion removes the pending request, and outer request cleanup erases decoded text owners. All GetAssertion handler cases pass.
- **Date:** 2026-11-14.
- **Limitations:** Host lifecycle behavior only; process interruption, device concurrency and heap-root evidence remain open.
- **Status:** Passed (focused host regression).
- **Artifact link:** `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest.xml`; `assessment.md#SEC065-CTAP-009`.

## Android clipboard label privacy

- **Requirement:** FR-006/009; T017/T076; SEC065-CLIP-ANDROID-002.
- **Scope:** Caller-controlled label metadata at the Android sensitive clipboard publication boundary.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** `:core:common:testAndroidHostTest --tests 'com.chimali.core.clipboard.AndroidClipboardManagerServiceTest'`.
- **Environment:** Windows host; Gradle 9.6.0; JDK 25; Android host-test runtime with mocked clipboard and synthetic identifying label.
- **Expected and observed result:** The synthetic label was forwarded to `ClipData.newPlainText` before correction. The adapter now uses the fixed generic `Password` label, and the regression plus all 29 service tests pass.
- **Date:** 2026-11-14.
- **Limitations:** Host publication contract only; OEM preview/UI behavior and physical Android cohorts remain open.
- **Status:** Passed (focused host regression).
- **Artifact link:** `core/common/build/test-results/testAndroidHostTest/TEST-com.chimali.core.clipboard.AndroidClipboardManagerServiceTest.xml`; `assessment.md#SEC065-CLIP-ANDROID-002`.

## Vault event-store partial-batch cleanup

- **Requirement:** FR-003/004/010; T006/T007/T077; SEC065-DB-010.
- **Scope:** Application-owned mutable `VaultEvent` title and payload arrays decoded before a later row in `getEvents` or `getEventsFrom` fails.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** `:core:data:testDebugUnitTest --tests com.chimali.core.data.eventsourcing.EventStorePartialDecodeOwnershipTest --tests com.chimali.core.data.eventsourcing.EventStoreRepositoryImplTest`.
- **Environment:** Windows host; Gradle 9.6.0; JDK 25; Android library local JVM unit-test runtime; synthetic in-memory mutable owners.
- **Expected and observed result:** The regression failed when the batch cleanup action was removed: the first decoded title/payload owners remained populated after the second row failed. With cleanup restored, both buffers are zeroed; the focused regression and all five existing repository tests pass.
- **Date:** 2026-11-14.
- **Limitations:** Does not establish SQLDelight/native driver copies, immutable UTF-8 String erasure, cancellation at every provider boundary, Android encrypted-driver behavior or heap-root absence. T005/T012/T015 remain open.
- **Status:** Passed (focused host regression; source-level application-owned arrays).
- **Artifact link:** `core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.EventStorePartialDecodeOwnershipTest.xml`; `core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.EventStoreRepositoryImplTest.xml`; `assessment.md#SEC065-DB-010`.

## Current full FIDO host suite after DAO buffer assertions

- **Requirement:** FR-003/004/010; T005/T012/T041.
- **Scope:** Complete `:feature:fido2:testAndroidHostTest` host suite and module KtLint after adding retained-array assertions for credential DAO insert/update paths.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** `:feature:fido2:testAndroidHostTest :feature:fido2:ktlintCheck`.
- **Environment:** Windows JVM host; Gradle 9.6.0; JDK 25.
- **Expected and observed result:** 1,247 tests across 166 XML reports; zero failures, errors or skips; FIDO KtLint passes.
- **Date:** 2026-11-15.
- **Limitations:** Host-only suite; Android runtime, generated SQLDelight and provider copies, native storage, heap roots, frozen-candidate review and independent review remain open.
- **Status:** Passed (current exploratory full host suite).
- **Artifact link:** `feature/fido2/build/reports/tests/testAndroidHostTest/index.html`; `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.dao.PasskeyCredentialDaoTest$InsertUpdateOperations.xml`; `feature/fido2/build/reports/ktlint/`; `evidence/evidence-validation.md`.

## Paired-device ViewModel replay cleanup

- **Requirement:** FR-003/010; NFR-SEC-041; T005/T006/T015/T027/T041; SEC065-FIDO-005.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** Focused `PairedDevicesViewModelOwnershipTest`; full `:feature:fido2:testAndroidHostTest :feature:fido2:ktlintCheck`.
- **Environment:** Windows JVM host; Gradle 9.6.0; JDK 25; synthetic data.
- **Observed:** Focused 2 tests pass. Full suite: 1,250 tests / 167 XML reports; zero failures, errors or skips; KtLint passes.
- **Date:** 2026-11-15.
- **Limitations:** No device run; Android UI collectors, database/native copies, immutable String lifetime, backup/deleted-page behavior, heap roots and candidate freeze remain open.
- **Status:** Passed for source/host scope only.
- **Artifacts:** `evidence/paired-device-viewmodel-replay-owner-cleanup.md`; focused XML report; full host HTML report; `evidence/index.md`.

## Paired-device ViewModel replay cleanup

- **Requirement:** FR-003/010; NFR-SEC-041; T005/T006/T015/T027/T041; SEC065-FIDO-005.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** Focused `PairedDevicesViewModelOwnershipTest`; full `:feature:fido2:testAndroidHostTest :feature:fido2:ktlintCheck`.
- **Environment:** Windows JVM host; Gradle 9.6.0; JDK 25; synthetic data.
- **Observed:** Focused 2 tests pass. Full suite: 1,250 tests / 167 XML reports; zero failures, errors or skips; KtLint passes.
- **Date:** 2026-11-15.
- **Limitations:** No device run; Android UI collectors, database/native copies, immutable String lifetime, backup/deleted-page behavior, heap roots and candidate freeze remain open.
- **Status:** Passed for source/host scope only.
- **Artifacts:** `evidence/paired-device-viewmodel-replay-owner-cleanup.md`; focused XML report; full host HTML report; `evidence/index.md`.

## Paired-device ViewModel replay cleanup

- **Requirement:** FR-003/010; NFR-SEC-041; T005/T006/T015/T027/T041; SEC065-FIDO-005.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** Focused `PairedDevicesViewModelOwnershipTest`; full `:feature:fido2:testAndroidHostTest :feature:fido2:ktlintCheck`.
- **Environment:** Windows JVM host; Gradle 9.6.0; JDK 25; synthetic data.
- **Observed:** Focused 2 tests pass. Full suite: 1,250 tests / 167 XML reports; zero failures, errors or skips; KtLint passes.
- **Date:** 2026-11-15.
- **Limitations:** No device run; Android UI collectors, database/native copies, immutable String lifetime, backup/deleted-page behavior, heap roots and candidate freeze remain open.
- **Status:** Passed for source/host scope only.
- **Artifacts:** `evidence/paired-device-viewmodel-replay-owner-cleanup.md`; focused XML report; full host HTML report; `evidence/index.md`.

## Vault payload copy ownership

- **Requirement:** FR-VAULT-026; FR-003/010; NFR-SEC-041; T005/T006/T012/T015/T027/T041; SEC065-VAULT-005.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** Test-first `PayloadCopyOwnershipTest`; full `:feature:vault:testDebugUnitTest :feature:vault:ktlintCheck`.
- **Environment:** Windows JVM host; Gradle 9.6.0; JDK 25; synthetic data.
- **Observed:** Two new copy-isolation regressions fail before the fix and pass afterward. Full suite: 93 tests / 21 reports; zero failures, errors or skips; KtLint passes.
- **Date:** 2026-11-15.
- **Limitations:** No Android device run; Compose/IME snapshots, provider/native copies, heap roots and candidate freeze remain open.
- **Status:** Passed for source/host copy isolation only.
- **Artifacts:** `evidence/vault-payload-copy-owner-isolation.md`; focused XML; full Vault HTML report; `evidence/index.md`.

$1015.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** Focused `HidReportParserTest`, `CtapHidRequestOwnerTest`, `CtapHidCommandDispatcherPrivacyTest`, `BluetoothHidTransportSessionGenerationTest`; full `:feature:fido2:testAndroidHostTest :feature:fido2:ktlintCheck`.
- **Environment:** Windows JVM host; Gradle 9.6.0; JDK 25; synthetic transport fixtures.
- **Observed:** Focused classes pass 28 total cases (19+4+4+1). Full suite: 1,250 tests / 167 reports; zero failures, errors or skips; KtLint passes.
- **Date:** 2026-11-15.
- **Limitations:** No Android/physical Bluetooth run; already-framed HID packet arrays, platform copies, OS retention, heap roots and candidate freeze remain open.
- **Status:** Passed for source/host owner scope only.
- **Artifacts:** `evidence/ctaphid-channel-owner-cleanup.md`; focused XML reports; full FIDO HTML report; `evidence/index.md`.

## Sensitive text failure cleanup and complete FIDO rerun

- **Requirement:** FR-004/010; NFR-SEC-041; TR-AUTH-031; T012/T015; SEC065-CTAP-010.
- **Revision:** Dirty exploratory worktree based on `78812e4d0a2d4ff422e03cd71611d6eb4ab4c57`; not frozen.
- **Named procedure:** Test-first changing-length regression in `SensitiveCredentialTextTest`, followed by `:feature:fido2:testAndroidHostTest :feature:fido2:ktlintCheck`.
- **Environment:** Windows JVM host; Gradle 9.6.0; JDK 25; synthetic mutable character source and destination.
- **Observed:** The regression failed before correction because source-length validation bypassed the destination cleanup handler. Validation now runs inside the guarded block. All five focused cases pass; the complete FIDO suite passes 1,251 tests across 167 reports, zero failures/errors/skips, and KtLint passes.
- **Date:** 2026-11-15.
- **Limitations:** Host/source evidence only. Other conversion boundaries, immutable values, provider/runtime copies, heap roots and frozen candidate remain open.
- **Status:** Passed for the bounded mutable-copy cleanup behavior.
- **Artifacts:** `evidence/ctap-sensitive-text-length-failure-cleanup.md`; focused XML; full FIDO XML/HTML reports; FIDO KtLint report.
## SEC065-CTAP-013 — Remove unused immutable UserId conversion

- **Finding:** An unused public `SensitiveCredentialText.toUserId()` projected owner contents into an immutable String-backed value without any production caller.
- **Test-first evidence:** Added an API-absence assertion that detects Kotlin-mangled inline-return method names. It failed before source correction. Removed the method/import and changed the one host-test fixture to construct its synthetic UserId explicitly at its test boundary.
- **Commands:** `:feature:fido2:testAndroidHostTest --tests com.chimali.fido2.domain.model.SensitiveCredentialTextTest --tests com.chimali.fido2.data.repository.CredentialRepositoryImplTest`; `:feature:fido2:ktlintCheck`; full `:feature:fido2:testAndroidHostTest`.
- **Results:** Focused classes passed 6/6 and 9/9 with KtLint passing. Full FIDO host suite passed 1,261 tests across 167 XML reports, zero failures/errors/skips.
- **Limits:** Required RpId immutable compatibility projection, provider/native/runtime copies, remaining ownership inventory and heap roots are open. This exploratory run is not frozen-candidate evidence.
- **Evidence:** `evidence/sensitive-text-unused-userid-conversion-removal.md`; test results linked in `evidence/index.md`.

## SEC065-CORE-030 — UserId generic diagnostic redaction

- **Requirement:** FR-009/010; NFR-SEC-041; TR-AUTH-031; T005/T033/T035.
- **Test-first behavior:** A new synthetic-marker regression failed before adding the fixed `UserId([redacted])` override; explicit `.value` access remains unchanged.
- **Verification:** `:core:domain:allTests :core:domain:ktlintCheck`; 92 tests across 16 reports, zero failures/errors/skips. Full FIDO host suite passes 1,261 tests across 167 reports, zero failures/errors/skips; FIDO KtLint passes.
- **Limits:** Explicit value consumers, configured diagnostic capture, Kotlin/Native behavior, provider/runtime String copies and heap roots remain open.
- **Evidence:** `evidence/userid-diagnostic-redaction.md`; `core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.valueobject.UserIdPrivacyTest.xml`.

## SEC065-ERR-016 — Vault aggregate retry error cause discard

- **Requirement:** FR-009/010; NFR-SEC-041; TR-AUTH-031; T005/T033/T035.
- **Test-first behavior:** The retry-exhaustion regression used a synthetic database-error marker and failed before the raw exception was discarded.
- **Verification:** `:core:data:testDebugUnitTest --tests com.chimali.core.data.eventsourcing.VaultAggregateServiceImplTest :core:data:ktlintCheck`; 14 tests passed, zero failures/errors/skips; KtLint passed.
- **Limits:** Covers only append retry exhaustion. Earlier state-read errors, other exception translations, configured destinations, provider/native copies and heap roots remain open. Exploratory worktree only.
- **Evidence:** `evidence/vault-aggregate-retry-error-cause-discard.md`; `core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.VaultAggregateServiceImplTest.xml`.

## SEC065-ERR-017 — Vault event repository cause discard

- **Requirement:** FR-009/010; NFR-SEC-041; TR-AUTH-031; T005/T033/T035.
- **Test-first behavior:** A synthetic parser marker injected through the event read path caused the new fixed-message/no-cause assertion to fail before the adapter correction.
- **Verification:** `:core:data:testDebugUnitTest --tests com.chimali.core.data.eventsourcing.EventStoreRepositoryImplTest :core:data:ktlintCheck`; eight focused tests pass after correction. Full `core:data` results are recorded after the suite refresh.
- **Limits:** Snapshot adapter, unchecked provider failures, configured destinations, SQLDelight/native copies and heap roots remain open. Exploratory worktree only.
- **Evidence:** `evidence/vault-event-repository-cause-discard.md`; `core/data/build/test-results/testDebugUnitTest/TEST-com.chimali.core.data.eventsourcing.EventStoreRepositoryImplTest.xml`.

## SEC065-ERR-018 — Vault snapshot repository cause discard

- **Requirement:** FR-009/010; NFR-SEC-041; TR-AUTH-031; T005/T033/T035.
- **Test-first behavior:** Synthetic encryption/decode markers made the new fixed-message/cause-free result assertions fail before correction.
- **Verification:** `:core:data:testDebugUnitTest :core:data:ktlintCheck`; 48 tests across 9 XML reports pass, zero failures/errors/skips. `SnapshotRepositoryImplTest` passes six cases; snapshot buffer-owner tests pass with sanitized failures and erasure assertions.
- **Limits:** Source/host only. JDBC/native copies, configured diagnostic destinations, heap roots and frozen candidate remain open.
- **Evidence:** `evidence/vault-snapshot-repository-cause-discard.md`; snapshot and buffer-owner XML reports.

## Full local CI after exception-sanitization lint corrections

- **Verification:** `pwsh -NoProfile -File tools/local-ci.ps1 -NoFix` passed KtLint, Detekt, release lint, compile-all, unit tests, and configured KMP Android host tests. The host suites produced 1,475 passing tests across 205 XML reports with zero failures/errors/skips.
- **Code quality correction:** added file-scoped, rationale-bearing suppressions for intentional raw-cause discard in Vault event/snapshot repositories; refactored Passkey aggregate cancellation-result handling through a nullable helper, preserving cancellation propagation while satisfying Detekt; localized the existing large aggregate test class suppression with its shared-fixture rationale.
- **Evidence:** the focused aggregate regression report is linked from `evidence/index.md`. This is local host evidence for a dirty exploratory tree; it does not establish hosted integration, physical cohorts, heap/provider behavior, candidate freeze or independent release review.

## SEC065-ERR-021 — Credential ID decoder cause discard

- **Requirement:** FR-009/010; NFR-SEC-041; TR-AUTH-031; T005/T012/T033/T035.
- **Test-first behavior:** `CredentialIdTest.malformed encoded credential identifier does not retain decoder failure` failed before correction because malformed Base64URL decoding retained the lower-level exception as the public error cause. The decoder now exposes fixed validation text without the cause.
- **Verification:** `:core:domain:allTests :core:domain:ktlintCheck` passes 93 common-domain host tests across 16 XML reports with zero failures/errors/skips. The full `:feature:fido2:testAndroidHostTest :feature:fido2:ktlintCheck` run passes 1,265 tests across 167 XML reports with zero failures/errors/skips.
- **Limits:** Host/source only. Downstream diagnostic destinations, native/provider behavior, immutable encoded ID lifetime and heap retention remain open.
- **Evidence:** `evidence/credential-id-decoder-cause-discard.md`; `core/domain/build/test-results/testAndroidHostTest/TEST-com.chimali.core.domain.valueobject.CredentialIdTest.xml`; FIDO suite report set linked in the evidence index.

## SEC065-ERR-022 — Registration challenge decoder cause discard

- **Requirement:** FR-009/010; NFR-SEC-041; TR-AUTH-031; T005/T012/T033/T035.
- **Test-first behavior:** `MakeCredentialOptionsTest.malformed base64 challenge does not retain decoder failure` failed before correction because malformed Base64 retained the lower-level decoder exception as its cause. The decoder now exposes only fixed validation text.
- **Verification:** Focused FIDO host test and KtLint passed. Full FIDO host suite passes 1,266 tests across 167 XML reports with zero failures/errors/skips; KtLint and Detekt pass.
- **Limits:** Host/source only. Native/provider behavior, configured diagnostic destinations, immutable challenge Strings and heap retention remain open.
- **Evidence:** `evidence/make-credential-challenge-cause-discard.md`; `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.domain.model.MakeCredentialOptionsTest.xml`; full suite report set.

## SEC065-ERR-023 — Relying Party repository DAO failure cause discard

- **Requirement:** FR-009/010; NFR-SEC-041; TR-AUTH-031; T005/T033/T035.
- **Test-first behavior:** A synthetic DAO marker regression for save, delete and count-update failed before correction because `Result.failure` retained the raw exception message. Ordinary `Exception` failures now return fixed cause-free error text; cancellation still propagates and fatal `Error`s are not swallowed.
- **Verification:** The focused `RelyingPartyRepositoryFlowOwnershipTest` passes all six cases. Full FIDO host suite passes 1,267 tests across 167 XML reports with zero failures/errors/skips; KtLint and Detekt pass.
- **Limits:** Host/source only. Provider internals, production caller reachability, configured diagnostic destinations and heap behavior remain open.
- **Evidence:** `evidence/relying-party-repository-error-cause-discard.md`; `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.repository.RelyingPartyRepositoryFlowOwnershipTest.xml`; full suite report set.

## SEC065-ERR-024 — Passkey storage result cause discard

- **Requirement:** FR-009/010; NFR-SEC-041; TR-AUTH-031; T005/T033/T035.
- **Test-first behavior:** The existing storage-result regression failed before correction because a synthetic exception was returned with its raw message. `captureStorageResult` now maps ordinary exceptions to fixed cause-free failure text, rethrows cancellation, and does not catch fatal `Error`s.
- **Verification:** Focused Passkey event-storage and replay suites pass 18 and 4 tests. Full FIDO host suite passes 1,267 tests across 167 XML reports, zero failures/errors/skips; KtLint and Detekt pass.
- **Limits:** Host/source only. SQL/provider internals, direct caller reachability, configured diagnostic destinations and heap behavior remain open.
- **Evidence:** `evidence/passkey-storage-error-cause-discard.md`; `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventStorageOwnershipTest.xml`; full suite report set.

## SEC065-ERR-025 — Transport preference I/O cause removal

- **Requirement:** FR-009/010; FR-BT-SEL-010/020/050; TR-BT-SEL-010/020; NFR-SEC-041; T005/T033/T035.
- **Test-first behavior:** Read/write assertions failed before correction because the result variants retained original `IOException`s. The repository now returns cause-free `ReadError`/`WriteError` singleton objects for observed-flow, read and write failures; UI and process-selection behavior remains a fixed status.
- **Verification:** `TransportPreferenceRepositoryTest` 11, `TransportSettingsViewModelTest` 9, and `ProcessTransportSelectionRecoveryTest` 4 pass. The full FIDO host suite passes 1,268 tests across 167 reports with zero failures/errors/skips; KtLint and Detekt pass.
- **Limits:** Android host/source only. Other settings storage operations, configured diagnostics, provider internals, heap behavior and frozen-candidate reconciliation remain open.
- **Evidence:** `evidence/transport-preference-error-cause-removal.md`; three focused XML reports linked in `evidence/index.md`.



### SEC065-ERR-026 — Fatal Errors propagate through shared result wrappers

Added synthetic `AssertionError` regressions for both `functionalCatching` and `runCatchingOutcome`. Red-before, both tests failed because the helpers wrapped the fatal error and the mapped helper invoked its callback. After correction, the four-case `FunctionalCatchingPrivacyTest` passes; the complete Core Common host suite passes 47/9 reports and Core Common KtLint/Detekt pass. The full FIDO host suite passes 1,268/167 reports, including the `PublicKeyDecoder` downstream owner class (7 cases); FIDO KtLint/Detekt pass.

## Candidate-bound regression refresh — freeze candidate 49e37f60 (2026-11-20)

Executed against the frozen candidate content: freeze commit `49e37f606c08dd51a899d4728ce23052334c608a` (tree `46c871e56b4a99f075c1e6426fd320af2512e9d3`); run at HEAD `da5d86bedbe51a84d6136d3444f9d769f536c711`, whose diff to the candidate is confined to five `specs/065-security-secret-cleanup` documentation files — every compiled/test input is byte-identical to the candidate.

Commands and results:

- `pwsh -NoProfile -File tools/local-ci.ps1 -NoFix` (JAVA_HOME `jdk-25.0.5.102-hotspot`): PASS — Ktlint Check 2.66s, Detekt 17.07s, Lint Release 1.48s, Compile All 1.45s, Unit Tests 1.53s, KMP Android Host Tests 1.35s; pipeline completed in 25.62s. Tasks reported UP-TO-DATE against identical inputs.
- Forced rerun for fresh candidate-bound signal: `./gradlew --console=plain test :core:common:testAndroidHostTest :core:security:testAndroidHostTest :core:domain:testAndroidHostTest :feature:fido2:testAndroidHostTest :feature:vault:testDebugUnitTest :core:data:testDebugUnitTest :core:database:testDebugUnitTest --rerun-tasks` — BUILD SUCCESSFUL in 2m54s, 346 tasks executed (none up-to-date).
- Aggregated XML results across all module `build/test-results`: **262 suites, 1,770 tests, 0 failures, 0 errors, 0 skipped** — identical total to the exploratory sweep, now executed against the frozen candidate.

Scope and limits: host/JVM unit and Android-host-test results only. This does not cover connected-device instrumentation (androidTest/androidDeviceTest), the diagnostic/clipboardAudit/heapAudit source sets, iOS targets, physical-device behavior, heap captures, or hosted CI. Those remain governed by their own evidence records; integration acceptance remains Unverified per the local-CI notice.
## T117–T119 clipboard receipt convergence — 2026-11-22

The Android and iOS receipt adapters now serialize receipt admission/status insertion with acknowledgement, abandonment and custodian transfer. Confirmed Android supersession drops old publication metadata with its token and job. A scheduled Android clear exception after a matching readable ownership check produces the sanitized terminal `ClearRejected` state; the vault ViewModel displays cleanup-unconfirmed feedback and acknowledges that receipt. The platform call is not represented as verified clipboard removal.

- **Invocation:** `./gradlew :core:common:testAndroidHostTest :core:common:ktlintCheck :feature:vault:testDebugUnitTest :feature:vault:ktlintCheck`.
- **Result:** BUILD SUCCESSFUL; 30 Core Common Android host clipboard tests passed with zero failures/errors/skips; vault ViewModel unit tests and both modules' KtLint checks passed.
- **Focused coverage:** publication interleaved with acknowledgement preserves the removed old receipt, the new pending receipt and capacity; repeated-copy deadline behavior remains covered; rejected clear is distinct from unreadable ownership, one-shot and acknowledged; caller feedback does not claim removal.
- **Evidence:** `evidence/clipboard-receipt-races-and-rejection-20261122.md` and its evidence-index row.
- **Limits:** exploratory worktree based on the earlier frozen candidate; source edits are not candidate-bound. iOS native runtime and physical Android reruns were not performed. New candidate and review required.

## T123 applicable coverage-gate disposition — 2026-11-22

The exact frozen candidate `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774` was available in a clean detached worktree. It descends from the accepted Feature 058 target `f1fd56baf8641cea99edc7fafa8725fdda21044c`, resolved from the trusted `swe/coverage-evidence` baseline index. The connected API 35 x86_64 emulator (`emulator-5554`) met the coverage device profile. To preserve the installed SDK, Platform Tools 37.0.1 were downloaded to an isolated temporary SDK and SHA-1 checked against the package metadata (`E03E78B1D80B396F1C3358E31251CB31740E1110`); the pinned JetBrains JDK 21 and Gradle 9.6.0 host checks passed.

The exact capture was invoked with `tools/coverage/capture.ps1 -RepositoryRoot <clean-3b-worktree> -SourceRevision 3b349c903db7fa495133d29e71d9ebc802980ef0 -Purpose Candidate -TargetRevision f1fd56baf8641cea99edc7fafa8725fdda21044c -HarnessRoot <same-clean-3b-worktree> -DeviceSerial emulator-5554 -OutputRoot D:\octav\coverage-evidence\065`. Before the device was modified or coverage tests ran, the required APK preparation failed in `tools/hdk-coverage.init.gradle:157`: five app roots are unconfigured in the frozen coverage policy: `src/androidTestDiagnosticDebug/kotlin`, `src/androidTestDiagnosticRelease/kotlin`, `src/clipboardAudit/java`, `src/clipboardAuditMinified/java`, and `src/heapAudit/java`. The capture run ID was `9e9822fd-2026-4e79-9391-7b5bd285f100`; it produced no report bundle or coverage artifact to hash. This is an incomplete preflight, not a passing or failing measured coverage result.

The hosted execution waiver remains in force: hosted enforcement/publication remain Unverified and the disabled runner was not reactivated. T123 remains open because the frozen harness/policy does not account for the five source roots and no complete JaCoCo workload or result bundle was produced. A harness/policy change would need a separately assessed identity; this record does not alter the frozen candidate or claim that coverage gates passed.

**Policy-guard follow-up:** To determine whether the five audit/test roots could be excluded without changing the measured product source, a temporary harness worktree at commit `a925fb38d312fa91f8996769f54f7c1faad90bed` added those five names to `production_inventory_rules.excluded_source_sets`; the configured production roots, thresholds and workloads were unchanged. The repository local-CI pre-commit hook passed for that isolated harness commit. Capture run `c8ad36df-96bc-4e29-8ed6-0a32ab2d21dd` then failed before APK preparation or device modification at `hdk-coverage.init.gradle:110`: its authoritative-policy guard requires `excluded_source_sets` to equal the reviewed value. No test or coverage metric was produced. This confirms the temporary policy workaround is not accepted by the current harness; a reviewed harness/policy update and new capture identity are required. The product candidate remains unchanged.

## T122 candidate-bound diagnostic reconciliation — 2026-11-22

- **Candidate:** `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`, clean detached checkout.
- **Source/build comparison:** Candidate inventory rows linked to diagnostic/error findings cover 141 usage records and 137 paths. Their candidate source hashes and exact 262→3b byte-identity results are in `evidence/diagnostic-reconciliation-candidate-3b349c-20261122.md`. Four app/FIDO build and ProGuard configuration paths are unchanged. The separate clipboard audit activity delta is not a diagnostic emitter. This establishes source/build identity only; earlier physical probe APK hashes are not treated as candidate-3b APK proof.
- **Exact host invocation:** `:feature:fido2:testAndroidHostTest --tests '*PrivacyLogScrubberTest' --tests '*LocalCrashReportingLogWriterTest' --tests '*DiagnosticEmissionPrivacyTest' --tests '*BaselineMeasurementsPrivacyTest' :app:testShrunkDebugUnitTest --tests 'com.chimali.MainActivityPermissionDiagnosticTest' --console=plain --no-daemon --rerun-tasks`.
- **Environment/result:** Windows; Gradle 9.6.0; JetBrains JDK 21; Android SDK 37 pinned components. BUILD SUCCESSFUL; 30 tests across six XML reports; zero failures/errors/skips. The report lists each XML SHA-256.
- **Device scope update:** A later release-derived `diagnosticRelease` probe was built from the same clean frozen candidate worktree and run on a newly created API 35 AVD, the existing API 35 AVD, the Mi A2 API 29, and the connected Moto G Stylus API 33. The exact APK hashes, per-device XMLs, results and limitations are recorded in `evidence/diagnostic-output-candidate-3b349c-20261122.md`. The connected Gradle task selected all attached devices, so the three pre-existing devices were also reached; no normal `com.chimali` package was replaced or cleared, and no isolated diagnostic package remained installed afterward.
- **Device probe result:** The configured-writer redaction plus rotation/fallback instrumentation passed 2/2 on the new API 35 AVD, existing API 35 AVD and Mi A2 API 29. On Moto API 33, rotation/fallback passed but the configured-writer case failed because its broad Logcat filter matched an `adbd` instrumentation-command line containing the synthetic arguments. This is inconclusive for app-emitted Logcat output; no app-log leak is established. The synthetic-only `adbd` line is retained. Direct performance Logcat probes ran only on the new API 35 AVD and Mi A2 API 29 using serial-scoped ADB commands; both passed 1/1, and each process-filtered output omitted raw, Base64 and hex synthetic packet values. T122 remains open for an isolated Moto confirmation, the harness false-positive correction, remaining emitter/destination cases, and iOS output.
- **Disposition:** Candidate-bound host source checks, configured-writer/rotation/fallback device probes, and two isolated direct performance sink probes are recorded. The Moto assertion remains Unverified; other direct/per-emitter destinations, remaining failure paths, iOS output and full T122 reconciliation remain open.

## T127/T128 — Clipboard controller classification and ownership-token reservation recovery

- **Scope:** Feature 065 Phase 11 tasks T127 (F065-C11-01) and T128 (F065-C11-02), implemented in the current local worktree. No refreshed candidate was built or claimed.
- **T127 behavior:** The controller uses an explicit case classifier for scheduled attempts, clipboard replacement, app switching and locked/sleep observations. `ClearRejected` is emitted as its own observed status and a separate `clearRejectedAttemptObserved` field; independent clipboard observation remains recorded in its own field. A replacement case is successful only for `SkippedReplaced` plus independent `replaced` observation. Synthetic classifier checks cover expected success, rejected clear, mismatched replacement, app-switch ownership skip and locked/sleep interruption.
- **T128 regression:** Synthetic ownership-token source failures after a prior admitted copy return a sanitized `ClipboardError.CopyFailed`, publish nothing and release only the failed reservation. Cancellation propagates and releases the reservation. Both cases verify the original copy remains pending through 29,999 ms, reaches its existing 30,000 ms deadline, and a subsequent copy can use the freed receipt capacity.
- **Verification:** `:core:common:testAndroidHostTest :core:common:ktlintCheck` passed on 2026-11-22; 50 Android host tests passed with zero failures. The PowerShell synthetic controller classification checks passed.
- **Limits:** Host and controller classification checks only. This entry is not refreshed-candidate, connected-device, physical-device, heap, provider/native-erasure or release-acceptance evidence.

## T129–T132 — Clipboard execution outcomes and timing

- **T129:** The observer accepts `ClearRejected` and `Interrupted` as distinct terminal outcomes, applies deadline checks to callback timing, permits interruption before the scheduled deadline, and preserves the target outcome plus independent observation in failure records. Replacement is only classified as a successful ownership skip when the target reports `SkippedReplaced` and the observer reports `replaced`. Synthetic classification and timing inputs cover clear rejection, early interruption, early clear, event ordering and missing timing.
- **T130:** Android keeps the published copy's guarded 30-second cleanup when postpublication ownership metadata reading throws cancellation. Custody is transferred and cancellation propagates. The host regression verifies reservation retention, no early clear, cleanup at the existing deadline, and admission after terminal cleanup.
- **T131:** iOS now maps ownership read exceptions to `SkippedOwnershipUnavailable` and clear-write exceptions after matching ownership to `ClearRejected`. Cancellation still propagates. The local Windows environment does not provide an iOS simulator runtime, so native pasteboard behavior was not executed.
- **T132:** Android cleanup status carries monotonic callback, ownership-check and clear-attempt times. The audit target records those beside collector observation time. The controller verifies ordering and deadline against callback time, with missing timing explicitly marked unavailable. Host assertions verify schedule timing and event ordering.
- **Verification:** 33 Android clipboard host tests pass with zero failures, `:core:common:ktlintCheck` passes, synthetic PowerShell controller classification/timing checks pass, and the iOS simulator compile task completes as up-to-date in this environment.
- **Clipboard JSON storage:** The nine API 29 physical clipboard reports are small text evidence files stored as ordinary Git blobs; their recorded SHA-256 values are unchanged.
- **Limits:** No device run, candidate refresh, iOS simulator runtime, or release acceptance is claimed.

## T133–T135 — Clipboard audit disposition and postpublication custody regression

- **T133/T134 controller behavior:** The observation runner validates the run ID, generation and scheduled deadline against the ready receipt before interpreting execution timing. Clear outcomes require callback, ownership-check and clear-attempt timestamps; ownership skips require callback and ownership-check timestamps and no clear-attempt timestamp. Missing/inconsistent timing is recorded as Unverified for timing assertions; early non-interruption callbacks and invalid ordering produce Failed. Rejected and interrupted outcomes proceed to independent clipboard observation, including repeat-copy. App-switch with only a surviving marker and no terminal receipt is Unverified. The emitted audit disposition carries the target outcome, independent observation or explicit observation failure, timing verification and status.
- **Synthetic controller checks:** The shared receipt-to-audit-disposition path covers a complete rejected clear, early interruption, early clear failure, missing observer output, replacement mismatch and missing timing. Receipt-identity checks reject run, generation and deadline mismatches. Existing historical device records are unchanged.
- **T135 regression:** A confirmed predecessor is scheduled at t=0; a later publication at t=5 seconds encounters cancellation during ownership readback. The test verifies no clear at the predecessor's original 30-second deadline, a `SkippedReplaced` predecessor receipt, the custodian's clear at the new receipt's t=35-second deadline, and later copy admission.
- **Verification:** `:core:common:testAndroidHostTest :core:common:ktlintCheck` passed on 2026-11-22 (51 Android host tests, zero failures); PowerShell classifier/timing/audit self-checks passed; the observation runner parsed successfully.
- **Limits:** Synthetic controller and host evidence only. No refreshed candidate, connected-device rerun or release acceptance is claimed.

## T136–T139 — Controller audit records and deadline boundary checks

- **T136:** The controller disposition retains the complete target receipt and observer record in normal and failure output. Catch-path receipt identity is checked before timing evaluation, and identity failures remain behavior failures. The disposition preserves separate execution timing, observer timing, explicit observer failure, classification and failure flags.
- **T137:** Timing checks now report demonstrable early callbacks and inconsistent event ordering as Failed even when other timestamps are absent. Incomplete timing without a proven contradiction remains Unverified. Synthetic cases cover early-plus-missing fields, out-of-order-plus-missing fields and early interruption.
- **T138:** Repeat-copy proceeds to independent observation after rejected or interrupted cleanup. Those outcomes retain the observed marker or other observer result. A submitted clear passes only when the observer independently reports absence. Synthetic classifications cover rejected/interrupted with a surviving marker and submitted clear with both surviving and absent markers.
- **T139:** The Android postpublication cancellation regression verifies the custodian receipt remains pending with no clear at one millisecond before its deadline, then confirms cleanup at the deadline and later copy admission.
- **Verification:** PowerShell synthetic classification, timing and audit checks passed. The runner parses successfully. `:core:common:testAndroidHostTest :core:common:ktlintCheck` passed with 51 Android host tests and zero failures.
- **Limits:** Controller checks and Android host tests only. No refreshed candidate, physical device rerun or release acceptance is claimed.

## T140–T142 — Failure precedence and serialized controller evidence

- **T140:** Failure records now retain `behaviorFailure`; repeat-copy verifies the predecessor run, generation, scheduled deadline and supersession outcome. A demonstrated timing violation remains Failed when the observer also fails, while observer failure without a demonstrated behavior violation remains Unverified.
- **T141:** Ownership skips with any recorded clear timestamp are Failed. Timestamp ordering is compared only when both events are present; incomplete timing without a contradiction stays Unverified.
- **T142:** Synthetic cases serialize and parse the audit record and verify the full target receipt, observer record, observation failure, failure code, timing disposition, status and behavior failure flag. Coverage includes repeat-copy rejection/interruption with retained marker, submitted clear with absent/present marker, early timing violation with missing observer, and invalid ordering.
- **Verification:** PowerShell synthetic classification/timing/serialized-record checks and runner syntax parsing passed. `:core:common:testAndroidHostTest :core:common:ktlintCheck` passed.
- **Limits:** Synthetic and host checks only. No refreshed candidate or physical-device evidence was produced.

## T122 — Vault repository diagnostic host probe — 2026-11-23

- On frozen candidate `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`, `:feature:vault:testDebugUnitTest --tests 'com.chimali.feature.vault.internal.VaultRepositoryDiagnosticsPrivacyTest'` passed 1/1 on the JVM host.
- The synthetic aggregate-failure test confirms the candidate `VaultRepositoryImpl` path does not include the synthetic item ID or exception content in the in-memory Kermit capture or returned error. The XML report is retained in `evidence/candidate-3b-t122-host-results-20261123/` and its digest is recorded in the T122 evidence note and index.
- This narrows one source path from Unverified to Host-only, limited. It does not establish production Android destination output, remaining VaultRepositoryImpl branches, or T122 completion.
- `:core:common:testAndroidHostTest --tests 'com.chimali.core.common.BuildVariantPrivacyTest'` also passed 1/1 on the exact candidate. Its synthetic reflection-failure cases omitted exception detail and invocation marker from captured Kermit messages and attached no throwable. Evidence is retained in `evidence/t122-buildvariant-host-candidate-3b349c-20261123.md`; configured Android destination output remains Unverified.
- The exact-candidate FIDO host suite retained a 43/43 passing `BluetoothHidCallbackCoordinatorTest` report. Its source-specific tests omit paired-device addresses, callback identifiers, platform-state values, and synthetic adapter/permission exception details from captured Kermit messages. The coordinator and `BluetoothAdapterStateWaiter` dispositions are now Host-only, limited; the test uses in-memory writers, so configured Android destinations and physical Bluetooth behavior remain Unverified. See `evidence/t122-bluetooth-callback-diagnostics-host-candidate-3b349c-20261123.md`.
- The exact-candidate FIDO host suite also retained a 4/4 `LatencyProfilerUserWindowTest` report. Its writer capture observes a fixed enum label and fixed unmatched-start warning; the test's marker variable is unused and is not counted as a redaction assertion. Actual Android destination routing remains Unverified. See `evidence/t122-latency-profiler-host-candidate-3b349c-20261123.md`.
- A temporary candidate-bound host harness called `AndroidLookupTraceEventSink` with a synthetic process UUID and numeric cookies. It passed 1/1 and captured the exact mapping and terminal fields through an in-memory Kermit writer; the harness and XML are retained in the T122 evidence note. The process UUID is created by `BaselineMeasurements` and is not credential/RP/wallet material. Android Logcat and on-device async trace routing remain Unverified.
- A second temporary probe ran on the isolated API 35 AOSP candidate AVD with `PrivacyScrubbingLogWriter(LogcatWriter())`. It passed 1/1 and the per-test Logcat capture observed the exact mapping and terminal events under tag `Fido2`. This verifies the scoped Android Logcat route for those two events; `Fido2Initializer` wiring, release-mode file routing and async trace callbacks remain Unverified. The candidate worktree was restored clean, and the AVD has no Chimali test package left installed. See `evidence/t122-lookup-trace-sink-device-api35-candidate-3b349c-20261123.md`.
- A temporary exact-candidate host probe for `Fido2CryptoService` passed 1/1: synthetic provider failures through key-generation and signing produced only fixed operation labels in the captured writer, without exception content or throwable. The test source/XML and scope limits are in `evidence/t122-fido-crypto-service-host-candidate-3b349c-20261123.md`; Android destinations remain Unverified.
- A temporary exact-candidate host probe for `HmacSecretProcessor` passed 1/1: the successful hmac-secret diagnostic exposed only the 32-byte output length; synthetic credential ID, key/salt/output hex or Base64 and throwable were absent from the captured writer. Its test source/XML and limits are in `evidence/t122-hmac-secret-host-candidate-3b349c-20261123.md`; Android destinations remain Unverified.

## T122 — Fido2Initializer configured output probe — 2026-11-23

- On frozen candidate `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`, the isolated AOSP API 35 instrumentation probe passed 1/1. It called `Fido2Initializer.init(targetContext)`, emitted synthetic lookup mapping/terminal events, verified them in the configured private crash-log file, and retained a test-specific Logcat excerpt showing the events under `Fido2`.
- The exact test XML, test source, Logcat excerpt and SHA-256 identities are recorded in `t122-fido2-initializer-device-api35-candidate-3b349c-20261123.md`. The temporary probe source was removed from the frozen candidate; the worktree stayed clean, its test package was absent afterward, and only the isolated AVD was shut down.
- Scope remains the debug instrumentation package on AOSP API 35. Release initialization, physical/OEM output, asynchronous Trace callbacks, and initializer rotation/fallback remain Unverified; no user app, logs or data were cleared.
- A temporary exact-candidate `Ctap2ResponseBuilderT122ProbeTest` passed 1/1 on the JVM host. Captured GetInfo output contains only fixed CTAP versions/extensions and AAGUID length; synthetic AAGUID bytes, serial number and firmware value are absent. The test source was removed from the candidate worktree after preserving it with the XML and source hashes in `evidence/t122-ctap2-response-builder-host-candidate-3b349c-20261123.md`; Android destination behavior remains Unverified.
- The exact-candidate `FidoBleGattContractTest` class passed 17/17. Its unauthenticated-request diagnostic test captured the fixed rejection warning and omitted synthetic bond-state `777`. This moves `FidoBleGattServer` to Host-only, limited; Android GATT runtime and configured destination remain Unverified. Details and XML hash are in `evidence/t122-fido-ble-gatt-server-host-candidate-3b349c-20261123.md`.
- The exact-candidate `EncryptedDriverFactoryTest` diagnostic case passed 1/1. Its captured integrity-failure warning omitted the injected exception class and message. This moves `EncryptedDriverFactory` to Host-only, limited; other driver paths and configured Android destinations remain Unverified. See `evidence/t122-encrypted-driver-factory-host-candidate-3b349c-20261123.md`.
- The exact-candidate `BouncyCastleLoaderT122ProbeTest` passed 1/1. With a synthetic provider-description marker, captured output contained only `replacing existing: true` and omitted the marker; the provider list was restored in `finally`. This moves `BouncyCastleLoader` to Host-only, limited; Android configured destination remains Unverified. See `evidence/t122-bouncycastle-loader-host-candidate-3b349c-20261123.md`.
- A temporary exact-candidate reset-handler probe passed 1/1. A synthetic FIDO2 exception yielded only fixed reset labels, no marker/throwable, and CTAP processing status `0x17`. Candidate source documents this handler as disconnected from the production command switch until required user-presence checks exist; this host result does not claim runtime reachability. See `evidence/t122-ctap2-reset-handler-host-candidate-3b349c-20261123.md`.
- The exact-candidate `ProcessTransportSelectionTest` class passed 18/18. Captured preference-read/snapshot-timeout and activation/cleanup failure records omitted synthetic preference/exception details and carried no throwable, while the activation result preserved the caller's original failure. Android destination and device transport output remain Unverified. See `evidence/t122-process-transport-selection-host-candidate-3b349c-20261123.md`.
- The exact-candidate nested `CredentialRepositoryImplTest$CredentialManagementTests` suite passed 45/45. Its seven parameterized read/search/projection/event/summary/RP-save failure cases omitted a synthetic private marker from captured diagnostics and returned errors; additional malformed metadata and mapper failure cases passed. This narrows `CredentialRepositoryReadOperations` to Host-only, limited; configured destination and DAO/provider retention remain Unverified. See `evidence/t122-credential-repository-read-operations-host-candidate-3b349c-20261123.md`.
- The exact-candidate `DestructiveCredentialBatchReaderT122ProbeTest` passed 1/1. A synthetic DAO enumeration SQLException produced only the fixed failure warning and a sanitized error result; captured output omitted its marker. Other destructive-batch failures and configured Android destinations remain Unverified. See `evidence/t122-destructive-credential-batch-reader-host-candidate-3b349c-20261123.md`.
- The exact-candidate `TransportPreferenceRepositoryTest` passed 11/11. Captured legacy encrypted-preference initialization and transport write-failure diagnostics omitted synthetic provider/exception details, master-key marker, selected transport code and throwable. DataStore read-error paths were not captured; Android configured destinations remain Unverified. See `evidence/t122-fido2-settings-repository-host-candidate-3b349c-20261123.md`.
- Exact-candidate `NordicBleAdvertiserControllerTest` passed 9/9; its startup failure assertion captures the fixed diagnostic, omits exception content/throwable and preserves the original failure. `HidReportSenderTest` passed 3/3; the source-specific driver failure assertion captures output and omits synthetic platform exception detail. Both are host-only; Android BLE/HID runtime and configured destinations remain Unverified. See their T122 evidence notes.
- A temporary exact-candidate `PostQuantumCryptoT122ProbeTest` passed 1/1. It asserted all four unavailable-provider diagnostics were emitted and excluded the synthetic provider-name marker/throwable for support, seed-import, signing and verification failures. Android/JCA provider behavior and configured destinations remain Unverified. See `evidence/t122-post-quantum-crypto-host-candidate-3b349c-20261123.md`.
- A temporary exact-candidate PRF probe passed 1/1 and closed the non-vacuity gap in the retained marker test: both derive operations emitted at least two records, the fixed success label was present, and the synthetic credential identifier was absent. Optional-output warnings and configured Android destinations remain UnVerified. See `evidence/t122-prf-key-derivation-host-candidate-3b349c-20261123.md`.
- The exact-candidate `RegistrationOwnerIntegrationTest` passed 26/26. Its request-dispatch/cancellation case requires captured output, injects synthetic RP/account fields and confirms they are absent when the presenter reaches Cancelled. This narrows `RegistrationPromptViewModel` to Host-only, narrow; other registration outcomes and Android destinations remain Unverified. See `evidence/t122-registration-prompt-viewmodel-host-candidate-3b349c-20261123.md`.

## T122 — U2fApduCommandHandler unknown-instruction diagnostic — 2026-11-23

- On frozen candidate `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`, temporary `U2fApduCommandHandlerT122ProbeTest` passed 1/1 on the JVM host. The probe asserted nonempty output for an unknown U2F instruction, the fixed payload-length and instruction-code labels, and absence of a synthetic payload marker.
- This narrows only the unknown-instruction diagnostic to Host-only, narrow. Other U2F routes, channel handoff, Android destinations and physical transport remain Unverified. Probe source, XML and limits are recorded in `evidence/t122-u2f-apdu-command-handler-host-candidate-3b349c-20261123.md`; the temporary test was removed from the candidate.

## T122 — WalletMasterSeedProvider initialization diagnostic — 2026-11-23

- On frozen candidate `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`, a focused `WalletMasterSeedProviderTest` probe passed 1/1 on the JVM host. It captured the fixed initialization diagnostic and verified absence of the fixture mnemonic and Base64/hex seed representations.
- This narrows only successful initialization to Host-only, narrow. Provider failure branches and configured Android destinations remain UnVerified; exact source/test/XML identities and limits are recorded in `evidence/t122-wallet-master-seed-provider-host-candidate-3b349c-20261123.md`. The temporary assertion was removed from the frozen candidate.

## T122 — final two previously unprobed source paths — 2026-11-23

- On frozen candidate `3b349c903db7fa495133d29e71d9ebc802980ef0`, `AuthenticationPromptViewModel` auto-confirm probe passed 1/1 on the JVM host. It captured the fixed UV-unavailable label and omitted synthetic RP ID and failure markers. Incoming-request guard, general failure branch and configured Android destinations remain UnVerified.
- `CredentialListScreen` biometric fallback instrumentation probe passed 1/1 on the API 35 AOSP AVD. It exercised the Compose fallback button, captured the fixed Kermit diagnostic and omitted fixture username/RP ID markers. This was an in-memory Kermit writer, not a configured destination or physical-device output claim.
- These probes remove the last source files that had no source-specific output capture from the per-source register. T122 remains open for uncovered branches and destinations, the Moto broad-Logcat false positive, and native/iOS scope; no completion claim is made.

## T122 — BouncyCastleLoader configured destination probe — 2026-11-23

- On frozen candidate `3b349c903db7fa495133d29e71d9ebc802980ef0`, the API 35 AOSP instrumentation probe passed 1/1. It installed a synthetic BC provider description before `Fido2Initializer.init`, then observed the asynchronous warm-up replacement diagnostic in both the configured private crash log and process-filtered Logcat. The fixed label was present and the synthetic description absent in both outputs; the provider was restored in `finally`.
- This adds API 35 debug/test configured-destination evidence for `BouncyCastleLoader`. It does not establish release routing, physical/OEM behavior, or other provider-failure paths. The temporary test was removed and its package was absent after the run.
## T122 — LatencyProfiler configured Logcat probe — 2026-11-23

- On frozen candidate `3b349c903db7fa495133d29e71d9ebc802980ef0`, an API 35 AOSP instrumentation test passed 1/1. After `Fido2Initializer.init`, it exercised the successful `LatencyProfiler` handoff path and observed the fixed operation/timing record in process-filtered Logcat; that record was absent before invocation.
- This adds configured debug/test Logcat evidence for the successful path only. The profiler accepts no credential/RP input; unmatched-start behavior, release routing and physical/OEM destinations remain UnVerified. Temporary instrumentation source was removed and its package was absent after the run.
## T122 — AuthenticationPromptViewModel configured Logcat probe — 2026-11-23

- On frozen candidate `3b349c903db7fa495133d29e71d9ebc802980ef0`, API 35 AOSP instrumentation passed 1/1. After initializing the candidate Fido2 writers, the test moved `AuthenticationPromptViewModel` out of Idle, dispatched a second synthetic request, and observed the fixed guard diagnostic in process-filtered Logcat without either RP ID.
- This adds configured debug/test Logcat evidence for the incoming-request guard only. Auto-confirm is separately host-probed; general failure, release/private-file routing and physical/OEM output remain UnVerified. Temporary test source was removed and its package was absent after the run.
## T122 — CredentialListScreen configured Logcat probe — 2026-11-23

- On frozen candidate `3b349c903db7fa495133d29e71d9ebc802980ef0`, the API 35 AOSP instrumentation test passed 1/1. After initializing the candidate Fido2 writers, it exercised the biometric fallback UI and observed its fixed diagnostic in process-filtered Logcat; the label was absent before the action, and fixture username/RP ID were absent afterward.
- This covers only the API 35 debug/test Logcat fallback path. Private-file/release/physical routing and other screen diagnostics remain UnVerified; the temporary source was restored and the test package was absent after the run.
## T122 — WalletMasterSeedProvider configured Logcat probe — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, the API 35 AOSP instrumentation probe passed 1/1. After Fido2Initializer.init, successful synthetic wallet initialization emitted the fixed Wallet root initialized label to process-filtered Logcat; mnemonic and seed hex/Base64 markers were absent. This covers only the successful debug/test Logcat route. Failure branches, release/private-file routing and physical/OEM behavior remain UnVerified. Temporary instrumentation source was removed; evidence and hashes are in `evidence/t122-wallet-master-seed-provider-configured-api35-candidate-3b349c-20261123.md`.
## T122 — BuildVariant configured Logcat probe — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, API 35 AOSP instrumentation passed 1/1. The synthetic ClassNotFoundException path emitted the fixed ActivityThread failure diagnostic to process-filtered Logcat without its synthetic detail marker. This covers one debug/test reflection-failure branch only; other branches, release routing and physical/OEM behavior remain UnVerified. Evidence and hashes are in `evidence/t122-buildvariant-configured-api35-candidate-3b349c-20261123.md`.
## T122 — BuildVariant API 35 follow-up branches — 2026-11-23

An API 35 AOSP instrumentation attempt invoked four synthetic reflection failures. Three fixed diagnostics (class not found, missing method, invocation failure) appeared in process-filtered Logcat without synthetic exception details. The `ccess denied branch did not reproduce; the combined one-test run therefore failed its assertion and is recorded as partial/UnVerified, not passed. The temporary instrumentation and Java fixture were removed. Full details and artifact hashes are in `evidence/t122-buildvariant-api35-followup-branches-candidate-3b349c-20261123.md.
## T122 — CTAP GetAssertion configured Logcat probe — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, API 35 AOSP instrumentation passed 1/1 using the real candidate CBOR decoder and FIDO writer initialization. The fixed no-credential diagnostic appeared in process-filtered Logcat; the synthetic RP marker was absent. This covers only the no-credential response path on debug/test Logcat. Other branches, release/private-file routing and physical/OEM destinations remain UnVerified. Evidence and hashes are in `evidence/t122-ctap-get-assertion-configured-api35-candidate-3b349c-20261123.md`.
## T122 — PRF derivation configured Logcat probe — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, API 35 AOSP instrumentation passed 1/1. Success, first-output-unavailable and optional second-output-unavailable fixed diagnostics appeared in process-filtered Logcat; the synthetic credential ID was absent. This is limited to these PRF paths on debug/test Logcat. Other failures/call sites, release/private-file routing and physical/OEM output remain UnVerified. Evidence and hashes are in `evidence/t122-prf-key-derivation-configured-api35-candidate-3b349c-20261123.md`.
## T122 — CTAP GetAssertion busy and I/O failure paths — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, API 35 AOSP instrumentation passed 1/1 for the busy-lock return and synthetic credential-lookup IOException. Both fixed diagnostics reached process-filtered Logcat without RP or exception markers, and protocol error responses were checked. This remains limited to these two debug/test branches; other handler outcomes, release/private-file routing and physical/OEM output remain UnVerified. Evidence and hashes are in `evidence/t122-ctap-get-assertion-busy-io-configured-api35-candidate-3b349c-20261123.md`.
## T122 — destructive credential batch enumeration configured destination — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, API 35 AOSP instrumentation passed 1/1 for a synthetic Android SQLite DAO enumeration failure. The reader returned a sanitized error and the fixed warning appeared in process-filtered Logcat without the exception marker. This covers only that debug/test path; lookup-key, invalid-row, hydration, release and physical/OEM paths remain UnVerified. Evidence and hashes are in `evidence/t122-destructive-credential-batch-reader-configured-api35-candidate-3b349c-20261123.md`.
## T122 — destructive credential batch JDBC and lookup-key paths — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, API 35 AOSP instrumentation passed 1/1 for synthetic JDBC enumeration failure and unavailable metadata lookup key. Both calls returned sanitized errors; fixed diagnostics appeared in process-filtered Logcat without the synthetic JDBC marker. Invalid-row/hydration, release and physical/OEM paths remain UnVerified. Evidence and hashes are in `evidence/t122-destructive-credential-batch-reader-jdbc-key-configured-api35-candidate-3b349c-20261123.md`.
## T122 — destructive credential batch malformed-row configured destination — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, API 35 AOSP instrumentation passed 1/1 for a malformed synthetic credential row. The reader returned the fixed validation error, cleared synthetic RP/user buffers and emitted its fixed warning in process-filtered Logcat without row markers. Hydration-time SQL, release and physical/OEM paths remain UnVerified. Evidence and hashes are in `evidence/t122-destructive-credential-batch-reader-invalid-row-configured-api35-candidate-3b349c-20261123.md`.
## T122 — destructive credential batch hydration SQL failure — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, API 35 AOSP instrumentation passed 1/1 after injecting a JDBC SQLException during public-key hydration of a valid synthetic row. The reader returned a sanitized error, cleared synthetic RP/user buffers, and emitted its fixed hydration warning without exception or row markers. Android SQLite hydration and non-API35/release destinations remain UnVerified. Evidence and hashes are in `evidence/t122-destructive-credential-batch-reader-hydration-sql-configured-api35-candidate-3b349c-20261123.md`.
## T122 — destructive credential batch Android hydration SQL failure — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, API 35 AOSP instrumentation passed 1/1 after injecting `android.database.SQLException during public-key hydration of a valid synthetic row. The reader returned a sanitized error, cleared synthetic RP/user buffers and emitted the fixed hydration warning without exception or row markers. This closes the Android SQL hydration exception path only on this API 35 debug/test destination; other API levels/OEM and release/private-file routes remain UnVerified. Evidence and hashes are in `evidence/t122-destructive-credential-batch-reader-android-hydration-sql-configured-api35-candidate-3b349c-20261123.md.

## T122 — EncryptedDriverFactory configured Android integrity diagnostic — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, API 35 AOSP instrumentation passed 1/1 for a malformed synthetic database. The integrity failure reached Fido2Initializer-configured process Logcat as the fixed warning; synthetic mnemonic, seed encodings, and database-path marker were absent. This extends the prior host exception-class/message check. Only this API 35 debug/test path is covered; other driver failures and release/private-file/rotated-crash/physical-OEM destinations remain UnVerified. See specs/065-security-secret-cleanup/evidence/t122-encrypted-driver-factory-configured-api35-candidate-3b349c-20261123.md.

## T122 — BouncyCastleLoader physical configured destinations — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, the synthetic provider-replacement diagnostic passed 1/1 on the Mi A2 (Android 10/API 29) and ASUS AI2302 (Android 15/API 35). The fixed label appeared in each device's Fido2Initializer-configured private crash log and process Logcat; the synthetic provider description was absent. This is source- and branch-specific; release routing, rotated/fallback files, other branches and device cohorts remain UnVerified. Evidence: specs/065-security-secret-cleanup/evidence/t122-bouncycastle-loader-physical-api29-api35-candidate-3b349c-20261123.md.

## T122 — WalletMasterSeedProvider physical Logcat destinations — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, the synthetic successful-initialization diagnostic passed 1/1 on the Mi A2 (Android 10/API 29) and ASUS AI2302 (Android 15/API 35). The fixed wallet-root label appeared in process Logcat, and synthetic mnemonic/seed encodings were absent. Failure branches, release routing and this source's private-file output remain UnVerified. Evidence: specs/065-security-secret-cleanup/evidence/t122-wallet-master-seed-provider-physical-api29-api35-candidate-3b349c-20261123.md.

## T122 — PostQuantumCrypto physical configured Logcat failures — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, four synthetic unavailable-provider diagnostics passed 1/1 on the Mi A2 (Android 10/API 29) and ASUS AI2302 (Android 15/API 35). All fixed labels appeared in process Logcat without provider-name, seed or signing-input markers. Release/private-file behavior and provider-owned retention remain UnVerified. Evidence: specs/065-security-secret-cleanup/evidence/t122-post-quantum-crypto-physical-api29-api35-candidate-3b349c-20261123.md.

## T122 — WarmUpHelper physical configured Logcat — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, the successful BouncyCastle warm-up passed 1/1 on the Mi A2 (Android 10/API 29) and ASUS AI2302 (Android 15/API 35). The START and DONE messages reached process Logcat; the DONE line included the emitted elapsed duration. The GeneralSecurityException branch, private-file behavior for these messages and release routing remain UnVerified. Evidence: specs/065-security-secret-cleanup/evidence/t122-warm-up-helper-physical-api29-api35-candidate-3b349c-20261123.md.

## T122 — Ctap2ResponseBuilder physical GetInfo Logcat — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, a synthetic GetInfo request passed 1/1 on physical Mi A2/API 29 and ASUS/API 35. The fixed diagnostic reached process Logcat and exposed only fixed version/extension labels and the AAGUID length; synthetic AAGUID, serial, firmware and version markers were absent. Other callsites and release/private-file routing remain UnVerified. Evidence: specs/065-security-secret-cleanup/evidence/t122-ctap2-response-builder-physical-api29-api35-candidate-3b349c-20261123.md.

## T122 — HmacSecretProcessor physical configured destinations — 2026-11-23

On frozen candidate 3b349c903db7fa495133d29e71d9ebc802980ef0, successful synthetic HMAC processing passed 1/1 on physical Mi A2/API 29 and ASUS/API 35. The Debug diagnostic appeared in Logcat only as hmac-secret=[REDACTED]; secret markers were absent. The configured local crash writer filters below Info, so it did not persist this Debug event. Error/Warning branches and other routes remain UnVerified. Evidence: specs/065-security-secret-cleanup/evidence/t122-hmac-secret-physical-api29-api35-candidate-3b349c-20261123.md.


## Candidate 3b local coverage attempt — T123 — 2026-11-25

- **Candidate:** `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- **Coverage harness:** separate clean harness commit `df6b7fe052b50d8807bc88d47b64d3fbf12eb4bb`, which corrects source census handling for variant Android test source sets. Product source and candidate revision remain unchanged.
- **Device profile:** API 35, x86_64 Android ATD AOSP emulator. The physical Mi A2/API 29 was rejected at preflight because policy minimum is API 35; no API 29 coverage tests ran. ASUS hardware is not required by this coverage policy.
- **Exact procedure:** `pwsh -NoProfile -File tools/coverage/capture.ps1 -RepositoryRoot <clean 3b349c worktree> -SourceRevision 3b349c903db7fa495133d29e71d9ebc802980ef0 -Purpose Candidate -TargetRevision 99b2dd619625be9ac84f52e2fc976e83ea6dc6d8 -HarnessRoot <clean df6b7fe0 harness worktree> -DeviceSerial emulator-5554 -OutputRoot D:\octav\coverage-evidence\sec065-T123-20261125`. The capture invokes `hdkHostCoverage` and `hdkCoverageAnalyze` with the pinned harness and policy-derived FIDO test exclusions.
- **Device results:** FIDO2 Android device suite: 87 cases, 63 passed, 24 failed, zero errors/skips. Twenty Compose cases failed because the Activity had already set content; two UI assertions failed; one synthetic credential-ID fixture failed Base64URL validation; one notification cleanup assertion failed. The exact JUnit XML and sanitized failure summary are retained in the evidence bundle.
- **Collection result:** **Incomplete**. Android/Gradle could not pull a FIDO2 latency JSON because the host output path was not a directory; the Gradle task failed. No canonical aggregate report, valid production inventory, retained execution data or complete JUnit collection was produced. The generated zero counters are not a valid measurement. `tools/coverage/verify.ps1` emitted a FAIL/Incomplete decision because required reports and JUnit/execution artifacts were missing.
- **Hosted integration:** Not run. The authorized hosted-runner waiver remains in force; no runner was activated.
- **Limit:** T123 remains unchecked. The local gate did not pass or produce a complete coverage result. Any repair to the test suite or harness behavior must be followed by a fresh candidate-bound run; this attempt is preserved only as failure evidence.

Supporting artifacts are in `evidence/candidate-3b-t123-coverage-run-03f3ae95-20261125/`.
- **Post-run cleanup:** Only the isolated `com.chimali.shrunk` app data was cleared; no active test-package notification remained, and production package `com.chimali` stayed installed.

## Accepted-target coverage retry — T123 — 2026-11-26

A clean comparison capture was attempted against accepted target `99b2dd619625be9ac84f52e2fc976e83ea6dc6d8` with coverage harness `d3945ef421958c331baa8cb6be1471741d58c4b2` on API 35 emulator `emulator-5554`. Release assembly passed, but `:feature:fido2:connectedAndroidDeviceTest` failed: 87 cases, 55 passed, 32 failed, 0 errors, 0 skipped. Twenty-eight Compose UI/integration failures came from `@After` calling `setContent {}` after test content was already installed; two CredentialList UI assertions failed; one registration fixture used invalid Base64URL (`cred-1`); and one synthetic notification cleanup assertion failed. No canonical JaCoCo counters, inventory or repository XML were produced; the generated all-zero counters are invalid. Collection is Incomplete, tests Failed, floors/regression Unverified. Therefore this run does not produce an accepted target baseline and T123 remains open. The exact manifest, summary, zero-counter file, policy exclusion records, changed-path list and JUnit XML are retained in `evidence/t123-baseline-coverage-run-796a2349-20261126/`; the evidence note is `evidence/t123-baseline-coverage-run-796a2349-20261126.md`.

## Refreshed candidate coverage capture — T123 — 2026-11-26

Candidate `e4c64e947bc9d06740c30068d764570d536a2a39` (tree `a8acf6c59230d2a6e69de89d35aaba65d08acabc`) completed a clean local coverage capture on API 35 emulator `emulator-5554`, run `c97f2d09-b609-43cb-bd21-634aa7063dfe`. `capture.ps1` used repository and harness root `D:\temp\chimali-sec065-5148c8`, source revision `e4c64e947bc9d06740c30068d764570d536a2a39`, purpose `Candidate`, target revision `6ca153ca3531c3336c007eec15ed63df2d21285f`, device `emulator-5554`, and output root `D:\temp\sec065-t123-capture-e4c64e9`. The exact parameter record, verifier arguments, run identity and artifact hashes are in `evidence/t123-coverage-candidate-e4c64e9-20261126.md`; the sealed capture bundle and immutable floor-only assessment remain under `D:\temp\sec065-t123-capture-e4c64e9\`.

The required host/device workloads completed: 1,892/1,892 tests passed across 296 suites with zero failures, errors or skips. All applicable coverage floors passed, including 67.765% repository instructions. The verifier's overall decision is **FAIL** because this Candidate run has no accepted comparison bundle; comparison compatibility is Missing, regression is Failed, publication is Pending and integration is Failed. The exact target comparison command was retried as run `1bde0e2e-79b2-480c-b5c0-504aa7063dfe`; it failed during target APK build before device reset or test execution because target `6ca153ca` still contains `:core:bluetooth`, which the candidate policy no longer maps to `production_scope.variants`. No target bundle was created. Captured output: `evidence/t123-target-comparison-preflight-candidate-e4c64e9-20261126.txt` (SHA-256 `1ad690a00cd74abeceb9f0baeafbd02f6d618dfbc1c487d26df366ae9ca30e47`). The hosted-runner waiver remains active. Consequently T123 remains unchecked: regression against an accepted target and hosted integration are not established.

## Candidate e4 refreshed coverage capture — T123 — 2026-11-26

Harness revision `e3712ebbc3a539a0fbafbfc8d1950e15f6588c17` corrected workload validation to read sealed task records from `manifest.workload`, as required by the capture schema. Its 550 coverage fixtures, policy validation, and local pre-commit checks passed. A fresh target capture `6e200e97-e441-4f0c-aeca-2c39dacb5b64` completed 1,895/1,895 tests, all coverage floors passed, and trusted verification marked it eligible for owner-reviewed target refresh; it was not promoted. A fresh candidate capture `d5206b51-6a39-452c-859a-29ba8ee9dc9d` completed 1,892/1,892 tests and all coverage floors passed. Both runs have the same measurement fingerprint. Candidate verification against the fresh target and current trusted index refused comparison: the index still binds accepted target `fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2`, not target `6ca153ca3531c3336c007eec15ed63df2d21285f`. The index was not edited. `origin/main` was `f1fd56baf8641cea99edc7fafa8725fdda21044c`; the captured 6ca target is not current main, so this local refresh eligibility is not promotion authority. The candidate decision is Collection Complete, Tests Passed, Floors Passed, Compatibility Incompatible, Regression Failed, Publication Pending, Integration Failed. Exact invocations and artifact hashes: `evidence/t123-harness-e3712eb-api35-candidate-e4-20261126.md`. T123 remains unchecked pending a candidate bound to the actual integration target and an accepted-target comparison. Hosted execution remains waived and Unverified.

## T123 progress — accepted-target identity rerun (2026-11-27)

The trusted accepted index remains unchanged: target `fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2` / tree `5c0ed87b07424a3e572bc7328d1136caa2786280`, accepted run `0251dac6-c603-4de9-ad19-e0784460e8ec`, bundle digest `b02174bb8af2cf7c4805f2da404a19c974ef7a4e6df757dab4c4096e929289f9`.

Candidate e4 (`e4c64e947bc9d06740c30068d764570d536a2a39`) was recaptured with corrected harness `e3712ebbc3a539a0fbafbfc8d1950e15f6588c17`, API 35 x86_64 Android ATD `emulator-5554`, and `GRADLE_USER_HOME=D:\packages\gradle`:

```powershell
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\capture.ps1' `
  -RepositoryRoot 'D:\temp\chimali-sec065-5148c8' `
  -SourceRevision 'e4c64e947bc9d06740c30068d764570d536a2a39' `
  -Purpose Candidate `
  -TargetRevision 'fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2' `
  -HarnessRoot 'D:\temp\chimali-t123-harness-fix-e4' `
  -DeviceSerial 'emulator-5554' `
  -OutputRoot 'D:\temp\sec065-t123-fa93-e3712eb\candidate'
```

Run `dd416046-03e2-49aa-bdc4-47f0c50e217c` completed with 1,892/1,892 tests passing and all coverage floors passing. Candidate verification against the exact accepted bundle was `Incompatible` / regression `Failed`: the accepted run predates the current measurement policy, has different harness digests, and lacks current module-path workload records.

A same-tree target refresh was captured with this exact invocation:

```powershell
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\capture.ps1' `
  -RepositoryRoot 'D:\octav\coverage-local-validation\t131-target-fa93a40' `
  -SourceRevision 'fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2' `
  -Purpose Comparison `
  -TargetRevision 'fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2' `
  -HarnessRoot 'D:\temp\chimali-t123-harness-fix-e4' `
  -DeviceSerial 'emulator-5554' `
  -OutputRoot 'D:\temp\sec065-t123-fa93-e3712eb\target-refresh'
```

Run `446d1d8f-358c-4bef-94df-086c8c25f7e3` completed with 1,895/1,895 tests passing, but target refresh verification failed current floors (`:core:bluetooth` 0%, `:core:ui` 0%, `:feature:onboarding` 16.417%, `:feature:settings` 0%). No target or accepted index was promoted. A provisional compare without a trusted index was refused and showed regressions in core domain branch coverage and core data instruction/branch coverage.

The e4 candidate configures 13 modules and omits `:core:bluetooth`; accepted fa93, live `origin/main` (`f1fd56baf8641cea99edc7fafa8725fdda21044c`), and current workspace HEAD (`5148c8b581237b4484b272d2a0bcdb772b031875`) configure 14 modules. These e4 captures do not represent the current workspace candidate. Full invocation, decisions, and SHA-256 values are retained in `evidence/t123-harness-e3712eb-api35-candidate-e4-20261126.md`; run bundles remain under `D:\temp\sec065-t123-fa93-e3712eb\`.
## T123 candidate coverage run `36ccd1e` / `b200ff08`

- **Requirement:** FR-013/016; T123; SC-006.
- **Scope:** Pinned Feature 058 coverage capture and policy verification for candidate `36ccd1e17c75e54fca041c625c6785ffc8b42beb` / tree `2f0d289aba8bc0976df7a4f88b7f59737c69646f` against target `f1fd56baf8641cea99edc7fafa8725fdda21044c`.
- **Capture:** Run `b200ff08-a7f2-46ae-a506-7429564c3598`; 296 suites and 1,889/1,889 required tests passed; collection complete. Exact invocation reconstructed from the sealed manifest is in `evidence/t123-coverage-candidate-36ccd1e-run-b200ff08-20261127.md`.
- **Capture invocation (reconstructed from sealed manifest):**

  ```powershell
  pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\capture.ps1' `
    -RepositoryRoot 'D:\temp\chimali-t123-candidate-5148' `
    -SourceRevision '36ccd1e17c75e54fca041c625c6785ffc8b42beb' `
    -Purpose Comparison `
    -TargetRevision 'f1fd56baf8641cea99edc7fafa8725fdda21044c' `
    -HarnessRoot 'D:\temp\chimali-t123-harness-fix-e4' `
    -DeviceSerial 'emulator-5554' `
    -OutputRoot 'D:\temp\sec065-t123-current-main-e3712eb\candidate-final4'
  ```
- **Floor assessment:** All applicable policy floors passed; repository instruction coverage was 67.527%. The floor-only assessment reports the expected missing-comparison failure because no baseline bundle was supplied.
- **Floor-verification invocation:** `pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\verify.ps1' -RunBundle 'D:\temp\sec065-t123-current-main-e3712eb\candidate-final4\b200ff08-a7f2-46ae-a506-7429564c3598' -PolicyPath 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\policy.json' -OutputDirectory 'D:\temp\sec065-t123-current-main-e3712eb\assessments\b200ff08-floor-only'`.
- **Accepted-baseline comparison:** Ran the verifier against accepted run `78f8ea3f-4c7a-4500-8079-4a315ee9ec7b` using the trusted `baselines/current.json` index. The verifier returned `comparison_compatibility=Incompatible`, `regression=Failed`, `floors=Passed`. The old baseline uses AGP 9.4.1, different measurement and harness/policy fingerprints, and lacks required production-module workload records. The candidate uses AGP 9.5.1. Reported lower ratios are not valid regressions because comparison compatibility failed.
- **Accepted-baseline verification invocation:** `pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\verify.ps1' -RunBundle 'D:\temp\sec065-t123-current-main-e3712eb\candidate-final4\b200ff08-a7f2-46ae-a506-7429564c3598' -ComparisonBundle 'D:\octav\source\repos\.worktrees\chimali\coverage-evidence\064-trusted-index-baseline-2026-11-12\runs\78f8ea3f-4c7a-4500-8079-4a315ee9ec7b' -AcceptedBaselineIndexPath 'D:\octav\source\repos\.worktrees\chimali\coverage-evidence\064-trusted-index-baseline-2026-11-12\baselines\current.json' -PolicyPath 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\policy.json' -OutputDirectory 'D:\temp\sec065-t123-current-main-e3712eb\assessments\b200ff08-accepted-baseline'`.
- **Fresh target capture:** Run `487e6f6b-3c69-41e6-bbe1-ec8af37139eb` for target `f1fd56baf8641cea99edc7fafa8725fdda21044c` has passing floors and is refresh-eligible, but it is not promoted and its AGP 9.4.1 profile still differs from the candidate.
- **Hosted execution:** Existing waiver remains in effect; hosted integration is unverified.
- **Date:** 2026-11-27.
- **Status:** Unverified — capture, required tests and floors passed; compatible regression baseline is unavailable.
- **Key artifact digests (SHA-256):** run manifest `41f0044e2b4a67a85528de4926164e627dfc4673db7679369f2fdb8806ca8087`; counters `fda44e72532f3e06b77f747ce5a48452611e6ea0c8fd79ad45092341fc80c2d0`; inventory `2434fd9f2718b6a8250d3510a4ab9d3c73a1efb936d375af3f5c157130191763`; floor-only decision `d9e16c4852b8f07519b4909c0654375203946c1dd544440dbffd28232afd41c9`; accepted-baseline decision `df8721509e8d19a2a6a1c27aa381446c98947187aae9be0c793a809da23c3105`; accepted baseline index `5ba78b2f5c7d77e40274c435d896d46f9d86537631c2437dc4694583ca24466c`.
- **Evidence:** [T123 run assessment](t123-coverage-candidate-36ccd1e-run-b200ff08-20261127.md) (SHA-256 `a0d73ceb08a8a2b01f1e2d2716807bc119a56376bf8a6c6198381011c347c98d`); the bundle's manifest hashes the complete retained artifact set.

## T123 full capture retry — candidate `f573d64` — 2026-11-27

Candidate `f573d64e71396d08019965ea75256dd21d4b6e58` / tree `baa7be5e885e651f37d584e145bf5c5879d32ce8`, targeting accepted commit `fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2`, completed API 35 emulator capture run `1af9ae39-dc67-46ec-acad-27f6f203eaee`. All 296 suites and 1,892/1,892 tests passed; collection completed; every configured floor passed, including 67.765% repository instruction coverage. The Tier 1 authenticator zero-instruction proof passed. Exact capture and verifier commands, workload and SHA-256 values are in [the candidate-bound run record](t123-coverage-candidate-f573d64-run-1af9ae39-20261127.md).

The accepted-index verifier used `D:\octav\coverage-local-validation\baselines\current.json` and its exact accepted bundle `0251dac6-c603-4de9-ad19-e0784460e8ec` (same `fa93a40` target/tree). It returned **Incompatible** and **Fail**: the indexed baseline has a different measurement fingerprint/harness, incomplete JVM task inventories, an extra `:core:bluetooth` module, and different exclusion records. The reported lower domain-branch and data instruction/branch ratios are not valid regression findings because compatibility failed. A target recapture using the candidate's exact harness failed before device preparation: the candidate policy does not map the target's `:core:bluetooth [src/main/kotlin]` source to a reviewed production variant. No target capture was produced. Hosted execution remains waived and Unverified. **T123 remains unchecked** pending a policy/source-inventory-compatible baseline and valid regression result.





## T123 matched-harness recaptures — candidate f573d64 — 2026-11-27

Fresh candidate run 26562380-c54f-430b-8abd-e4f0e2b0cb8b and same-tree target run 7ad17bee-2a70-4cdc-b63f-d01004119b8d both completed on API 35 under harness b3a08aba03a4d55397a34740f29cd8323e305086. Candidate: 296 suites, 1,892/1,892 passed, floors passed, 67.765% repository instruction coverage. Target: 202 suites, 1,269/1,269 passed, but target refresh failed four Tier 2 floors (:core:bluetooth 0%, :core:ui 0%, :feature:onboarding 16.417%, :feature:settings 0%). The candidate is incompatible with the accepted fa93 index; direct fresh-pair compatibility also fails because the target runtime fingerprint includes three additional :core:bluetooth compiler/host-test task identities. No accepted index was changed, and lower ratios against the incompatible accepted run are not valid regression findings. Hosted execution remains waived/Unverified. T123 remains unchecked. Full commands and artifact digests: [matched-harness run assessment](t123-matched-harness-api35-f573-20261127.md), SHA-256 FCE6E2B013C8E28AB231F83CCFE8B28A2A3C9D89CD7503A41604FA8EFDB8FC35.


## T123 refreshed candidate strict comparison - e70363d9 / 360623b6 - 2026-11-27

Candidate `e70363d947cf8245d59dd750fe6294daf93f0a21` / tree `b747e9416aa3f8e4b15e1e7a47862649e86e01f6` capture run `360623b6-ee54-4bfc-9f16-30d54583fb6e` completed on API 35 with 297 suites / 1,902 tests passed, no failures/errors/skips, complete collection and all configured floors passed. Repository instruction coverage was 68.061%.

Exact integer cross-multiplication against fresh current-main target run `0f359071-fb0d-40b3-bb14-f1e77f9076dc` shows non-decreasing instruction and branch ratios across all applicable Tier 1 modules. Core-security branch coverage is 273/408 (66.912%) vs target 258/386 (66.839%). This satisfies the local strict-ratio comparison against that fresh target, but is not yet an accepted-baseline adjudication.

The trusted canonical verifier against live accepted run `78f8ea3f-4c7a-4500-8079-4a315ee9ec7b` remains Compatibility Incompatible because its profile/harness is older. Current-main target refresh run `0f359071...` is Eligible and awaits owner review/publication through the guarded workflow. No accepted index was edited or published. Hosted execution remains waived/Unverified; T123 remains unchecked.

Evidence: [candidate run](t123-coverage-candidate-e70363d9-run-360623b6-20261128.md); [target refresh review packet](t123-target-baseline-refresh-review-packet-run-0f359071-20261128.md).
## T123 final accepted-baseline comparison — 2026-11-29

This record supersedes earlier T123 notes that the accepted-index refresh and compatible candidate verification were pending. T123 is **complete with limitations**: candidate run `360623b6-ee54-4bfc-9f16-30d54583fb6e` is bound to candidate `e70363d947cf8245d59dd750fe6294daf93f0a21` / tree `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`; exact-current-main target `0f359071-fb0d-40b3-bb14-f1e77f9076dc` was owner/admin accepted and published; the final trusted canonical verification passed with a Compatible baseline and Passed regression. Hosted execution remains waived and **Unverified** as authorized. This does not mean hosted CI or overall release acceptance.

### Capture invocation and workload

The sealed candidate manifest has `invocation: null`; the original shell transcript was not retained. The reproducible capture invocation below is reconstructed from the exact run ID/output path, clean candidate checkout and commit/tree, target commit, harness revision, device serial and the capture script's required parameters. It is explicitly a reconstruction, not a claimed verbatim shell-history transcript:

```powershell
pwsh -NoProfile -ExecutionPolicy Bypass -File D:/temp/chimali-t123-removed-module/tools/coverage/capture.ps1 `
  -RepositoryRoot D:/temp/chimali-sec065-candidate-70 `
  -SourceRevision e70363d947cf8245d59dd750fe6294daf93f0a21 `
  -Purpose Candidate `
  -TargetRevision f1fd56baf8641cea99edc7fafa8725fdda21044c `
  -HarnessRoot D:/temp/chimali-t123-removed-module `
  -DeviceSerial emulator-5554 `
  -OutputRoot D:/temp/sec065-t123-candidate-main-v3-20261128
```

The candidate capture completed 297 suites / 1,902 of 1,902 tests with no failures, errors or skips. Collection was Complete; all configured floors passed in the final trusted verification; repository instruction coverage was 68.061%. Target capture completed 219 suites / 1,347 of 1,347 tests with all applicable floors passed. Both used API 35 x86_64 Android ATD, JDK 21.0.10, Gradle 9.6.0, AGP 9.4.1, Kotlin 2.3.21, JaCoCo 0.8.15, harness `143a48102d96e3079d1f15f1c4ab9bc4b3d99602`, and measurement fingerprint `83f0f0889b74c74f2e715b8241aff871b46b0fd839d96e30f7d78ee589ad97a1`.

### Refreshed accepted target and publication

The independent reviewer dispositioned target run `0f359071` **Accept with limitation**. Authenticated owner/admin `octaviordz` recorded ACCEPT through the trusted review workflow, bound to live protected-main commit/tree `f1fd56baf8641cea99edc7fafa8725fdda21044c` / `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487` and prior index SHA-256 `5ba78b2f5c7d77e40274c435d896d46f9d86537631c2437dc4694583ca24466c`. The guarded refresh publisher completed compare-and-swap publication to `swe/coverage-evidence`; receipt status is Published, remote content read-back verified, archive commit `f1a7c3d3b803c4ae955cc8b9fd64d9ac53919d0d`. The fetched current index selects run `0f359071`, with SHA-256 `051420c5fa976163303c0a01343327bc933feda0f1da976d2d3e7c770ba848a0`; the recomputed target bundle digest matches the indexed `1e1127fca1d666485f5e22f9974bd0bd1bea7a613560c87eb52b8f9830eb2ff6`.

The candidate run was then separately archived without accepted-target promotion. Its publication receipt is Published, retrievable and read-back verified at archive commit `763f3106d4244199dcf6aa6fd0368b7b888e811b`; candidate bundle digest `29d4e6dc3edfa23725df2937ff7c16b7230ed7cf35f6359f5af6ee8598176a40`. The accepted index remained on target run `0f359071`.

### Final canonical candidate verification

Exact invocation, using the clean trusted harness checkout and refreshed accepted index:

```powershell
pwsh -NoProfile -ExecutionPolicy Bypass -File D:/temp/chimali-t123-removed-module/tools/coverage/verify.ps1 `
  -RunBundle D:/temp/sec065-t123-candidate-main-v3-20261128/360623b6-ee54-4bfc-9f16-30d54583fb6e `
  -ComparisonBundle D:/temp/sec065-t123-live-baseline-f1fd-20261128/runs/0f359071-fb0d-40b3-bb14-f1e77f9076dc `
  -AcceptedBaselineIndexPath D:/temp/sec065-t123-live-baseline-f1fd-20261128/baselines/current.json `
  -PolicyPath D:/temp/chimali-t123-removed-module/tools/coverage/policy.json `
  -ChangedPathsFile D:/temp/sec065-t123-candidate-main-v3-20261128/360623b6-ee54-4bfc-9f16-30d54583fb6e/changed-paths.txt `
  -OutputDirectory D:/temp/sec065-t123-candidate-main-v3-20261128/assessments/accepted-target-refresh-post-publication-0f359071-20261129
```

Final decision: `overall_passed=true`, no unmet reasons; collection Complete; tests Passed; floors Passed; comparison Compatible; regression Passed. Integration is Unverified under the active hosted-runner waiver. The sealed manifest's publication field remains Pending because it records capture-time status; the separate successful candidate publication receipt establishes the later archive publication. The verifier report and publication receipt are both retained.

### Artifact digests

- Independent target-review packet SHA-256: `98d440710949eb6047d659b3e13b65c3ad44365576312ed0a0ad56d8e7acd26b`.
- Owner-review record SHA-256: `53b1592ad517fa219577dc5220b099e72debf98c3a545237c453f2b6c923ed9e`.
- Target publication receipt SHA-256: `226244d0a4c50dbf3ca4774eeee6e0c2b95878d41e81ca055596844e14e75f6e`.
- Refreshed accepted index SHA-256: `051420c5fa976163303c0a01343327bc933feda0f1da976d2d3e7c770ba848a0`.
- Target manifest/counters/inventory SHA-256: `58b48c9d40d7439f7310e26f847117315d07320ea03b5d32d810cfdbb7e15203` / `27c96df63503adc6caeb1cd17f6ca61a1e74445c27cb4c2954ceedc02bf74953` / `9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c`.
- Candidate capture report SHA-256: `2e4f939badb63bdf2c7fbde9e8e89ae6c284ab1a3de2b1b766d1072379804688`.
- Candidate publication receipt SHA-256: `df023179d5468e89fa66df21616908209a7653b11839657bc3a81fb8b6d705c8`.
- Candidate manifest/counters/inventory SHA-256: `9e5bade7d1f8cdd25c52b260d5e19a4e38703d9d2ca99824e99c58f37ccea318` / `9f3c7d0ce5dbbda596b9cc9412f411fa9fd6584fac204575c36e56cb3ad648ab` / `33b04e8f008fa324f16272eab84ae02b309180210f57914939786ca8558366d2`.
- Final canonical decision JSON/Markdown SHA-256: `6cf66316aa3d5dbcfecb03ee36b4b950516ba2771889ce3a90ef8e1b74776d2c` / `9d3d0e563d44fce80c0fec9f63bedd4639c201dabe8bb2f78ad83e632bc3b60a`.

Full review, publication receipts, accepted-index snapshot and final decision are retained in `evidence/t123-completion-20261129/`; detailed disposition and archive links are in [the completion record](t123-completion-20261129/t123-completion-record.md).
## T162 final pinned-harness candidate comparison (2026-11-30)

- **Scope:** Final candidate comparison using the published AGP 9.5.1 transformed-main target and the exact proof-bound `:core:bluetooth` removal. This is a comparison result, not integration acceptance.
- **Identities:** Candidate commit/tree `00dfb94b8cbf41214b93302b99f5924e2cc34a38` / `1ff8840a2709104eae2eb42a68e91d25304881c3`; target original protected-main commit/tree `f1fd56baf8641cea99edc7fafa8725fdda21044c` / `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`; target tested transformed commit/tree `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / `8830363360905650fdf8206b1e5f30a6b8a4d62c`. The only recorded transformation is the authorized AGP 9.4.1 to 9.5.1 version-catalog change.
- **Workload/environment:** Candidate run `e31b3f82-e689-4a4e-b46b-60a48922bf1d`; clean trusted harness commit/tree `bc3f4abb8bb61dad2aada4494e4918c8da26dd8a` / `279269cf8519f155d2351dca85df8fc5fcbf5a3a`; Android API 35 x86_64 emulator `emulator-5554`. Collection completed. All 1,887 required tests passed; the manifest records 1,907 tests across 299 suites, with 1,902 successful and five skips in non-required suites.
- **Exact capture invocation:** The run was captured by the pinned harness `tools/coverage/capture.ps1` with purpose `Candidate`, source revision `00dfb94b8cbf41214b93302b99f5924e2cc34a38`, target revision `f1fd56baf8641cea99edc7fafa8725fdda21044c`, device `emulator-5554`, proof `t162-removed-module-proof-candidate-00dfb94-target-584b3eff-draft.json`, and target inventory, manifest and counters from target run `584b3eff-c473-4b5b-b138-03c31fe8ccfe`. The complete original PowerShell invocation and every argument are preserved in [`t162-canonical-comparison-584b3eff-e31b3f82-20261130.md`](t162-canonical-comparison-584b3eff-e31b3f82-20261130.md), “Reproduction record.”
- **Canonical verification invocation:** `pwsh -NoProfile -ExecutionPolicy Bypass -File 'D:\temp\chimali-t162-harness\tools\coverage\verify.ps1' -RunBundle 'D:\temp\sec065-t162-candidate-capture-bc3f4ab\e31b3f82-e689-4a4e-b46b-60a48922bf1d' -ComparisonBundle 'D:\temp\sec065-t162-published-evidence-584b3eff\runs\584b3eff-c473-4b5b-b138-03c31fe8ccfe' -AcceptedBaselineIndexPath 'D:\temp\sec065-t162-published-evidence-584b3eff\baselines\current.json' -PolicyPath 'D:\temp\chimali-t162-harness\tools\coverage\policy.json' -OutputDirectory 'D:\temp\sec065-t162-candidate-capture-bc3f4ab\assessment-pinned' -ComparisonOnlyTransformedTarget`. The replayable copies of every referenced input are retained under [`t162-retained-candidate-e31b3f82-20261130`](t162-retained-candidate-e31b3f82-20261130/README.md).
- **Evidence hashes:** Candidate bundle `8fc879721cf4f7c04ad4c5b1b868235b9013b0ae352e27d48fc5e6a34bcea8e3`; manifest `eedd13006c8d421e72f087f8ccc8ef2d66723b57cc4b948a8730d06a2917e6bb`; removed-module proof `cbf858bef0802286fe6860adbe837e120a2a4d5486eb3bb962e5913b0644c328`; comparison decision `03edc32110441177810ec92a36d6802063743e73ccba659b5329143b811bc5e2`. Target bundle/manifest are `48ad0f4276eb14ee1774c6a0e823995438b53e58bb0fd7ae7b5e33c1ca64a6ff` / `0061a732ce42a77a8d1d03699c38c1d0e44fa22bcd6bbb19ea06f14a3106900f`.
- **Decision:** Collection **Complete**; tests **Passed**; floors **Passed**; comparison compatibility **Compatible**; regression **Passed**; `comparison_result=Passed`. The verifier explicitly reports `comparison_only=true`, `promotion_eligible=false`, `overall_passed=false`, and integration **Unverified**. Hosted integration remains waived/Unverified. No integration or release-readiness claim follows.
- **Historical record:** This entry supplements the earlier regression records and links the final run. It does not rewrite prior candidate runs or replace their digests.
- **Durable retention/read-back:** All candidate, target, policy-required harness inputs, accepted index, owner acceptance, publication receipt and canonical comparison decision are in `evidence/t162-retained-candidate-e31b3f82-20261130/`. Its 7,147-entry `SHA256SUMS.txt` SHA-256 is `b0c85e34a7a8880c9cdbfab82d3c6cd388b002800d8b47de3f06264c20e4ae49`; all entries verified with zero mismatches. A fresh verifier replay from these retained inputs reproduced the canonical pass dimensions while preserving comparison-only / non-promotable status and integration Unverified. See the retention README for exact tree identities, input mapping and limitations.
