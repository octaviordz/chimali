# Independent reviewer instructions

Please begin with this file and `README.md`. Verify `SHA256SUMS.txt`, ZIP CRC, exact candidate/tree/source bindings and the preserved 6bc prior packet before assessing the evidence. Do not modify this packet or the prior sealed packet.

## Eligibility

Confirm that you did not author or materially contribute to the implementations or tests being reviewed. Disclose prior participation and any actual conflict. Prior review participation alone is not a disqualifier under the current owner rule, but implementation/test authorship remains disqualifying. State the basis and limits of your eligibility.

## Required separate decisions

Return a candidate-specific disposition and rationale for each scope below; do not transfer results between commits:

1. **T260 runtime — original 6bc app candidate.** Assess the exact-candidate release-configured test-signed runtime failure (3/4; provider identity assertion failed; ML-DSA operation not reached). Decide whether it satisfies any bounded claim and identify remaining required evidence.
2. **T260 runtime — successor 0083 app candidate.** Assess the release-configured, R8-minified, locally test-signed app and test APK provenance, target package, installed readback, five passing tests, concurrent registration case and observed synthetic-sentinel branch. State exactly what bounded runtime claim is supported and what is not. Do not call it production-signed or a platform-provider result.
3. **T181 `USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001` — 6bc.** Assess the original candidate’s static R8 evidence and the failed 6bc runtime attempt. Provide a separate disposition bound only to 6bc.
4. **T181 same row — 0083.** Assess whether successor runtime evidence changes the bounded disposition for 0083. Do not overwrite or transfer the 6bc decision.
5. **T207 `USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001` — 6bc.** Review the existing candidate-specific mapping clarification and determine what is established versus disputed or absent. DEX count remains unverified; this packet does not run a DEX tool.
6. **T207 same row — 0083.** Assess the mapping for successor source/runtime evidence separately. Do not infer DEX or telemetry resolution.

## Owner signing decision and acceptance wording

The owner authorized temporary local test signing for a release-configured app and instrumentation APK, and explicitly stated no production signing setup exists or is required for this review. Assess that bounded method under the project’s current criteria. If you believe an explicit repository requirement still mandates a production signature, cite its exact path and text. Otherwise do not keep the runtime gate blocked solely because no production key exists. The result must remain described as release-configured and test-signed.

## Preserved independent gates

DEX count reconciliation remains blocked until its separately applicable approval and demonstrated network denial are obtained. `approval-status.md` records the prepared-but-not-submitted request, lack of an approval submission interface in this session, and the no-execution boundary. Do not execute a DEX tool or substitute parser as part of this review. Telemetry sender and payload remain Unverified absent event-specific evidence. Keep production distribution signing, release readiness, hosted integration, publication, promotion and overall task closure outside these decisions.

## Response format

Return a completed response CSV preserving all packet-owned columns, with one row for every exact scope above, plus a rationale document and SHA-256 manifest. Include reviewer identity/role/date, eligibility statement, candidate commit and tree per row, disposition, rationale, evidence references and accepted limitations. State whether you independently reran any workload; these instructions request evidence review, not another device run.
