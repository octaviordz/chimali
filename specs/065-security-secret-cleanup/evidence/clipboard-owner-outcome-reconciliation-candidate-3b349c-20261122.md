# Candidate 3b clipboard owner outcome reconciliation — 2026-11-22

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Inventory: `source-inventory.json`; the reconciled snapshot contains 736 source paths and 640 usage records.
- Scope: clipboard receipt and Vault password-copy owner usages affected by the candidate 3b source delta. This is a bounded supplement to the classification/boundary audit, not completion of T121.

## Candidate-bound owner and outcome matrix

| Usage | Owner and transfer | Applicable terminal outcomes and independent assertion | Result and limit |
|---|---|---|---|
| `U-CLIP-CONTRACT-001` | Shared clipboard contract borrows the caller `CharArray`; receipt/status metadata returns to Vault. | Android adapter tests assert successful publication/clear request; rejected publication and manual clear; cancellation; interruption; replacement/unreadable ownership skips; stale callback; acknowledgement, abandonment and custody handoff. The Vault owner tests separately assert caller-buffer cleanup and receipt lifecycle. | Contract behavior is verified for the tested Android adapter/caller paths. The common contract has no independent cross-platform runtime implementation test. |
| `U-CLIP-ANDROID-001` | Vault owns the operation buffer; Android adapter borrows it until return; the system clipboard owns the platform copy. | Candidate-bound `AndroidClipboardManagerServiceTest` covers matching-token one-shot clear, replacement and unreadable/malformed metadata skips, publication/clear failure and cancellation, interruption, stale timer, supersession, bounded admission, and receipt disposition races. | 33/33 Android host tests passed. Fake/platform-boundary tests do not prove device clipboard removal, process-death behavior, or the accepted cross-app replacement race after metadata read. |
| `U-CLIP-IOS-001` | Vault owns the operation buffer; iOS adapter borrows it during publication; UIPasteboard owns an immutable external value. | Source review covers success, publication failure/cancellation, scheduled change-count check, manual clear, and supersession. No candidate-bound iOS test or native compilation/runtime report was found in the retained candidate evidence. | **Unverified** for independent iOS assertions and runtime. Do not infer Android test coverage for iOS. |
| `U-CLIP-ANDROID-TEST-001` | Host test owns synthetic metadata and exercises the Android adapter without reading clip text. | The candidate-bound 33-case suite includes success, failures, cancellation, one-shot skip/clear, stale callback and receipt acknowledgement/abandonment outcomes. | Test assertions are independent of the production implementation. They are host/fake assertions, not OS clipboard evidence. |
| `U-VAULT-COPY-001` | Vault owns a separate operation buffer while the detail remains separately owned; permanent ViewModel disposal transfers receipt custody to the application-scoped adapter. | `VaultClipboardOwnershipTest` asserts operation-buffer erasure on completion, failure, cancellation, and never-started work; independent detail preservation; pending receipt custody transfer on disposal; no feedback to disposed/recreated ViewModels; metadata-unconfirmed, clear-request, interrupted and rejected-clear feedback; per-generation acknowledgement; admission rejection state neutrality. | 13/13 candidate-bound host tests passed. No physical heap, renderer, or OS-copy erasure conclusion follows. |
| `U-VAULT-CLIPBOARD-OWNER-TEST-CLEANUP-001` | The test class owns its synthetic mutable fixture arrays through teardown. | Its `@After` cleanup clears tracked buffers in a `finally` block after ViewModelStore cleanup; the same candidate-bound 13-case result exercises success and exceptional/cancelled copy paths. | Test-fixture cleanup and caller ownership are evidenced at host level; JVM heap absence is not asserted. |

## Candidate-bound execution evidence

The clean detached checkout was at the exact commit/tree above. The retained Gradle invocation was:

```text
./gradlew.bat :core:common:testAndroidHostTest :core:common:ktlintCheck :feature:vault:testDebugUnitTest :feature:vault:ktlintCheck --console=plain --no-daemon
```

