# Independent reviewer instructions — T260 cdddfe92 provider-state runtime

Please review the additive evidence folder `t260-provider-state-runtime-cdddfe92-20261219-r2` and verify `SHA256SUMS.txt` before relying on any file. Preserve the earlier sealed packets and the predecessor failure packet unchanged.

Candidate binding:
- Commit: `cdddfe926577fe0027f9d8242f6049f04d7947cb`
- Tree: `76686a20bda3eb7b5bf9c4fd191da9f29c9085bf`
- Parent: `d882912acb6f17c1087a077d70295b99257259bc`

Please provide a candidate-bound disposition and rationale for:

1. Whether the release-variant APKs, with R8 enabled and signed by the newly created local self-signed identity, satisfy the specific authorized “production-equivalent release target” requirement. The key is not an existing Play/publisher identity. If that criterion requires an organization or publisher signing pipeline, state that explicitly.
2. Whether the exact-candidate Nokia 5.4/API 31 result (4/4 tests, no skips) adequately demonstrates the four provider-state instrumentation cases. Confirm the report/device binding and the observed `synthetic-sentinel:bc-absent` branch. Do not describe it as testing platform-provider replacement.
3. Whether the source changes and host tests adequately address cross-classloader registration serialization, insertion result checking, incomplete snapshot handling, restoration failures, and lock release, within the stated limits.
4. Whether the APK paths and hashes, V2 signer digest, source patch and run logs provide sufficient provenance. Note the missing contemporaneous pre-build Git status/submodule receipt and missing installed-byte hashes; the included post-run receipt cannot cure those gaps. A subsequent default-ADB restart attempt failed (`could not read ok from ADB Server`), so the physical device rerun could not be performed in this continuation. Decide whether to accept the bounded runtime evidence with these limitations or require a fresh clean-checkout rerun with before/after receipts and installed-byte capture. If APKs must be transferred into a separate review environment, request that before treating binary verification as independently reproduced.
5. Which T260 gates remain unresolved: DEX count reconciliation/approval, telemetry attribution, any production/publisher signing prerequisite, T181/T207 dispositions, and separate integration/release/publication criteria.

Please record reviewer identity, role, review date, independence/conflicts, exact candidate/tree, disposition for each requested scope, evidence references, rationale, accepted limitations, unresolved prerequisites, and a SHA-256 manifest for the response. Do not infer overall T260 closure, production acceptance, release readiness, hosted integration, publication or promotion from this packet. Keep DEX and telemetry findings separate from this provider-state runtime assessment.


