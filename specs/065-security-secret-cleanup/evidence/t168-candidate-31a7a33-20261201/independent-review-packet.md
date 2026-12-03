# T168 Candidate Security Review Packet — `31a7a33`

Date: 2026-12-01  
Candidate commit: `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e`  
Candidate tree: `b0318380cb0466f59bf8ece7be91c73a81570a03`  
Branch: `lab/or/chimali`

## Review scope

Please independently review the exact candidate above, including its source changes and the candidate-bound evidence listed below. Use `t168-independent-review-response-template.csv` for all 347 usage outcomes. The template is bound to this candidate's 731-file / 637-usage source inventory; it includes 347 review rows, 346 existing source paths, and one moved or newly mapped source path. All reviewer fields are intentionally blank. Reviewers should verify each source mapping, assertion, runtime/heap applicability, and disposition; preserve unresolved platform/provider/production limits as unresolved.

This is a refreshed candidate review. The prior candidate `15473c612ff89c472805f945170854afad6d0bc3` remains **Do not approve** with 343 original outcomes unresolved. Its completed response and supplemental review are historical, candidate-bound records and are not edited or automatically carried forward here. The reviewer should state explicitly which prior findings carry forward, are resolved by this candidate, or remain unresolved.

The prior candidate's supplemental review is recorded in `../t168-candidate-15473c6-20261201/t168-independent-review-follow-up-response-15473c6-20261201.md` (SHA-256 `3f3e7036a0bf001a2be8945e2baf8ed61775c48db9bc67b0dc553c535d4bf2ef`). G.H. gave narrow acceptances with limitations for 8 of 13 supplemental items and left 5 unresolved; that addendum did not change the original 347-row **Do not approve** disposition. Treat those outcomes as context only. Reassess the affected claims against `31a7a33` and its evidence, and record any carried-forward, resolved, or still-open finding in this candidate's review.

## Candidate validation available

- Full `tools/local-ci.ps1 -NoFix -NoConfigurationCache` completed successfully on this exact commit in 162.8 seconds. It ran the configured KtLint, Detekt, release lint, compile, unit-test, and KMP Android host-test stages. This is local CI, not hosted integration or candidate coverage comparison.
- The full `VaultPasskeyWiringTest` class passed 4/4 on physical Xiaomi Mi A2 / API 29 and 4/4 on API 35 ATD. It includes the synthetic encrypted-vault deletion and buffer-clearing case. Reports, build identities, and limitations are in `vault-delete-shrunkdebug-20261201/` and its `SHA256SUMS.txt`.
- The exact candidate tree passed the dedicated synthetic P-256 app-process restart test on physical Xiaomi Mi A2 / API 29 and API 35 ATD: registration passed 1/1 and recovery/assertion signing after force-stop passed 1/1 on each device. This was built from a clean detached checkout of the exact commit/tree. The `shrunkDebug` build is debuggable, so it does not validate production R8 or signing. Transcripts and hashes are in `exact-candidate-process-restart-20261201/` and its `SHA256SUMS.txt`.
- The candidate's `AuditTimestampMappingTest` passed 5/5 in a focused host run, and its XML reports five distinct display names, resolving the specific repeated-name case flagged for that suite. The `feature/fido2` source subtree matched the candidate commit during the run; unrelated app-test isolation edits existed in the test worktree. See `test-name-remediation-worktree-20261201/` for XML, hash and scope limits. This is not a full clean candidate test-report attribution audit.
- The 347-row candidate worklist has zero `canonical_inventory_file_rationale` cells containing `Fido2Initializer`. The historical removed benchmark path is mapped to `macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt` with status `Moved or newly mapped`. This structured check addresses those two inventory-description/path concerns for reviewer reassessment; it does not dispose the affected owner-outcome rows.
- The latest full app instrumentation run on the modified worktree reports 22 tests total per device, 18 passed and 4 gated heap-audit skips, with no failures/errors. `VaultPasskeyWiringTest` now clears every aggregate-returned vault/passkey state it reads or executes. Static checks passed; no HPROF was captured. These app-test edits are uncommitted and not part of the exact candidate. See `worktree-app-test-state-cleanup-20261201/`.
- A further test-only ownership sweep on the same modified worktree clears states returned by core Vault aggregate service/replay tests and FIDO2 passkey aggregate service tests. `:core:data:testDebugUnitTest` passed 56/56 across 9 XML reports, focused `PasskeyAggregateServiceImplTest` passed 18/18, and both test-source KtLint checks passed. These sources are uncommitted and not part of candidate `31a7a33`; the XML and exact source hashes are in `aggregate-state-owner-cleanup-worktree-20261201/`.
- An implementation-author source audit checked the current candidate's production aggregate consumers. `VaultRepositoryImpl` and `CredentialRepositoryImpl` clear successful caller-owned aggregate states in `finally` blocks; the audit records exact source hashes and its narrow limits in `aggregate-return-owner-source-audit-20261201.md`. This is source inspection only and does not close the independent review or provide runtime/heap evidence.
- Current source inventory: `candidate-source-inventory.json`; its generation is candidate-bound to the commit and tree above.
- Candidate source response worklist: `t168-independent-review-response-template.csv`.

