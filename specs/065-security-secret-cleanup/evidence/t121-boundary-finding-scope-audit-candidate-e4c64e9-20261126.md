# T121 boundary finding scope audit — candidate `e4c64e9`

Date: 2026-11-26  
Candidate: `e4c64e947bc9d06740c30068d764570d536a2a39` / tree `a8acf6c59230d2a6e69de89d35aaba65d08acabc`  
Inputs: completed independent review in `t121-independent-review-outcome-candidate-e4c64e9-20261126.md`, its 637-row worklist, and 497-row blank-boundary subset.

## Finding under reconciliation

The reviewer dispositioned 24 `CLS-ERR-001` usage rows as `Needs correction` because they lack `BND-ERR-001`; the 25th correction is the separate unverified credential-ID comparison. The review outcome characterizes the 24 as production error-text/diagnostic emitters.

The current canonical boundary register in `docs/security/platform-text-boundaries.md` scopes `BND-ERR-001` to `CLS-KEY-001..005` and `CLS-VAULT-001`, and describes the Android Logcat/crash-reporting path through `PrivacyScrubbingLogWriter`. The historical Feature 065 owner/outcome reconciliation (`evidence/clipboard-owner-outcome-reconciliation-candidate-3b349c-20261122.md`, section 3) explicitly says this boundary is not assigned to other classification families without a register change. Thus the reviewer’s 24 mappings require either a deliberate canonical scope change or a focused correction to the row-level applicability decisions; adding the IDs to inventory alone would leave the canonical register inconsistent.

## Source-level spot check

The flagged set includes different kinds of owners: Android diagnostic emitters (for example `AndroidFidoBleGattServerHost` and `TransportSettingsViewModel`), generic error/result representations (`DomainError`, `Outcome`, `FunctionalCatching`), test-only capture infrastructure (`CapturedDiagnostics`), UI/error-state owners (`Fido2ErrorHandler`, onboarding navigation/view-model/state/UI), an iOS build-variant helper, and vault error text. These do not all cross the same Android diagnostic sink. Source comments in `Outcome.kt` also instruct callers not to log or stringify its error values. These examples are enough to show that the 24 rows need a row-specific boundary applicability reconciliation; they do not establish that any particular mapping is wrong or right without checking each owner and sink.

## Disposition

The product owner directed that the existing canonical boundary scope remain authoritative. No `BND-ERR-001` IDs were added to the canonical register or source inventory. The independent review record is preserved unchanged. A focused reviewer follow-up packet requests row-level reconsideration of all 24 findings under the existing scope: `evidence/t121-boundary-scope-reviewer-followup-candidate-e4c64e9-20261126.md`. T121 remains open pending the reviewer response. If the reviewer identifies a usage that directly crosses the existing Android diagnostic sink, the response must trace that exact source/sink path; UI and test-only owners should receive their own applicable boundary rationale rather than inheriting the Android logging boundary by classification name.