# Independent reviewer instructions — T189 coverage accounting

## Independence and scope

Review this supplement together with the sealed R5 candidate packet `evidence/t189-independent-review-package-b19dc8b-20261214.zip`. Before reviewing, state your name/role and affirm whether you authored the original T188 response or T189 implementation. The reviewer must be independent of both. If you cannot affirm independence, return the technical notes as supplemental only; do not present them as an independent disposition.

This request is limited to `T189-CANDIDATE-COVERAGE-COMPARISON`. The source and consent-test CSVs in `reviewer-response/` are preserved for context; they do not need to be re-reviewed unless you choose to reassess them. Do not change the sealed inputs.

## Required checks

1. Verify this supplement's `SHA256SUMS.txt`, the response's own `reviewer-response/SHA256SUMS.txt`, and the outer R5 package manifest. Confirm the candidate, target, capture, accepted baseline, trusted harness and canonical decision identities against the original packet.
2. Independently recompute the module sums and repository counters from the retained `counters.json` and XML files for both the candidate and accepted target. Confirm that only `OutcomeKt` and `FunctionalCatchingKt` account for the module-versus-repository instruction-total differences.
3. Inspect retained class inventories and report input-selection logic. Determine whether the report XMLs prove that equivalent class bytes and unique denominators were used for module and repository measurements. Do not treat matching source names or matching `counters.json` and repository XML as proof of matching compiler outputs.
4. Decide whether the repeated candidate/target pattern is adequately explained and acceptable under the plan's requirement for compatible unique denominators. If not, identify the exact collector/verifier correction or clean recapture needed before accepting the coverage comparison.
5. Return a disposition (`Accepted`, `Accepted with limitations`, `Unresolved`, or `Rejected`), evidence-specific rationale, limitations, reviewer identity/independence statement, and a SHA-256 manifest for the response. Preserve the returned response and this packet unchanged.

## Boundaries

The coverage run remains bound only to candidate `f5c86b1db57df8926b6a335992ea84c9892f01bf` / tree `303f346161f123c3e049d6f963188371db17a76b`, run `089dd2ef-5681-423b-846d-09e39dfdde68`, compared with accepted transformed-target run `5826020c-430c-4dc2-82cd-3bee8014a5ae`. Test-only commits `31c85c6` and `b19dc8b` have no coverage captures. Do not infer release readiness, production signing/R8, hosted integration, publication, promotion, T168/T181 closure, or broader security acceptance.