The execution passed. The focused Android clipboard adapter report records 33/33 cases; `VaultViewModelTest` records 19/19; the Vault feature task also emitted `VaultClipboardOwnershipTest` at 13/13, zero failures/errors/skips. Core Common and Vault KtLint passed. The newly retained XML is `candidate-3b-test-results/TEST-com.chimali.feature.vault.internal.VaultClipboardOwnershipTest.xml` (SHA-256 `F84135EA8530F8B3F3CD1552B527DE3394DF9AC41D9570AC7AE6DAE954536614`).

## Candidate inventory field-completeness check

A read-only check of the exact candidate-bound `source-inventory.json` found 640 usage rows. All 640 have a non-empty application owner, at least one classification ID, at least one evidence ID, a status, and at least one declared acquisition terminal event. The 640 rows reference 22 distinct classifications. Platform-boundary references occur in 139 rows (146 references, including six rows with multiple boundaries) and span all 18 canonical boundary IDs; 501 rows have no boundary ID. The absence of a boundary reference does not itself establish that no platform boundary applies, so each such row still needs an explicit applicability rationale. These field checks demonstrate inventory completeness only; they do not verify the semantic accuracy of owners, terminal events, outcome assertions, or linked evidence.
### Diagnostic boundary applicability decisions

The candidate review resolved the 15 production/shared-source usages found with diagnostic findings but no boundary ID. None requires a `BND-UI-*` exception: no listed source renders or inputs secret text through a platform UI. `BND-ERR-001` is canonically scoped to `CLS-KEY-001..005` and `CLS-VAULT-001`; it is not assigned to the other classification families without a register change. These decisions concern platform-text-boundary applicability only. They do not certify logger output, persisted destinations, failure-path behavior, or release reachability; those remain under T122.

| Usage | Source-level boundary disposition | Basis |
|---|---|---|
| `U-APP-STARTUP-PERMISSION-LOG-001` | No secret text boundary | Emits only a fixed warning after a Boolean denied-status check; permission names/statuses are not emitted. Host and API 33/API 35 direct-Logcat assertions cover that property; runtime destination remains T122 evidence. |
| `U-BT-HID-AUTH-IMPL-OWNER-001` | No UI text boundary; no `BND-ERR-001` class scope | Current logger statements are fixed lifecycle messages; the paired-host name is owned and assessed separately under UI boundary rows. |
| `U-CORE-BUILDVARIANT-IOS-001` | No text or diagnostic boundary | iOS actual returns the Boolean `Platform.isDebugBinary`; it does not format or emit text. SEC065-LOG-029 is not evidence of a sink in this source file. |
| `U-CTAP-GETASSERTION-LOG-001` | No UI text boundary; no `BND-ERR-001` class scope | Current messages use fixed labels, credential-count metadata and bounded timeout values; no credential/RP/user text is passed to the logger. |
| `U-CTAP-MAKE-001` | No UI text boundary; no `BND-ERR-001` class scope | Current diagnostic fields are algorithm/policy values and fixed operation text; RP/user owners are not passed to these log statements. The prior dynamic attestation-format emission is covered by SEC065-LOG-058. |
| `U-FIDO-BLE-GATT-HOST-LOG-025` | No UI text boundary; no `BND-ERR-001` class scope | Current messages are fixed callback/operation labels and omit platform status/address values. |
| `U-FIDO-BT-CONFIG-DEVICE-LOG-001` | No UI text boundary; no `BND-ERR-001` class scope | Emits a fixed configuration-resolved message without device configuration values. |
| `U-FIDO-HMAC-PROCESSOR-OWNER-001` | No UI text boundary; no `BND-ERR-001` class scope | Current messages are fixed labels plus output byte count; salt, PRF input and output bytes are not formatted. |
| `U-FIDO-LOOKUP-TRACE-CONTEXT-001` | No UI text boundary; telemetry scope remains T122 | Owns process-local numeric correlation state; no text formatting occurs in this context owner. |
| `U-FIDO-LOOKUP-TRACE-LIFECYCLE-001` | No UI text boundary; telemetry scope remains T122 | Manages numeric trace cookies/thread IDs across coroutine transitions; no text formatting occurs in this lifecycle owner. |
| `U-FIDO-LOOKUP-TRACE-SECTION-001` | No UI text boundary; telemetry scope remains T122 | Defines async trace sections around fixed operations; does not render application secret text. |
| `U-FIDO-LOOKUP-TRACE-SINK-001` | No UI text boundary; telemetry destination remains T122 | Direct sink emits numeric cookies, thread ID and Boolean pairing/acceptance fields; no secret text is formatted. Actual candidate destination coverage remains incomplete. |
| `U-FIDO-SEARCHABLE-MIGRATION-CANCEL-001` | No UI text boundary; no `BND-ERR-001` class scope | Current cancellation/error diagnostics are fixed and cause-free; database row values are not included. |
| `U-FIDO-TRANSPORT-ERROR-CONTRACT-001` | No UI text boundary; no `BND-ERR-001` class scope | Contract represents cause-free result codes and operation outcomes, not platform text. |
| `U-FIDO-TRANSPORT-SETTINGS-LOG-OWNER-001` | No UI text boundary; no `BND-ERR-001` class scope | Emits fixed read/write operation messages without throwable causes or setting values. |
## Remaining T121 gaps

