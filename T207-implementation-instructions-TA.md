# T207 implementation instructions

**T. A. · Independent security reviewer · 15 December 2026**

Proceed with T206 verification and T207 reconciliation now. The two source reassessments are available. Target publication is a separate decision and does not block this work.

## Locate the evidence

- Implementation worktree — `D:\octav\source\repos\.worktrees\chimali\sec065-t176-c90dcff6`
- Task record — `specs/065-security-secret-cleanup/tasks.md` in that worktree. Paths below beginning with `evidence/` are relative to this specification directory.
- Unpacked response — `D:\octav\source\repos\Chimali\T207-TA-20261215\`
- Transfer copy — `D:\octav\source\repos\Chimali\T207-TA-20261215.zip`
- ZIP SHA-256 — `ff1c6fa12d0ed1107d401b0beb8911e0dd6ad7c8ddf9b8ebd10f312a61130616`

If working on another machine, obtain the response ZIP or the complete unpacked response with its manifest. This instruction sheet alone is insufficient to update the ledger. Read the applicable AGENTS.md, coverage plan and latest task entries. Check for newer evidence and avoid duplicating an existing intake.

## T206 — Verify and record the response

1. Verify the ZIP hash if using the archive. Verify all five files in `SHA256SUMS.txt`. Preserve the response and previous revisions unchanged. Record the verified copy in a new evidence directory.
2. Use `evidence/t207-t188-defect-reassessment-request-20261215/reviewer-instructions.md` and the sealed `evidence/t189-independent-review-package-b19dc8b-20261214.zip`. Verify its SHA-256 `cd996eff8506dfc7358dabab4d9ac6c61349aa7efbd78f3f21d265cf60ff663c` and nested manifests.
3. Compare `source-review.csv` with R5 `source-remediation-r4/review-inputs/t188/t188-rejected-findings.csv`. Require the same header, order, two unique IDs and unchanged packet-owned fields. Confirm all six reviewer fields are populated per row. Verify the owner-confirmed independence statement in `findings.md` and the source, patch and test report references in `evidence.txt`.
4. If a check fails, identify the affected file or field, record the expected and actual values, and withhold the affected update. Do not edit the sealed response to make it pass.

## T207 — Apply only the two candidate decisions

Both decisions apply to commit `f5c86b1db57df8926b6a335992ea84c9892f01bf`, tree `303f346161f123c3e049d6f963188371db17a76b`.

| Review item ID | Disposition | Scope |
|---|---|---|
| `USAGE-U-FIDO-LEGACY-REPOSITORY-IMPL-OWNER-001` | Accepted with limitations | Legacy registration rejects incomplete requests without fabricating a credential ID. |
| `USAGE-U-FIDO-USER-CONSENT-REPOSITORY-IMPL-001` | Accepted with limitations | Consent persistence, projection, error handling and bounded cleanup evidence. |

- Create a new revision from the latest verified T206 tracking and T207 ledger. The original references are `evidence/t206-t188-response-verification-20261214/` and `evidence/t207-current-136id-reconciliation-r1-20261214/`.
- Preserve the original 96-row T188 response, the 136-ID ledger and the separate 83-row T181 overlay. The immutable CSV fields deliberately reference `c90dcff6`. Retain its historical rejections and record the new findings against the exact candidate separately. Carry forward all limitations and leave unrelated decisions unchanged.
- Link `consent-addendum.csv` to the consent row. Do not count it as a third finding. Keep the test-only commits `31c85c6` and `b19dc8b` separate from the candidate coverage capture.
- Recompute counts, check for duplicate or missing IDs, compare membership before and after, and show the two-row delta. Update existing tasks only where the evidence meets their full criteria.

## T212 and T213 — Check publication status separately

The latest task entry records a failed live GitHub lookup and a cached index for historical run `5826020c`. Recheck for a newer authenticated decision and remote receipt. The cached index cannot establish current publication.

- Corrected target — `9aa76764-f77f-4b47-bd12-40336055c271`
- Target manifest SHA-256 — `e1741b5c20f2888fe3b632c071fa70674f684f59a713be2308114c4ab78b57a5`
- Candidate — `a0b10a86-890e-4e9f-9025-43f21214f3c4`

If authorization is absent, keep publication pending and return the prepared exact-run proposal. This handoff grants no publication authority. Only after separate authenticated owner/admin approval, guarded publication and verified remote archive and index read-back may the canonical comparison run. Preserve the earlier blocked decision and submit the new comparison for separate independent review.

## Return to the owner

Provide the verification record, revised ledger and two-row delta, before/after counts, task-status changes, evidence paths and a SHA-256 manifest. Identify any unresolved checks and the next decision needed. Use existing T206, T207, T212 and T213 tracking. Keep T189 open pending all applicable criteria. No release, production, hosted integration or promotion approval follows from this handoff.
