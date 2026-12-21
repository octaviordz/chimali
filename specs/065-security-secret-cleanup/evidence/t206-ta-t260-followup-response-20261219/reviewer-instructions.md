# Independent review request — T260 interim verification record

## Candidate and scope

Review only `USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001` for candidate `6bc58586fa92ef65ca798495268f2421deab24a5`, tree `eee83212ac76b1727cfa003a169216c8b679cfe0`.

This is an interim evidence-method review. The independent DEX execution has not been approved or run. Do not accept either the original zero-call report or custom-parser count of 26 as reconciled. Do not infer telemetry sender/payload or provider runtime success.

## Verify before review

1. Run `python -I verify_handoff_transfer.py` to verify this folder's manifest, the transfer ZIP sidecar/hash, archive CRC, and exact ZIP member contents. (Alternatively verify the folder manifest and packet ZIP manually.)
2. Run `python -I verify_response.py` to confirm the T.A. response, candidate binding, cited source blobs and original evidence packet manifests.
3. Run `python -I compare_provider_descriptor_sets.py`. Confirm it verifies the original packet and supplement hashes and reproduces the exact 17-of-17 descriptor-set equality. This is explicitly a comparison of retained reports, not an independent DEX parse.
4. Inspect `provider-set-and-method-reconciliation.md` and `dex-execution-approval-request.md` alongside the preserved original and supplemental packet instructions.
5. Inspect `production-equivalent-runtime-test-plan.md` and decide whether the existing candidate-bound `CredentialCryptoProviderTest` covers the required provider behavior when run against the minified production release target, or whether an additional global-registration assertion is needed.
6. Use `requirements-status-matrix.md` to assess whether the evidence correctly distinguishes completed intake from unresolved execution and release gates.

The compact transfer ZIP intentionally does not duplicate the sealed R8/DEX and supplemental ZIPs. The reviewer must also receive those two archives separately from `specs/065-security-secret-cleanup/evidence/` and verify the exact hashes stated in `verification-and-reconciliation.md`.

## Questions to decide

For each item, provide a disposition, rationale, evidence references and limitations:

1. Is the exact 17-name provider/service descriptor set reconciliation faithfully represented and correctly bounded?
2. Does the original verifier's suppression of stderr and lack of `$LASTEXITCODE` checking establish a verification-process weakness? Does the available evidence establish that it caused the reported zero-call result? If not, keep causation unresolved.
3. Is the proposed baksmali/dexlib2 3.0.9 cross-check sufficiently specific and bounded to submit to the applicable automatic approval mechanism? Identify any required controls or missing details. Do not treat this review as the automatic approval itself.
4. Are the candidate-specific T181/T207 limitations and missing production-equivalent runtime evidence accurately preserved?
5. What evidence is still necessary before either DEX count can be accepted and before T260/T181/T207 can be closed?

## Required response

Return reviewer identity/role, independence from the T206 verification author, date, exact candidate/tree, a row-by-row disposition for the five questions above, rationale, evidence references, limitations, and a SHA-256 manifest. Preserve all original packets and responses. Do not change the original T.A. response. Keep T260, T181 and T207 unresolved unless their independent criteria are separately satisfied. No release, production, hosted integration, publication, promotion or task-closure acceptance is requested or implied.

