# T122 no-finding rationale spot-check — crypto emitters — 2026-11-24

## Candidate and sources

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- `PostQuantumCrypto.kt` candidate-content SHA-256: `ee04f180563c91fd57ea20f0289d2cbddd7b26b241cd10bd9f50dff49674f189`.
- `Fido2CryptoService.kt` candidate-content SHA-256: `7a014fd1f8a72f44082ceb0fe518e2db8a28d4334fc11a2db8c91996e3019edf`.
- The two source rows have an empty finding-ID cell in the frozen census and per-source disposition. `assessment.md`'s T029/T035 unlinked-emission review names these two files and explains why no disclosure finding is assigned.

## Semantic spot-check

Candidate source inspection confirms four `PostQuantumCrypto` log messages are fixed literals, with no RP, credential, seed, provider, exception or signing-input interpolation. `Fido2CryptoService.cryptoFailure` logs its `operation` parameter; every callsite passes one of the fixed `PUBLIC_KEY_DERIVATION_FAILED` or `SIGNING_FAILED` constants, and its returned crypto error uses a fixed fallback. This supports the narrow conclusion that these five emissions do not require a sensitive-value finding.

The retained physical API 29/API 35 probes forced the selected provider failures and observed the fixed messages while synthetic provider, seed hex/Base64 and signing-input markers were absent. `PostQuantumCrypto` also recorded cleanup of the synthetic seed buffer. The exact reports are `t122-post-quantum-crypto-physical-api29-api35-candidate-3b349c-20261123.md` and `t122-fido2-crypto-service-physical-api29-api35-candidate-3b349c-20261123.md`.

## Limits

This is an implementation-side semantic spot-check, not an independent review. It supports the no-finding rationale for these two source rows only. Release/private-file routing, other branches and provider-owned key retention remain unverified, and the other 54 disposition rows have not been covered by this spot-check. T122 remains open.