## Relevant remediation areas

The candidate changes the following security-relevant source/test areas since candidate `15473c6`:

- Vault repository save/delete ownership, exception sanitization, and cancellation cleanup, with expanded integration tests.
- User-preference serializer byte-array cleanup on normal and exceptional paths, with common tests.
- Clipboard scheduled-clear receipt handoff when the caller exits abnormally, with a host regression.
- The production Koin clipboard binding assertion and synthetic vault deletion instrumentation coverage.
- Heap inspection and candidate evidence corrections that withdraw earlier weak-reference-based retention interpretations.

### hmac-secret scope and signing

At this candidate, `AssertionExtensionOutputProvider.encode` intentionally returns `null` until the complete CTAP key-agreement, salt-authentication, and encrypted-output protocol is implemented. `GetInfo` omits `hmac-secret`, and the host tests `AssertionExtensionOutputProviderTest.unsupported hmac-secret request produces no authenticator extension output` and `Ctap2Fido21FlagsTest.t056b getInfoResponse advertises implemented FIDO2_1 extensions only` assert those fail-closed behaviors. `GetAssertionUseCase` adds extension data and sets the authenticator-data extension flag only when the provider returns non-null; a normal assertion still uses the standard credential signing and counter path. The separate PRF/HmacSecret helper and CBOR model tests are not evidence that the extension is active in the production GetAssertion path. No live Bluetooth HID or relying-party interoperability test was performed; the reviewer should assess unsupported `hmac-secret` as an explicit product limitation and keep transport/runtime behavior unresolved.

Please inspect the source and tests at the candidate commit itself. Relevant files include `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultRepositoryImpl.kt`, `feature/vault/src/test/java/com/chimali/feature/vault/internal/VaultRepositoryImplIntegrationTest.kt`, `core/common/src/commonMain/kotlin/com/chimali/core/common/datastore/UserPreferencesSerializer.kt`, `core/common/src/androidMain/kotlin/com/chimali/core/clipboard/AndroidClipboardManagerService.kt`, `app/src/androidTest/kotlin/com/chimali/di/VaultPasskeyWiringTest.kt`, and `app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt`.

## Candidate capture and baseline status

An exact clean capture was attempted for `31a7a33` in run `7c17c065-b142-47be-95d0-3a07110fe08a`, but it is **Incomplete** and cannot support canonical comparison: the app suite reported 4 failures and 4 gated heap-audit skips out of 22 tests. `StartupTest` and three production vault/passkey graph tests failed because the candidate's synthetic heap-audit Koin fixture opened a second DataStore against the app's `user_preferences.pb`; the resulting exception was `There are multiple DataStores active for the same file`. The capture produced no canonical counters or production inventory. The run and failure explanation are retained in `coverage-capture-attempt-7c17c065-20261201/`.

The implementation worktree contains an uncommitted test-fixture correction that gives the synthetic DataStore a per-run cache file and isolates the vault/passkey test storage. The modified-worktree app suite passed 22 tests per device on Mi A2/API 29 and API 35 ATD (18 passed, 4 gated heap-audit skips, 0 failures/errors), as recorded in `worktree-app-test-state-cleanup-20261201/`. Those changes are not in exact candidate `31a7a33`; after they are committed into a refreshed candidate, a new clean candidate capture and canonical comparison are required. Do not treat the incomplete run or modified-worktree suite as candidate-bound coverage evidence. Prior comparison and runtime/heap captures are tied to earlier commits and must not be represented as `31a7a33` evidence.

The published transformed target baseline is tied to original target `f1fd56baf8641cea99edc7fafa8725fdda21044c` / tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`; the protected remote `origin/main` was rechecked at that exact commit. The local `lab/or/main` ref at `99b2dd619625be9ac84f52e2fc976e83ea6dc6d8` is a separate local branch and is not the protected remote target. The authorized AGP 9.5.1 transformation was independently reviewed, owner/admin accepted, guarded-published, and read back as run `5826020c-430c-4dc2-82cd-3bee8014a5ae` (tested tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`). This published baseline can be used for the non-promotable canonical comparison against the current remote main, with transformed-target provenance preserved; it is not an unmodified main build and does not establish integration promotion. A full candidate-bound capture and canonical comparison for `31a7a33` are still required.

The `shrunkDebug` device test is debuggable; AGP disables code optimization and obfuscation for debuggable builds. It is not production R8/signing evidence. The exact-candidate local CI and device test do not establish hosted integration, process-death/locked clipboard cleanup, broad platform/OEM behavior, provider/native/database/page-cache/media erasure, or release readiness.

## Required reviewer record

Please add a separate response document or fill a copy of the CSV template. Record reviewer name/role, date, independence from implementation, exact candidate commit/tree, artifacts inspected, row-specific dispositions and rationales, accepted limitations, and an overall candidate disposition. Do not alter historical `15473c6` review records. If review is limited to source remediation or the listed vault test, identify that as a focused review and leave candidate-wide approval withheld.
