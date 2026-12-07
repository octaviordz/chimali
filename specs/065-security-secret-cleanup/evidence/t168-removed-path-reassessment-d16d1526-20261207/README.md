# T168 removed-path reassessment — candidate `d16d1526`

## Purpose

This addendum gives the independent reviewer exact-candidate evidence for two rows left `Unresolved` in the d16 review response because their historical source paths are absent from the candidate:

- `U-FIDO-HMAC-PROCESSOR-OWNER-001`
- `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001`

It supplements, and does not alter, the reviewed packet or the reviewer’s completed CSV, findings, disposition, or hashes. It requests reassessment only; it does not assign new dispositions or claim T168 closure.

## Exact candidate binding

- Candidate: `d16d1526bbbabce5454528f84f1b8f0891486e53`, tree `da06f9a54bc4324f91f1e1b666e79377bb2d4c39`.
- Capture: `3d40a43e-33b4-43fd-9bf4-a2c959488763`.
- Historical source-removal/refactor commit: `d55cabaa1d58fbab7d7009187ddbf7ee824f277e`.
- Current independent review: `D:\temp\t168-independent-review-response-d16d1526-20261207\`; the two rows are `Unresolved` there because their old candidate paths have empty source digests.

## `U-FIDO-HMAC-PROCESSOR-OWNER-001`

The historical `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessor.kt` existed immediately before `d55cabaa` (SHA-256 `c7f2a3eeaa03d57a0d895c20bf0a098a07ad9d5be4eb9e490e5bea81ed966982`) and was deleted by that commit. It is absent from d16.

The current `CredentialBoundHmacDeriver.kt` (SHA-256 `46259c0aa9710bb5315208198e8e6b6bc08edfddc2c87fc21e0ac9d9223489a0`) is a credential-bound local PRF derivation component; this addendum does not claim it is equivalent to the removed CTAP extension processor. The exact-candidate `AssertionExtensionOutputProvider.kt` (SHA-256 `657107fb3ad0b14099495d1e632d2a735e2900c4fad58840d03255cbb2caa2f0`) documents fail-closed behavior: CTAP `hmac-secret` key agreement, salt authentication, and encrypted output are not implemented; `GetInfo` does not advertise it and the provider returns no extension bytes.

The sealed d16 capture contains these relevant host reports:

- `Ctap2Fido21FlagsTest`: 6/6 passed; report SHA-256 `932c0fcdcbc107be182b1913c4d4c5489ef7479f418b36dd902d4c75f47628fd`.
- `AssertionExtensionOutputProviderTest`: 2/2 passed; report SHA-256 `fdb483956e3c442e0408e1c2b0068ba50d457f8df7ae23867f165433963a3f50`.
- `GetAssertionSignedAuthenticatorDataTest`: 3/3 passed; report SHA-256 `7a06f9816a48c710dd88de25ba73af97d8a6d24de1be417b853b38f2ed792a02`.

These tests support the narrow claim that unsupported `hmac-secret` is not advertised or returned while ordinary assertions are signed. They do not establish live CTAP/HID interoperability, full request-buffer lifecycle erasure, provider copies, or that the old processor’s historical owner obligations are all inapplicable. Please reassess whether the historical row can be closed as no active CTAP `hmac-secret` owner, or should remain `Unresolved` under those limits.

## `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001`

The historical path `feature/fido2/src/macrobenchmark/kotlin/com/chimali/fido2/performance/CredentialListScrollBenchmark.kt` existed before `d55cabaa` (SHA-256 `d5589a46a2abe443bd8582f8059b6f9759dd641601d22e47ad502f8c2eace48c`) and was removed during the macrobenchmark module extraction/refactor. The d16 candidate contains `macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt` (SHA-256 `b7be8cb1fc9f1750a17ea08e5ce1a53eab26428ead0957062e9ec7c83c25f36f`).

The new file is a substantial rewrite (201 lines versus the prior 57), so this addendum makes no source-equivalence claim. The d16 canonical capture has no `CredentialListScrollBenchmark` suite/report. Earlier-candidate macrobenchmark evidence does not transfer. The reviewer should decide whether the old path’s inventory row should be mapped to this candidate source while retaining its runtime/rendering assertion as `Unresolved` pending an exact-d16 macrobenchmark run.

## Reproduction

Run `python verify-removed-path-reassessment.py` from this directory. The verifier checks candidate and refactor identities, old/current source hashes, all three candidate JUnit reports and counters, the absence of a d16 macrobenchmark report, and this addendum’s checksum manifest. It is read-only and does not edit the sealed candidate packet or review response.
