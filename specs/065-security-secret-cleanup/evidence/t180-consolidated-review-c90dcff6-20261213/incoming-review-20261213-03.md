Please give the third-party agent these follow-up tasks:

1. **Preserve the latest reviewer response** in the c90 worktree and update `tasks.md`, `handoff.md`, `evidence/index.md`, and the security backlog to reflect that the review remains incomplete. Do not record provisional observations as final row dispositions.
2. **Record the new verification results:**
  - V2 zip SHA-256 matched `65262eda36bc1be0d424cf1174f56497cc713b4c346904152f7604384012a67d`.
  - Package verification passed 652 files; T180 verification passed 19 files.
  - The T170 semantic verifier passed against the evidence in the candidate checkout, including candidate and build binding, both interruption receipts, and teardown.
  - Git comparison confirmed the presence/absence relationship for all 25 inventory additions and six removals. This does not decide their security mappings.
3. **Address the benchmark evidence portability gap.** Include the five prior API 29 Perfetto traces and their hashes in the transfer package if available, then rerun the included benchmark verifier. If they cannot be included, retain the limitation explicitly and do not describe the package as sufficient to reproduce that verification. Preserve the prior API 35 benchmark failure and distinguish it from a confirmed product defect.
4. **Prepare the package for the remaining independent review.** Keep the existing 136-row template and immutable fields intact. Ensure the reviewer can access candidate source and test assertions as well as reports, and document any verification that requires a Git checkout. Regenerate and verify the manifest and zip hash after changes.
5. **Request the full row-by-row review.** Obtain explicit decisions and rationale for all 105 usage rows and 31 inventory rows, including assertion adequacy, runtime and heap applicability, limitations, and missing evidence. Verify the returned manifest, exact ID set, column order, and immutable fields before publishing separate counts for accepted limitations, confirmed defects, missing evidence, and external release gates.

**Keep T168 open.** The candidate’s comparison-only capture does not establish release, signing, R8, hosted-integration, or production acceptance.

I have not updated the third party’s `tasks.md`: that worktree is outside my writable workspace.
