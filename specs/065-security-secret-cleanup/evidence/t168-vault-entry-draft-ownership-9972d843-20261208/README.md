# T168 vault entry draft ownership supplement — candidate 9972d843

This author-run supplement provides focused ownership evidence for the three candidate rows:

- `U-VAULT-PASSWORD-ENTRY-UI-001` — `PasswordEntryScreen.kt`
- `U-VAULT-CARD-ENTRY-UI-001` — `CreditCardEntryScreen.kt`
- `U-VAULT-NOTE-ENTRY-UI-001` — `SecureNoteEntryScreen.kt`

## Candidate and test binding

The implementation and test sources are bound to candidate commit `9972d843a02d1f924519e8c8f5875feb67ea22d6`, tree `e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b`. The focused JVM test run was executed from descendant `7238d50b4b9526834fc7a420a57ed6276e3380ac`; the intervening changes under `specs/` do not modify any `feature/vault` source. The exact `feature/vault` diff from the candidate to the execution commit was empty.

`MutableDraftFieldTest` passed 4/4. Its `typedDraftsOwnAllMainFieldsAndRedactDiagnostics` case constructs each of the three typed draft owners, writes synthetic values to their mutable fields, retains borrowed buffers, calls each draft's `clear()`, and asserts every retained buffer contains only NUL characters. The remaining cases cover replacement wiping, borrowed slice wiping, closed-owner behavior, failure during replacement, and redacted diagnostics.

The existing candidate-bound physical API 29 UI supplement, `../t168-vault-ui-api29-9972d843-20261208/`, separately reports 21/21 `VaultOwnershipNavigationTest` cases across PASSWORD, CREDIT_CARD, and NOTE, including discard, failed-save retry, backgrounding, graph disposal, and restoration behavior. Its test source and UI report are unchanged from candidate 9972. The three screen sources each bind a `DisposableEffect(draft)` cleanup to `draft.clear()` and clear drafts on successful save / applicable cancel paths.

## Scope and limitations

This evidence supports the typed draft owners' clearing behavior and demonstrates that the corresponding screens are exercised in separate physical-device UI tests. The JVM test does **not** directly observe each screen's private draft array at Compose disposal, and the UI tests do not inspect those arrays. It therefore does not prove that each `DisposableEffect` ran or that Compose `String`, renderer, IME/autofill, OS, or native/provider copies were erased. It also does not establish release R8/signing, heap reachability, persistent storage/WAL/media erasure, or real-secret behavior. Keep the three rows unresolved unless the independent reviewer finds the combined source and test evidence adequate for a narrowly scoped disposition.

No reviewer-owned CSV or disposition was changed. This supplement is not part of the canonical capture and does not change comparison, promotion, publication, integration, or release status.

Run `python verify-entry-draft-ownership.py` from this directory to verify source bindings, report identity/counters, and checksums.
