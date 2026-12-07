# T168 Independent Review Follow-ups — Candidate `b8859f87`

Date: 2026-12-02

## Candidate and review state

- Candidate commit/tree: `b8859f87c101eb07edc8a6412166fadab1ec0e35` / `21a4afea277fba8833bb51625c66d135eed7beea`.
- Original response CSV: `evidence/t168-independent-review-response-b8859f87-20261201/t168-independent-review-response-completed.csv`, SHA-256 `700d71ef53b957b499b388d67999b0b74f77ca37e6666d21faea6cda64d90886`.
- Original overall disposition: Pending, SHA-256 `14f1990e2a11bba3833c3ce4b11369c3f49cf2eec4e747f30254b2c5e210ef3a`.
- Effective tally through prior accepted addenda: 9 accepted with limitations / 338 unresolved. These follow-ups have not changed the tally or original reviewer artifacts.

## Follow-up 1 — clipboard cleanup under process lifecycle

Review `evidence/t168-clipboard-force-stop-b8859f87-20261202/independent-review-handoff.md` and its four-entry `SHA256SUMS.txt`. Paired physical Mi A2/API 29 observations show a clear request submitted 37 ms after the 30-second deadline while the target remained runnable, then an observer-confirmed absent clip. After force-stop, no target terminal outcome was available and the synthetic marker remained after the deadline; an external observer later cleared it after an ownership check.

Please disposition `U-CLIP-TARGET-AUDIT-ACTIVITY-001` and `U-CLIP-OBS-HOST-CTRL-027`. Keep force-stop cleanup Unverified unless evidence supports a narrower conclusion. Do not attribute the observer's clear to the target.

## Follow-up 2 — replacement and ownership-unavailable behavior

Review `evidence/t168-clipboard-replacement-b8859f87-20261202/independent-review-handoff.md` and its six-entry `SHA256SUMS.txt`. On the Mi A2/API 29, the observer replaced the synthetic clip before the scheduled callback. The target returned `SkippedOwnershipUnavailable` without a clear attempt; the observer still saw the replacement afterward. Two corrected runs report a limited pass; the first harness false failure is preserved. The updated classifier accepts an ownership-unavailable outcome only when independent observation says `replaced`; marker-match remains a failure. A separate observer ownership-check receipt verifies the synthetic replacement cleanup.

Reassess the same two clipboard target/controller rows. The target did not prove it read and identified the replacement, and the later observer cleanup is not target cleanup.

## Follow-up 3 — clipboard DI row

Review `evidence/t168-clipboard-di-resolution-b8859f87-20261202/independent-review-handoff.md` and its two-entry manifest. Exact-candidate `VaultPasskeyWiringTest#productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder` resolves `ClipboardManagerService` from the production graph and both isolated module orders in the passing API 35 report. This corrects the rationale for `U-APP-CLIPBOARD-DI-001`, which said the test only checks that Koin exists. Assess DI resolution only; lifecycle cleanup, heap, and production signing/R8 remain outside the test.

## Follow-up 4 — Application trim callback

Review `evidence/t168-app-session-trim-b8859f87-20261202/independent-review-handoff.md` and its two-entry manifest. The exact-candidate API 35 `WalletSessionMemoryPressureCallbackTest` resolves the production Application/provider graph, directly invokes three severe trim levels, and verifies session-generation fencing. This corrects the claim that no b8859 runtime evidence exists for `U-APP-SESSION-TRIM-001`. It does not induce actual memory pressure or prove OS delivery, borrower cancellation, or complete cleanup.

## Follow-up 5 — other mapped API 35 instrumentation

Review `evidence/t168-runtime-attribution-b8859f87-20261202/independent-review-handoff.md` and its two-entry manifest for:

- `U-APP-SHELL-OVERLAY-001` and `U-APP-SHELL-OVERLAY-TEST-001`: two API 35 ATD app-shell tests passed using synthetic UI/navigation state; no real secret owner or cleanup is exercised.
- `U-SEC065-FIDO-013-PAIRED-LIFECYCLE-TEST`: one API 35 ATD paired-device lifecycle test passed using a synthetic device; this is not live Bluetooth HID or a real host disconnect.
- `U-WALLET-TRIM-CALLBACK-TEST-001`: same directly invoked trim callback test as Follow-up 4; no real OS pressure was induced.

These reports correct claims that the exact-candidate tests did not run. Their narrow assertions do not prove broader secret cleanup or platform behavior.

## Reviewer response requested

Provide one dated candidate-specific addendum with reviewer identity/role, candidate commit/tree, hashes reviewed, and separate row dispositions/rationales for these eight unique rows: `U-CLIP-TARGET-AUDIT-ACTIVITY-001`, `U-CLIP-OBS-HOST-CTRL-027`, `U-APP-CLIPBOARD-DI-001`, `U-APP-SESSION-TRIM-001`, `U-APP-SHELL-OVERLAY-001`, `U-APP-SHELL-OVERLAY-TEST-001`, `U-SEC065-FIDO-013-PAIRED-LIFECYCLE-TEST`, and `U-WALLET-TRIM-CALLBACK-TEST-001`. Preserve the original response CSV and Pending disposition. Do not infer integration or release readiness. T168 remains open.