- This reconciliation covers six clipboard/Vault usage rows, not all 640 candidate usage rows. The inventory still has no normalized per-owner cleanup-obligation table that independently records applicability, rationale, assertion, and outcome for success, rejection, partial initialization, cancellation, session termination, disposal, replay and borrower join.
- The other canonical classifications and boundaries still need row-by-row owner/outcome assessment. Structural links and resolvable IDs do not prove semantic completeness.
- Candidate 3b iOS clipboard native compilation/runtime remains Unverified. External clipboard/provider/renderer copies and heap release are not established by these host tests.
- Uncovered owners and unresolved retention findings must remain open until individually assessed; this report does not close them by absence of a matching test name.

Accordingly, this evidence closes only the listed Android/Vault host-test assertions for the exact candidate. T121 remains open, and no overall release acceptance is asserted.

## Canonical register usage crosswalk

The candidate structural reconciliation compares all inventory references with the canonical registers and the 14 configured Gradle modules. The tables below make the per-row usage counts explicit. `Open-language` counts statuses whose free text contains terms such as “open”, “remain”, “unverified” or “unresolved”; `test-reference` counts evidence-ID text that mentions a test, regression, assertion or instrumentation. These are triage indicators only: neither count proves an assertion exists or is applicable.

### Classifications

| Canonical classification | Inventory usages | Open-language statuses | Test-reference text | Disposition |
|---|---:|---:|---:|---|
| `CLS-VAULT-001` | 125 | 97 | 47 | Referenced; owner/outcome audit remains open. |
| `CLS-VAULT-002` | 31 | 23 | 18 | Referenced; owner/outcome audit remains open. |
| `CLS-VAULT-003` | 64 | 45 | 36 | Referenced; owner/outcome audit remains open. |
| `CLS-VAULT-004` | 0 | 0 | 0 | Dormant policy for a future exact-match index; candidate 3b has no producer, consumer, stored token or owner outcome to assess (see `t121-cls-vault-004-dormant-classification-disposition-candidate-3b349c-20261124.md`). |
| `CLS-KEY-001` | 48 | 35 | 10 | Referenced; owner/outcome audit remains open. |
| `CLS-KEY-002` | 19 | 14 | 8 | Referenced; owner/outcome audit remains open. |
| `CLS-KEY-003` | 52 | 42 | 27 | Referenced; owner/outcome audit remains open. |
| `CLS-KEY-004` | 19 | 17 | 9 | Referenced; owner/outcome audit remains open. |
| `CLS-KEY-005` | 11 | 9 | 6 | Referenced; owner/outcome audit remains open. |
| `CLS-KEY-006` | 5 | 2 | 3 | Referenced; owner/outcome audit remains open. |
| `CLS-FIDO-001` | 189 | 140 | 93 | Referenced; owner/outcome audit remains open. |
| `CLS-FIDO-002` | 205 | 146 | 97 | Referenced; owner/outcome audit remains open. |
| `CLS-FIDO-003` | 4 | 3 | 2 | Referenced; owner/outcome audit remains open. |
| `CLS-FIDO-004` | 62 | 48 | 19 | Referenced; owner/outcome audit remains open. |
| `CLS-FIDO-005` | 15 | 11 | 11 | Referenced; owner/outcome audit remains open. |
| `CLS-FIDO-006` | 27 | 24 | 5 | Referenced; owner/outcome audit remains open. |
| `CLS-FIDO-007` | 11 | 8 | 6 | Referenced; owner/outcome audit remains open. |
| `CLS-FIDO-008` | 38 | 29 | 23 | Referenced; owner/outcome audit remains open. |
| `CLS-FIDO-009` | 17 | 14 | 4 | Referenced; owner/outcome audit remains open. |
| `CLS-FIDO-010` | 2 | 2 | 0 | Referenced; owner/outcome audit remains open. |
| `CLS-ERR-001` | 98 | 59 | 53 | Referenced; owner/outcome audit remains open. |
| `CLS-PLATFORM-001` | 7 | 2 | 3 | Referenced; owner/outcome audit remains open. |
| `CLS-PLATFORM-002` | 7 | 5 | 0 | Referenced; owner/outcome audit remains open. |

