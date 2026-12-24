# T181 legacy FIDO API review supplement

This supplement requests **two T181-specific decisions only**. The associated T188 row decisions are already recorded under T238 and T243; do not repeat or count them here.

## Sealed evidence batch

Use `../t181-t188-independent-review-batch-20261217.zip` (SHA-256 `a4716246f002bc454b39254f692f02655a95ceec5b15c7edf05c14ad96dda3e4`). Its verifier passed against this checkout, checking the outer manifest, seven child ZIP hashes/CRCs/manifests and candidate trees.

Relevant child packets:

| T181 row requested | Existing T188 child packet | Candidate commit / tree | Child ZIP SHA-256 |
|---|---|---|---|
| `USAGE-U-FIDO-LEGACY-SERVICE-API-OWNER-001` | T238 `packets/t188-legacy-service-api-followup-20261217.zip` | `440009e7017e68c83875e20f07355ad34b4d4b1b` / `a24825adf4232d35f269575484993177be9f0d91` | `f597cff142423c7c07f6a76d53bd08cf9c59962e08e5c973ba1b5ffce2e6f869` |
| `USAGE-U-FIDO-LEGACY-REPOSITORY-API-OWNER-001` | T243 `packets/t188-legacy-repository-flow-ownership-followup-c3116e95-20261217.zip` | `c3116e95f388b7ce0d68b2e5bf601cec8b851841` / `9b1c1572dc87918a393752a127b42145f4f147df` | `8e9a24e8cc3cb5a46527f7d4bf24787b2d9842709e4c5a147f9ff6d520181eb0` |

## Evidence summary

- **Service API / T238:** the exact-candidate host test exercises the service/repository flow forwarding, same mutable owner reaching the collector, cancellation propagation, and collector-requested buffer clearing. The child packet reports 1/1 passed. This does not prove cleanup by every production consumer, producer cleanup after successful transfer, UI/device behavior, or non-JVM storage behavior.
- **Repository API / T243:** the exact-candidate host test exercises same-Flow return and same-owner emission, cancellation, upstream `finally`, and collector erasure. The child packet reports 3/3 passed. This does not prove every consumer follows the contract, Android runtime behavior, or physical erasure.
- The focused tests are retained in sealed packets; **no fresh test run is claimed by this supplement**.

## Relationship to existing records

The T181 R10 ledger leaves both rows Unresolved. T206 records separate eligible T188 decisions for T238 and T243. Those T188 dispositions do not decide T181. This supplement requests fresh T181-only decisions at the exact child candidate identities above. Preserve the historical c90 dispositions, T188 R12, and the sealed child packets unchanged.
