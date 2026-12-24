# Reviewer instructions — T188 source remediation reassessment

Please assess the two source-remediation rows below for exact candidate `f5c86b1db57df8926b6a335992ea84c9892f01bf` / tree `303f346161f123c3e049d6f963188371db17a76b`.

## Before review

1. Verify SHA-256 for the consolidated `t189-independent-review-package-b19dc8b-20261214.zip` (`cd996eff8506dfc7358dabab4d9ac6c61349aa7efbd78f3f21d265cf60ff663c`) and included `t189-t213-review-response-20261215.zip` (`f9a6ccb7d55f68381580f76f928c49aceeaa24029e0e3f51002e1df653b4e89f`). Verify every nested manifest and preserve the archives unchanged. The separate original R5 packet is `t189-remediation-review-handoff-r5-f5c86b1-20261214.zip` (SHA-256 `a68fb360b0ef0f4c4c587daa35ee083f85eb73da78b3e0290c2dbf83277d0953`).
2. In the consolidated package, read `independent-review-instructions.md`, the R5 source-remediation instructions, and the `31c85c6`/`b19dc8b` follow-up instructions. Review the exact source snapshot, patches, test sources and reports. Confirm you authored neither the original T188 response nor the T189 implementation.
3. Keep source review separate from coverage comparison. T213 accepts the capture and removal proof only for their capture scope; the `f5c86b1d` comparison is historical and the newer candidate comparison remains blocked pending accepted target publication.

## Required row decisions

Return separate decisions for:

- `USAGE-U-FIDO-LEGACY-REPOSITORY-IMPL-OWNER-001`: verify that invalid legacy registration now fails closed with a meaningful validation result and does not fabricate a credential ID or imply successful registration. Assess direct call reachability, behavior, focused test evidence and remaining limitations.
- `USAGE-U-FIDO-USER-CONSENT-REPOSITORY-IMPL-001`: verify DAO persistence/read behavior, projection, malformed UTF-8 handling, limits, downstream failures, cancellation and cleanup of DAO buffers and already projected domain owners. Inspect the `31c85c6` and `b19dc8b` test-only follow-ups separately; check that the companion factory mock invokes the real factory and explain what the projected-owner assertion proves. State clearly that these later test commits are not part of the `f5c86b1d` capture.

The prior supplemental reviewer reported that the 31c85c6 follow-up ran in a worktree containing unrelated changes; do not present its 6/6 result as clean-checkout execution. Verify the source/report hashes and exact test tree for both follow-ups, and state whether that provenance limits the weight of the assertions.

For each row provide the complete reviewer fields required by the source-review template: disposition, assertion adequacy, runtime applicability/evidence, heap applicability/evidence, limitations, and rationale. Cite exact source paths, tests, reports, commit IDs, and hashes. Mark unsupported claims unresolved; distinguish a bounded acceptance from production or release acceptance.

## Response package

Create a new sibling response directory. Include a completed response CSV containing exactly the two requested IDs, a disposition/findings document, and a SHA-256 manifest. Preserve packet-owned columns, IDs, and column order exactly. Include reviewer identity/role/date and an explicit independence statement. Do not edit the original T188 response, the sealed R5 packet, or the T213 response.

This review does not decide corrected-target publication, canonical comparison acceptance, T189/T207/T168/T181 closure, release readiness, production signing/R8, or hosted integration.
