# T189 remediation review packet — revision 3

This packet presents the current uncommitted remediation patch against baseline commit `c90dcff66996510ae0f74a2b2fbf94654fe0fc55` (tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`). It is a **source patch review**, not a new candidate capture, integration approval, or release approval. The complete source snapshot in `source-snapshot/` is authoritative; the patch file contains tracked-file changes only, while the snapshot also includes new host tests.

The patch addresses the two T188 rejected rows:

- `USAGE-U-FIDO-LEGACY-REPOSITORY-IMPL-OWNER-001`: the legacy registration endpoint no longer returns a fabricated credential ID; it fails closed because it does not receive MakeCredential options/challenge. The existing complete MakeCredential/use-case path remains separate.
- `USAGE-U-FIDO-USER-CONSENT-REPOSITORY-IMPL-001`: consent repository operations now use SQLDelight, service success depends on persistence success, recent reads project rows into owned domain models, and RP lookup/read buffers are erased. The repository queries return all matching records (needed for statistics/time-range callers); the service applies its requested emission limit and erases remaining owners on limit completion or failed downstream emission.

## Validation performed

`validation/test-results/` contains all 190 XML reports from the final `:feature:fido2:testAndroidHostTest` run. The final run used Gradle 9.6.0, JetBrains JDK 21 from the local D: Gradle cache, and the existing read-only dependency cache. Result: **1,419 tests, 0 failures, 0 errors, 0 skipped**. `git diff --check` passed.

During development an intermediate test run exposed a test assertion that incorrectly expected an erased `SensitiveText` to have length zero. Its length is fixed; the final test checks that every owned character is the zero character. The final full suite above passed after that correction.

## Review requested

Please independently assess the two affected T188 rows against the packet source and test evidence. For each row, return all six reviewer fields: assertion adequacy, runtime applicability/evidence, heap applicability/evidence, limitations, rationale, and disposition. Also examine:

1. Whether persisting consent through the current DAO is correct, including the existing plaintext `rp_id` column and hashed lookup index.
2. Whether read projection, malformed UTF-8 handling, cancellation propagation, per-call limits, and sensitive-buffer ownership are sound.
3. Whether failing closed on the legacy `Fido2RepositoryImpl.registerCredential` API is the right compatibility behavior, or whether the unused API should instead be deprecated/removed.
4. Whether tests sufficiently cover success, failure, malformed stored values, cancellation and downstream failure.

The final source review must not claim device, heap, production R8/signing, hosted integration, or release behavior. If issues remain, identify exact source path and required follow-up. Keep this response separate from R4. No release or production acceptance is requested.

## Exact scope and provenance

- T188 response source: `evidence/t188-independent-review-response-c90dcff6-20261214/`.
- T188 response manifest previously verified: 96 unique IDs, exact handoff scope, immutable inputs preserved, six reviewer fields populated; 44 accepted with limitations, 50 unresolved, 2 rejected. The response CSV SHA-256 is `a368f9330950c83ada319b8058c3b542172ffdf55d35a9b5bc1f65d128a6f0bc`.
- `t188-rejected-findings.csv` contains the two affected row records as returned by the reviewer.
- The packet is not a refreshed candidate. After review, the remediation must be committed/captured on an exact candidate and independently reassessed before either T188 row or T189 can be closed.