### Platform and diagnostic boundaries

| Canonical boundary | Inventory usages | Open-language statuses | Test-reference text | Disposition |
|---|---:|---:|---:|---|
| `BND-UI-001` | 21 | 12 | 2 | Referenced; renderer/owner outcomes require individual review. |
| `BND-UI-002` | 18 | 17 | 2 | Referenced; physical/OS outcomes remain bounded separately above. |
| `BND-UI-003` | 4 | 4 | 1 | Referenced; owner outcomes remain open. |
| `BND-UI-004` | 0 | 0 | 0 | No active candidate 3b usage after the seed QR renderer was disabled; retained only as a historical boundary (see `t121-devtools-qr-boundary-reconciliation-candidate-3b349c-20261124.md`). |
| `BND-UI-005` | 13 | 7 | 0 | Referenced; owner outcomes remain open. |
| `BND-UI-006` | 4 | 3 | 1 | Referenced; owner outcomes remain open. |
| `BND-UI-007` | 4 | 3 | 0 | Referenced; owner outcomes remain open. |
| `BND-UI-008` | 9 | 8 | 3 | Referenced; owner outcomes remain open. |
| `BND-UI-009` | 11 | 10 | 4 | Referenced; owner outcomes remain open. |
| `BND-UI-010` | 4 | 1 | 1 | Referenced; owner outcomes remain open. |
| `BND-UI-011` | 4 | 4 | 2 | Referenced; owner outcomes remain open. |
| `BND-UI-012` | 3 | 3 | 2 | Referenced; owner outcomes remain open. |
| `BND-UI-013` | 1 | 1 | 0 | Referenced; iOS runtime and owner outcomes remain open. |
| `BND-UI-014` | 3 | 3 | 2 | Referenced; owner outcomes remain open. |
| `BND-SYS-001` | 1 | 1 | 0 | Referenced; provider/runtime limitation and application-owner assertions remain to reconcile. |
| `BND-SYS-002` | 1 | 1 | 1 | Referenced; provider/runtime limitation and application-owner assertions remain to reconcile. |
| `BND-SYS-003` | 2 | 2 | 2 | Referenced; provider/runtime limitation and application-owner assertions remain to reconcile. |
| `BND-ERR-001` | 42 | 29 | 25 | Referenced; diagnostic destination assertions remain a separate open gate under T122. |

The classification totals exceed 640 because a usage can carry multiple classifications; boundary totals likewise count each usage reference. This crosswalk proves identifier resolution and makes open language/test-reference gaps searchable, but does not infer non-applicability or pass status. Every remaining owner/outcome requires a source-backed assertion or an explicit reason that the outcome cannot occur for that owner. The currently retained material does not yet provide that evidence for all rows.
