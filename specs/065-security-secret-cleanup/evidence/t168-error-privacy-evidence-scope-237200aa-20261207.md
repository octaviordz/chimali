# T168 shared error privacy evidence scope — 2026-12-07

Candidate context: `237200aa3f4e05c346e8cb3f4be27aaff600b07a`. The existing working-tree host run retained by `t168-pre-candidate-proto-sync-20261207/` contains `FunctionalCatchingPrivacyTest` with 4/4 passes, no failures/errors/skips. This is pre-candidate host evidence outside canonical capture 8910af3d. Report checksum and source bindings below were verified; no new test execution is implied.

Report: `t168-pre-candidate-proto-sync-20261207/reports/TEST-com.chimali.core.common.result.FunctionalCatchingPrivacyTest.xml`

Report SHA-256: `7ed1c02b9b819ef23d72a333cd6bcb6d1ba42331fac8ed25734fd35118f4bace`

## Exact source bindings

- `core/common/src/commonMain/kotlin/com/chimali/core/common/result/DomainError.kt`: `12071edde398743fd4e2e0ab2632315073f3376223b8aeb162cad4c3a12b4b62`
- `core/common/src/commonMain/kotlin/com/chimali/core/common/result/Outcome.kt`: `ba1b768eb2481e8dad04b85d15b48b9f3d7eb10e1c89082471147207ba7371c4`
- `core/common/src/commonMain/kotlin/com/chimali/core/common/result/FunctionalCatching.kt`: `d07732565c38cd50e547ffedae4662e239bac970ef488b43824972b12b4b9b2c`
- `core/common/src/commonTest/kotlin/com/chimali/core/common/result/FunctionalCatchingPrivacyTest.kt`: `4664a56903c68a7bca3d9ee94d1cf28379da99bd6ed883ecd7380849599f05ff`

## Requested row reassessment

- `U-CORE-FUNCTIONAL-CATCHING-001`: the default failure helper produces a fixed message and null cause; cancellation and fatal errors propagate. The supplied `errorMessage` remains caller controlled, and arbitrary `onError` mappings are not sanitized by the generic helper.
- `U-CORE-DOMAIN-ERROR-MODEL-001`: the test inspects only the helper-produced UnknownError. Generic DomainError values can retain arbitrary messages/causes; their safety is caller/destination dependent. No general diagnostic redaction claim follows.
- `U-CORE-OUTCOME-ERROR-CAUSE-001`: the tested helper does not retain its caught cause; the generic Outcome.Error wrapper does not sanitize its payload. Fatal errors bypass the mapping callback in the tested runCatchingOutcome case. This does not test every mapping or diagnostic consumer.

Record any reassessment in a separate reviewer addendum. Runtime/heap/provider retention, every logging consumer, production R8/signing and integration remain unverified here. Original reviewer dispositions remain unchanged; T168 remains open.
