# Reviewer instructions — T181 consent repository API

Review this packet against candidate `099d315f36e85ce55b224a3b1ffa3fe527c065b9` / tree `5c0af14c44650e96a485fffaed195b3f8bb08163` only.

1. Verify `SHA256SUMS.txt`, then run `verify_packet.py --repository <repo>` from this directory.
2. Confirm you did not author or materially contribute to the candidate implementation or tests. Disclose prior participation and actual conflicts.
3. Assess T181 row `USAGE-U-FIDO-USER-CONSENT-REPOSITORY-API-001`: the current service callsites, interface ownership contract, implementation cleanup paths, and scope/adequacy of the included existing test sources.
4. Do not treat test source as a passing report: this packet contains no candidate-bound test execution, runtime, heap, or APK evidence. State whether that gap keeps the row Unresolved and identify the minimum evidence needed.
5. Return disposition, rationale, limitations, source/evidence references, reviewer identity/role, independence statement, and response SHA-256 manifest. Do not infer T188 closure, release, production, integration, publication, or promotion acceptance.
