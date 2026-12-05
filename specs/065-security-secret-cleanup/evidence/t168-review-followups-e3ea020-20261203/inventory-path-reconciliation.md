# T168 Reviewer Follow-up — Candidate Inventory Path Reconciliation

- **Date:** 2026-12-03
- **Candidate:** `e3ea020ad9e2610af0a0d21e9754615f0ec18751`
- **Candidate tree:** `53b4aa7e157181780fe75cd285e9dd16c8838448`
- **Original review packet:** `evidence/t168-candidate-e3ea020-20261203/independent-review-packet.md`, SHA-256 `896d0e1ba0a14f3672893203739be840ce33f7205b3f4c1202e5bbc1a4ccbb76`
- **Completed review response:** `evidence/t168-candidate-e3ea020-20261203/t168-independent-review-response-completed.csv`, SHA-256 `18b5a33b0dc562e7cfbde8f7afa702c92541abd8984aea3870edaefe7359d97a`
- **Candidate source inventory:** `evidence/t168-candidate-e3ea020-20261203/t168-candidate-source-inventory-e3ea020.json`, SHA-256 `2b2579a14f4ab943b0f891a93dca884739966d95e48809676fb3c4a686ef6ba7`

## Purpose

The independent review is accepted as a completed review record with an overall **Pending — not approved for integration or release** disposition. This follow-up records a source-path reconciliation found while checking the reviewed rows against the candidate-bound inventory. It does not edit the frozen candidate, original packet, reviewer CSV, disposition, or findings, and it assigns no new reviewer outcome.

The canonical inventory `source-inventory.json` remains the historical inventory bound to candidate `e4c64e947bc9d06740c30068d764570d536a2a39` / tree `a8acf6c59230d2a6e69de89d35aaba65d08acabc`. The e3 candidate has its own exact-tree inventory snapshot. These are distinct artifacts; a path change in e3 must be reviewed through the candidate snapshot and an explicit crosswalk, not by rewriting the historical e4 inventory.

## Exact Candidate Path Crosswalk

| Usage ID | Historical e4 path | Exact e3 path and SHA-256 | Candidate relation | Review correction requested |
| --- | --- | --- | --- | --- |
| `U-FIDO-HMAC-OWNER-TEST-001` | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessorZeroingTest.kt` | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/CredentialBoundHmacDeriverZeroingTest.kt` — `a168c6174daa1f72659c430dce190f47e6411ef36d93775e365ab0aee24f9079` | Replaced by tests for the local credential-bound HMAC derivation helper. | Confirm the row is about the replacement test source; do not infer equivalent CTAP2 `hmac-secret` protocol coverage. Keep unresolved aspects where evidence is absent. |
| `U-FIDO-HMAC-PROCESSOR-OWNER-001` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessor.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/CredentialBoundHmacDeriver.kt` — `46259c0aa9710bb5315208198e8e6b6bc08edfddc2c87fc21e0ac9d9223489a0` | Replaced by a local credential-bound PRF derivation helper. It is not a CTAP2 `hmac-secret` protocol implementation. | Correct the path and symbol description. Retain unresolved status for protocol validation, live CTAP2/HID behavior, and production R8/signing unless new exact-candidate evidence resolves them. |
| `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` | `feature/fido2/src/macrobenchmark/kotlin/com/chimali/fido2/performance/CredentialListScrollBenchmark.kt` | `macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt` — `b7be8cb1fc9f1750a17ea08e5ce1a53eab26428ead0957062e9ec7c83c25f36f` | Moved to the isolated `macrobenchmark` module; not removed from candidate. | Correct “Removed from candidate” to “Moved within candidate.” Keep the runtime/performance outcome unresolved because no exact-e3 macrobenchmark execution is included. |

The candidate-bound inventory snapshot explicitly records each previous path and the relation above. Its `usages` section also carries forward historical descriptions for the HMAC IDs; those descriptions need a candidate-specific semantic correction before they can serve as current inventory assertions. The benchmark usage is mapped to the moved path, but the independent CSV's old-path assertion treated it as removed.

## Requested Reviewer Follow-up

Please provide a separate, dated correction addendum bound to the candidate and this crosswalk. Address only the three usage IDs above. Confirm each corrected path and scope, and independently state whether the prior row disposition remains appropriate in light of this correction and the available evidence. Do not modify the completed CSV or original review artifacts. The benchmark row should distinguish its move to the `macrobenchmark` module from the still-missing exact-e3 benchmark execution; the HMAC rows should distinguish the local derivation helper from CTAP2 protocol behavior. No disposition is prescribed by this author follow-up.

## State

The original independent review remains intact: 348 rows, 16 `Accepted with limitations`, 332 `Unresolved`, overall `Pending`. This correction does not change those counts or authorize integration, publication, or release. **T168 remains open.**

## Author-side reconciliation validation

The machine-readable crosswalk in `inventory-path-reconciliation.json` binds these three path mappings to the exact e3 commit/tree, candidate source-inventory digest, candidate source blobs, and the unchanged completed reviewer response. Run:

```powershell
$repoRoot = (Resolve-Path ..\..\..\..).Path
python .\verify-inventory-path-reconciliation.py --repo $repoRoot --manifest .\inventory-path-reconciliation.json
python -m unittest test_inventory_path_reconciliation.py -v
```

The verifier checks that each replacement/moved source path exists in the frozen candidate with its expected SHA-256, the old path is absent, the candidate inventory names the current path and retains the recorded legacy descriptions, and the reviewed CSV still uses its historical paths and unresolved dispositions. It does not amend the candidate snapshot, reviewer CSV, or reviewer disposition. The HMAC test usage has no standalone row in the 348-row reviewer response; it is validated as an inventory mapping only.

The verifier passed against candidate `e3ea020ad9e2610af0a0d21e9754615f0ec18751` / tree `53b4aa7e157181780fe75cd285e9dd16c8838448`; all 11 positive/negative tests passed. Exact output and hashes are listed in `SHA256SUMS.txt`. The two reviewer-mapped rows remain `Unresolved`; the independent reviewer must still issue any correction or revised disposition in a separate addendum. **T168 remains open.**
