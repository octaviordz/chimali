# T260 follow-up review request: separate T181 and T207 decisions

Please issue **two separate candidate-specific dispositions** for `USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001`. The recent three-scope T260 response does not answer this request: its C decision is about DEX-count reconciliation and telemetry, not the separate T181 technical and T207 evidence-mapping decisions.

## Exact source and evidence

- Candidate: `6bc58586fa92ef65ca798495268f2421deab24a5`
- Tree: `eee83212ac76b1727cfa003a169216c8b679cfe0`
- Parent: `04afa4ca0975e0b218744989d800b4b2d386498a`
- T181 row and T207 row: `USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001`
- Source path: `feature/fido2/proguard-rules.pro`, candidate Git blob `5c8fca0f619e49328e0a6021c931e0b7ed4a909c`
- Candidate-bound test source: `app/src/androidTest/kotlin/com/chimali/CredentialCryptoProviderTest.kt`, Git blob `3d081bcffc2985f4e6b220f14b908a3dc4768f6a`
- Primary evidence packet: `t181-production-r8-evidence-6bc58586-r2-20261219.zip`, SHA-256 `ba75ca7335c8c13ae4b338a38fdcdfc84a18c0566eb8b9938628f0a37aab4c7a`; its 15-entry folder manifest is `evidence/t181-production-r8-evidence-6bc58586-r2-20261219/SHA256SUMS.txt`.
- Latest R12 T181/T207 ledgers bind this row as `Unresolved`; their hashes are recorded in `decision-basis.md`.

The packet is from a dirty worktree; it asserts only the enumerated Gradle/ProGuard inputs match the candidate. It records release R8 mapping and DEX observations, but no release APK was assembled, signed or installed and no reflective crypto runtime test was executed. `CredentialCryptoProviderTest` is present at the candidate and tests synthetic EC, Ed25519 and ML-DSA-65 JCA operations, but it has not been run against a production-signed release target. The later `47361726` local-key provider-state runtime result is a different candidate and different test; **do not transfer it** to this row.

## Questions

1. **T181 technical decision:** Does the R8 evidence support any bounded technical disposition for the row, or must it remain `Unresolved` pending production-equivalent release execution? State exactly what the static evidence proves and what it does not.
2. **T207 mapping decision:** Is the evidence mapped to this canonical row correctly and without overclaiming? Assess the distinction between keep-rule/mapping evidence, DEX call counts, test-source presence and actual runtime coverage. State any mapping correction needed.

The separate T260 DEX review remains `Unresolved`; no DEX tool or parser should be executed as part of this request. The packet's `verify-r8-packet.ps1` invokes `dexdump`; **do not run it** unless the applicable approval has been granted and network denial is demonstrated. Hash/CRC/manifest verification can be performed without executing that script.

## Response requirements

Complete both rows in `review-response-template.csv`. For each row preserve the exact task/register/row/candidate binding; provide disposition, rationale, cited evidence, accepted limitations and required follow-up. State reviewer identity/role/date, non-authorship of the relevant implementation and tests, prior participation and conflicts. Prior review participation alone is not disqualifying under the project owner's revised rule, but it must be disclosed. Return the completed CSV, a concise rationale note and a SHA-256 manifest. Preserve all supplied packets and prior responses unchanged.

Do not infer T260, T181 or T207 closure overall, DEX reconciliation, production signing, release readiness, hosted integration, publication or promotion from these two dispositions.
