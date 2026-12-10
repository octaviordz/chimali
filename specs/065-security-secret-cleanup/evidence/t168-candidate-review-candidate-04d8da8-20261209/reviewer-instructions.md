# Independent security review instructions — T168 candidate `04d8da83`

## Required disposition

Review the exact candidate commit/tree and capture named in `candidate-binding.json`. Complete every reviewer column in `review-response-template.csv` for all 348 main owner rows and `reviewer_carry_forward_decision` plus `reviewer_rationale` in `removed-row-response-template.csv` for all six removed legacy rows. For each predecessor disposition, explicitly record whether it is accepted for carry-forward, narrowed, changed, or remains unresolved. The predecessor review is context only; blank current reviewer cells are intentional.

The review must cover the assertions, runtime applicability/evidence, and heap applicability/evidence separately. A source or test result alone does not establish runtime cleanup, heap absence, platform behavior, or release behavior. Do not change packet-owned inventory columns. Return completed CSVs plus an overall disposition and a findings document, with checksums.

## Focused reassessments

Reassess these five rows against the candidate delta and exact-candidate evidence:

- `U-APP-MNEMONIC-LEAK-TEST-001`: the existing instrumentation test class gained the assertion response-buffer clear-memory case; five heap-specific methods remain skipped in this standard capture and are covered by a separate `heapAudit` supplement.
- `U-FIDO-ASSERTION-OBJECT-001`: inspect the new test asserting synthetic response arrays are zeroed by `AssertionObject.clearMemory()`, plus its two-device heap supplement. The supplement is source-bound to `001b16e`; verify the relevant non-document source blobs still match `04d8da83`. Record the unrooted-match and managed-heap limitations.
- `U-PREF-PROTO-SEED-001`: inspect the new schema guard in `core/common/build.gradle.kts`. It checks the `.proto` schema against Kotlin serializer fields and is wired to `:core:common:check`; the `.proto` is not used to generate the current serializer. Decide whether this is sufficient for a limited disposition or whether the runtime/wiring gap keeps the row unresolved.
- `U-FIDO-AUTH-PROMPT-STATE-OWNER-001`: inspect `source-snapshot/auth-prompt-selecting-state-reachability.md`. The candidate declares and renders `SelectingCredential` and has cleanup logic, but the source audit found no production constructor or transition that produces it. Decide whether the mapped owner is inapplicable for this candidate or whether the unused path needs a later removal. The note is bounded source analysis, not runtime/heap proof; keep the row unresolved unless your independent review supports a disposition.
- `U-VAULT-PASSWORD-DETAIL-COPY-001`: inspect `clipboard-password-copy/` and `clipboard-process-termination/`. The foreground test passed on API 29 Mi A2 and API 35 ATD; the synthetic clip had sensitive metadata, scheduled cleanup was submitted, and the marker was absent while the target remained alive. The process-termination supplement separately observed the marker still present beyond 30 seconds after ordinary `am kill` on both cohorts, with no target terminal cleanup outcome; an independent observer then ownership-checked and cleared the synthetic marker. One API 35 attempt failed to confirm termination (`Unverified`) and is retained separately from the successful repeat. This shows the process-dependent limitation of scheduled cleanup; it does not show successful app cleanup after process death. The API 35 JSON's `executionMode` says `physical-device` because of a collector labeling defect; device identity artifacts identify the Android Test ATD emulator and are authoritative for device type. Force-stop, clipboard history/sync, heap erasure, and production signing/R8 remain unverified.
- `U-CLIP-OBS-HOST-CTRL-027`: inspect the controller source and process-termination supplement. The collector currently labels every non-synthetic ADB execution as `physical-device`; confirm that this is a metadata defect and do not infer device type from that field. The supplement preserves API 29/API 35 identity receipts and one API 35 termination failure plus a successful repeat.

## Other rows and removed paths

For the remaining 343 main rows, explicitly reassess or accept/reject the exact `3e971cb` predecessor disposition as a carry-forward to this candidate. The exact coverage run and candidate source tree are included. Keep all unsupported runtime, heap, provider/native, storage, OEM, signing, R8 and process-death claims open.

For the six legacy passkey rows, verify the referenced source paths remain absent and decide whether the prior limited acceptance still applies. The current candidate removal proof covers `:core:bluetooth`; it is separate from those legacy passkey source rows.

## Review outcome guardrails

The canonical comparison passed floors, compatibility and regression against the published AGP 9.5.1 transformed target. It remains `TransformedTargetComparisonOnly`, promotion-ineligible, publication Pending, and integration Unverified. Do not grant integration or release approval from this comparison. T168 remains open until the candidate-specific dispositions and remaining release gates are resolved.

## Verification

Before recording a decision, verify the packet:

```powershell
python -B verify.py --repository <candidate-checkout>
```

The separately restricted raw HPROFs may be inspected only through the controlled location provided by the owner. They are not part of this packet.
