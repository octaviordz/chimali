# Independent review handoff — Feature 065 candidate 3b349c90

**Status:** Reviewed on 2026-11-22; the repository owner returned `Accept with limitations` for candidate 3b349c90. The prior disposition for candidate 26276441 remains separate and is not silently transferred.

## Exact candidate and prior review

- Candidate commit: `3b349c903db7fa495133d29e71d9ebc802980ef0`.
- Candidate tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Parent/previously reviewed candidate: `2627644114f95f7f0c33e7448abc5e0f3961cc26` / tree `82661bc30660c8ca77a69207e2c246f83caf3109`.
- The owner-reviewer attested in this session that they did not author or materially edit the remediation; Codex performed the candidate implementation work. The reviewer returned the candidate-specific disposition `Accept with limitations` on 2026-11-22. The earlier review remains a separate scope; no broader organizational conflict declaration was supplied.

## Candidate source delta

The source delta adds atomic receipt/snapshot handling, bounded Android supersession metadata, and distinct scheduled-clear rejection feedback. Changed paths include:

- `core/common/src/commonMain/kotlin/com/chimali/core/clipboard/ClipboardManagerService.kt`
- `core/common/src/androidMain/kotlin/com/chimali/core/clipboard/AndroidClipboardManagerService.kt`
- `core/common/src/iosMain/kotlin/com/chimali/core/clipboard/IosClipboardManagerService.kt`
- `core/common/src/androidHostTest/kotlin/com/chimali/core/clipboard/AndroidClipboardManagerServiceTest.kt`
- `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultViewModel.kt`
- `feature/vault/src/test/java/com/chimali/feature/vault/internal/VaultViewModelTest.kt`
- `app/src/clipboardAudit/java/com/chimali/security/ClipboardTargetCopyActivity.kt`
- `tools/security/run-clipboard-observation.ps1`

The source-inventory hash comparison and owner-path delta are recorded in `evidence/source-inventory-reconciliation-candidate-3b349c-20261122.md` and `evidence/clipboard-owner-inventory-delta-20261122.md`. The candidate-bound T117–T119 host rerun is recorded in `evidence/clipboard-receipt-host-candidate-3b349c-20261122.md`: on a clean detached checkout of the exact commit/tree, `AndroidClipboardManagerServiceTest` passed 33/33, `VaultViewModelTest` passed 19/19, and both KtLint checks passed. The two retained XML reports and SHA-256 values are listed in that report and the evidence index. These results cover only the stated host suites.

## Evidence retained from candidate 26276441

- The Mi A2/API 29 clipboard matrix remains tied to candidate 26276441. Locked/sleep post-wake removal is Unverified; API 28 was waived.
- Four physical ASUS/API 35 Java-heap cohorts for passkey, vault note, vault password/card, and wallet recovery/derivation received a separate supplemental `Accept with limitations` disposition. That review accepted unknown-origin unrooted matches and Java-heap-only scope; no physical, native, provider, or OS erasure claim was made. The raw HPROFs and marker dictionaries remain in the restricted store described in `evidence/heap-artifact-access.md`.
- The FIDO host run and local CI reports identify candidate 26276441. The original FIDO aggregate HTML and focused XML are unavailable at their recorded hashes; their original digests remain preserved and affected records remain Unverified.

These results are historical candidate-262 evidence. This packet does not change their revision or assert that they automatically cover candidate 3b349c90.

## Candidate 3b review checklist

1. Inspect the exact commit and tree above, especially the receipt admission/status synchronization and acknowledgment/abandonment/custody-transfer interleavings.
2. Assess whether Android supersession metadata is bounded and whether clear rejection is distinguished from unreadable ownership and from successful removal.
3. Review the Vault caller's cleanup-unconfirmed feedback and receipt acknowledgment behavior.
4. Confirm the limits: iOS native build/runtime is unverified; physical clipboard behavior has not been re-run against this candidate; the locked/sleep post-wake result remains Unverified; diagnostic destination reconciliation and complete T121 owner/outcome mapping remain open; T123 capture stopped before tests because the frozen policy does not declare five app roots; and the stale FIDO report artifact remains open. The candidate-bound host rerun does not close these separate gates. The exact incomplete capture is recorded in `evidence/regression.md` and the evidence index.
5. Review how the prior candidate-262 heap evidence applies to the source delta, without broadening the Java-heap-only findings.
6. Confirm that the separate candidate 3b349c90 disposition and the stated independence basis are recorded in `independent-review-candidate-3b349c-20261122.md`. Overall release acceptance remains Unverified / not accepted until all required gates have dispositions.

## Reviewer disposition

- Reviewer: repository owner, applying the session's prior non-authorship attestation.
- Disposition: `Accept with limitations` for the exact candidate commit/tree above.
- Recorded in: `independent-review-candidate-3b349c-20261122.md`.
- Limits: unresolved owner/outcome mapping (T121); incomplete diagnostic destination/per-emitter evidence (T122); T123 coverage capture stopped before tests because five app source roots are absent from the frozen policy; no physical clipboard rerun for candidate 3b; locked/sleep post-wake removal and iOS native runtime remain Unverified; historical FIDO XML is unavailable at its original digest; prior heap evidence remains scoped to candidate 26276441 and Java-heap-only limits.
- This review is not overall release acceptance.
