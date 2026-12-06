# T168 removed-source reconciliation — candidate 01b1d8a

## Purpose

This supplement traces the two historical source paths that the independent review marked `Unresolved` because they no longer exist in candidate `01b1d8a`. It binds the removals and current replacement paths to the exact candidate tree and to reports retained in capture `ed64c21a`. It does not change the reviewer-owned response or transfer any disposition.

## Bound identities

- Candidate commit/tree: `01b1d8ac76f4be3e93498b2fcd1b8f995861d1ca` / `5e9342d1a4030efc643a985853cf1d85e5bce902`.
- Capture run: `ed64c21a-7130-4c12-af91-1b949e1b8076`.
- Removal commit: `d55cabaa1d58fbab7d7009187ddbf7ee824f277e`, an ancestor of the candidate; parent `ebbfcd4c97d9f8803ec6a81aed750ec44bd4c47c` contains both former paths.

## `HmacSecretProcessor.kt`

The old Android source path was deleted in the removal commit. Its parent-tree bytes have SHA-256 `c7f2a3eeaa03d57a0d895c20bf0a098a07ad9d5be4eb9e490e5bea81ed966982`; the candidate tree has no entry at that path. The candidate contains `CredentialBoundHmacDeriver.kt` (SHA-256 `46259c0aa9710bb5315208198e8e6b6bc08edfddc2c87fc21e0ac9d9223489a0`) for local credential-bound PRF derivation. This class is explicitly not a CTAP `hmac-secret` protocol implementation. The candidate's `AssertionExtensionOutputProvider` instead fails closed by returning no output for the unsupported request, and `GetInfo` omits `hmac-secret`.

Exact-candidate host reports in the sealed capture:

- `Ctap2Fido21FlagsTest.xml`: 6/6 passed; includes the `GetInfo` extension-advertisement assertion. SHA-256 `3b914c1d7e466ff576a8b9a99ac951b309c55428f3a587af6c62435360828c20`.
- `AssertionExtensionOutputProviderTest.xml`: 2/2 passed; includes unsupported-request/no-output behavior. SHA-256 `64fd353831b4329b51619f9ade967256104a7489997959823e84f169dab01f96`.
- `GetAssertionSignedAuthenticatorDataTest.xml`: 3/3 passed; includes signing a normal assertion without extension output for the unsupported request. SHA-256 `43e129155c6061138d6f2f51d08a718aad075e87b8069b77a3b864c0cd953d5a`.

These tests support the narrow claim that candidate `01b1d8a` does not advertise or emit CTAP `hmac-secret` output while retaining unrelated local PRF derivation. They do not establish live authenticator interoperability, provider/native erasure, heap absence, or release behavior. The reviewer should reassess `U-FIDO-HMAC-PROCESSOR-OWNER-001` against this removal/replacement evidence and retain any unsupported lifecycle or erasure claims as unresolved.

## `CredentialListScrollBenchmark.kt`

The former feature-local source path was deleted in the same removal commit. Its parent-tree bytes have SHA-256 `d5589a46a2abe443bd8582f8059b6f9759dd641601d22e47ad502f8c2eace48c`; the candidate tree has no entry at that old path. The benchmark was relocated to `macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt` (candidate SHA-256 `b7be8cb1fc9f1750a17ea08e5ce1a53eab26428ead0957062e9ec7c83c25f36f`). It uses the isolated benchmark target package, synthetic dataset, and a teardown guard that refuses to clear any package other than `com.chimali.benchmark`.

Capture `ed64c21a` did not run the macrobenchmark. A separate candidate-source run is now retained in `../t168-macrobenchmark-01b1d8a-20261206/`: the exact relocated benchmark passed on the physical Mi A2/API 29 and produced five iterations and Perfetto traces. It is descriptive only (no threshold was defined), does not establish production credential rendering safety or renderer/heap retention, and does not provide API 35/OEM coverage. The reviewer should update the row's path disposition to reflect the move and reassess this narrow execution evidence; unsupported security and performance claims remain unresolved.

## Verification

Run `py -3 verify-removed-source-reconciliation.py` from this directory. It validates candidate/deletion ancestry, old-path absence, parent and replacement source hashes, three candidate-capture XML digests and outcomes, and the unchanged unresolved dispositions in the independent response. The relocated benchmark result is separately verified by `../t168-macrobenchmark-01b1d8a-20261206/verify-macrobenchmark-evidence.py`. `SHA256SUMS.txt` covers this supplement's content except itself.

The sealed packet and independent response remain untouched. T168 remains open.
