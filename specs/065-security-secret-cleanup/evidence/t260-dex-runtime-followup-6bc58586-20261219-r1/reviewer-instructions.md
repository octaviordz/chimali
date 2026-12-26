# Focused T181/T207 and T260 follow-up review request

Please review the additive T260 packet and return separate, candidate-bound decisions. Review scope and dispositions must not transfer between tasks, registers, candidates, or tools.

## Exact candidate

- Commit `6bc58586fa92ef65ca798495268f2421deab24a5`
- Tree `eee83212ac76b1727cfa003a169216c8b679cfe0`
- Parent `04afa4ca0975e0b218744989d800b4b2d386498a`
- ProGuard rules blob `5c8fca0f619e49328e0a6021c931e0b7ed4a909c`
- `CredentialCryptoProviderTest.kt` blob `3d081bcffc2985f4e6b220f14b908a3dc4768f6a`

## Requested distinct scopes

1. **T260 DEX count/reconciliation:** Assess the original zero observation, the concrete `;->` versus `;.` false-negative mechanism, the unverified 26-call parser result and exact call-site table, and whether the described execution blocker is accurately recorded. Do not treat either all-DEX count as confirmed.
2. **T260 provider/service subset:** Assess the report-only 17-class set comparison and zero-call subset claim with its tool limitations.
3. **T260 telemetry:** Assess the evidence gap. Sender and payload remain Unverified absent event-specific records; do not infer from endpoint names or binary imports.
4. **T260 production-equivalent runtime:** Assess whether requirements and blockers are complete. No 6bc production-signed artifact or runtime test exists. The d882 and 47361726 results are separate candidate evidence.
5. **T181 technical row:** Decide whether static keep-rule/R8 evidence supports any bounded technical disposition, or the row remains Unresolved pending production-equivalent runtime.
6. **T207 mapping row:** Assess the additive mapping correction, the disputed DEX count, static test-source presence versus executed release runtime, and any remaining mapping correction. Keep test-source existence distinct from production execution.

## Integrity and schema note

The preserved T. A. focused response is `inputs/incoming-focused-r8-review-response.zip` (SHA-256 `5dfae5509ebc7d47e85098aafdc5a9f87d2d03e851383128ef0f0098b6a70b69`). Its ZIP CRC and two-entry manifest verify. Candidate, tree, parent and both source blobs match. However, the response CSV contains an unnamed extra column with literal `['']`; the earlier request template had an unnamed trailing cell. The named decision fields and exact row/candidate identities are present, but the CSV is not an exact schema match. Preserve that original response. If you intend it as a formal response overlay, reissue using the corrected `review-response-template.csv` in this packet: exactly 17 named columns and 17 fields per row, with no extra unnamed column.

State reviewer identity/role/date, non-authorship of the relevant implementation/tests, prior participation and actual conflicts. The owner has removed prior review participation alone as a disqualifier, but prior participation must be disclosed. Return the completed CSV, rationale, and SHA-256 manifest.

## Execution restrictions

Do not execute `verify-r8-packet.ps1`, any DEX tool, or substitute parser as part of this review. The DEX run requires applicable approval and demonstrated outbound-network denial. No indirect invocation may bypass approval. No raw event-specific Visual Studio telemetry record or production signing identity/authorized device is present in this packet. T260, T181, and T207 remain open pending their separate criteria; no production/release, hosted integration, publication, or promotion acceptance is implied.
