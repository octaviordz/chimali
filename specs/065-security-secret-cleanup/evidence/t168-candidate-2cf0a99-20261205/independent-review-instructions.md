# Independent security review instructions — candidate 2cf0a99

## Scope

Review the exact candidate commit `2cf0a99fd0a6cd834fa78d54af3f46afd49a9fce` / tree `e31e5db2b5642527429d2e9aa5380389d98a961f` and capture `d7160b74-d02b-4149-8a40-a119394ddae7`. This is a candidate-specific security review of the 348-row source inventory, related runtime/heap evidence, and prior review concerns. The earlier e3ea020 dispositions do not carry forward.

Confirm your reviewer independence and record your name/role and date in your disposition. Do not change candidate source, packet-owned identity/evidence fields, or the original blank CSV template.

## Verify the packet

From the repository root, run:

```powershell
python specs/065-security-secret-cleanup/evidence/t168-candidate-2cf0a99-20261205/verify-packet.py
python specs/065-security-secret-cleanup/evidence/t168-candidate-2cf0a99-20261205/verify-candidate-source-inventory.py
```

Both commands should exit successfully. Review the exact candidate source and evidence referenced by the packet. The restricted raw heap captures are outside Git at `D:\temp\SEC065-heap-audit-candidate-2cf0a99-20261205`; request controlled access if you need those raw files. Do not copy raw HPROFs into the repository or include secret-like contents in the response.

## Complete the row review

Copy `t168-independent-review-response-template.csv` to `t168-independent-review-response-completed.csv`. For each of the 348 rows, fill all five reviewer-owned columns:

- `reviewer_assertion_adequacy`
- `reviewer_runtime_applicability_and_evidence`
- `reviewer_heap_applicability_and_evidence`
- `reviewer_disposition`
- `reviewer_rationale`

Assess each row against candidate 2cf0a99. Cite the exact source path/hash and applicable candidate-bound report/evidence. Use `Unresolved` when applicability, behavior, lifecycle, or supporting evidence is missing or too weak. Use `Accepted with limitations` only for the narrow behavior directly supported by evidence, with the unverified scope stated. If evidence does not apply, explain why; do not infer acceptance from source presence or a passing unrelated suite.

Specifically reassess:

1. Clipboard assertions and behavior after ordinary process termination and force-stop.
2. Exceptional/cancellation cleanup paths.
3. Bluetooth error and exception handling, including the removed `:core:bluetooth` module treatment.
4. Test-report attribution and the exact-candidate report audit.
5. Inventory descriptions, including the corrected LocalProfile and PRF rows and the five proposal-hash mismatches recorded in `inventory-refresh-summary.json`.
6. FIDO `hmac-secret` support/advertising and signed assertion behavior.
7. Synthetic vault deletion and its storage-erasure limits.

The supplemental evidence does not establish production signing/R8, hosted integration, live CTAP2/HID behavior, OEM-wide behavior, native/provider/OS storage erasure, or physical-media erasure. Keep those limitations explicit. The API 35 `shrunkDebug` vault test uses synthetic data and is not evidence of real-user-data deletion.

## Return these review artifacts

Keep the original packet and blank template unchanged. Put the reviewer response in a separate sibling folder, for example `t168-independent-review-response-2cf0a99-YYYYMMDD/`; do not add reviewer files to the candidate packet directory. Its verifier intentionally requires the original 348-row template to remain blank and checks the packet's complete file set and hashes. Return:

1. `t168-independent-review-response-completed.csv` with all five reviewer fields populated for every row.
2. `t168-independent-review-disposition.md` with reviewer identity/role, independence statement, date, overall disposition, row totals by disposition, exact candidate/run identity, rationale, and accepted limitations.
3. `t168-independent-security-review-findings.md` with concise findings, including any release-blocking issue and evidence that remains unresolved.
4. `t168-independent-review-final-SHA256SUMS.txt` covering the completed response and both review documents.

An overall `Pending` or `Not approved` disposition is appropriate if material rows remain unresolved. Do not mark T168 complete or the candidate ready for integration/release solely because the comparison passed; the retained decision is comparison-only and promotion-ineligible.
