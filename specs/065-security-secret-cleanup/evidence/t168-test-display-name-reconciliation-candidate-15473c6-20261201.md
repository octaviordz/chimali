# T168 Test Display-Name Reconciliation — Candidate `15473c6`

**Candidate:** `15473c612ff89c472805f945170854afad6d0bc3` / tree `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`  
**Capture:** `823b341b-2232-45b5-bf16-5160fe9d5459`

## Candidate-run report inspection

The candidate capture contains XML for all three suites identified in the prior test-name worktree note. Their generated case names are unique in these exact reports:

| Suite | Cases | Unique names | XML SHA-256 |
|---|---:|---:|---|
| `AuthenticationConsentStateOwnershipTest` | 5 | 5 | `f38ff0b4260f95d4c2af0fcb67dab44c126975817cf979ecab137b01bf70ae7d` |
| `RegistrationOwnerIntegrationTest` | 26 | 26 | `cf075cf4f5071e108decee70ad67a2d5ea3cdb19ef10b28345427b72c1ada163` |
| `BluetoothHidTransportLifecycleTest` | 21 | 21 | `3ba11a8e2a88c3dc09df1c7f6ea815efe0d79c284100b6c102569dfa2096e64d` |

The reports are under `evidence/t168-candidate-15473c6-20261201/candidate-run/reports/tests/feature/fido2/build/test-results/testAndroidHostTest/`. They are covered by that candidate packet's verified SHA-256 manifest.

Across the retained `feature:fido2` test XML, inspection found one duplicated case display name: `[1] before-created` occurs twice in `AuditTimestampMappingTest`, from its relying-party and consent parameterized methods. This is a genuine report ambiguity; it is not the five repeated names claimed in the independent review. The candidate source blob was `2471cbb3c27c709a4cade31e0a38af2d5bd9ee9f7b9c757196f03d4d9e923e88`.

## Remediation in progress

The two `@ParameterizedTest` declarations in `AuditTimestampMappingTest.kt` now include the class, method display name, case index, and arguments in their generated names. The modified source SHA-256 is `9cd6503afd12d99379e2aae8623ec2758228edbccbcbab8028833763ee92b591`. The targeted `:feature:fido2:testAndroidHostTest --tests com.chimali.fido2.data.mapper.AuditTimestampMappingTest` run passed; its generated XML contains five cases with five unique names.

The edit and test run are from the modified working tree and are not part of candidate `15473c6`. The retained `15473c6` reports remain historical evidence for the pre-edit source; the renamed cases still require a refreshed candidate-bound report before this remediation is considered candidate-verified. Test-name cleanup does not resolve any security-owner row by itself.
