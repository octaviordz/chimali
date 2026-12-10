# T168 independent security review — candidate `703dc5e1`

## Exact candidate and capture

- Candidate commit/tree: `703dc5e15aa780c0badae3d9ca947f819b348b07` / `d0b8bf74853fafe0738914872dfbd56e637161af`.
- Capture run: `72820c5a-475c-4810-9cb7-56cc9161613a`; API 35 Android Test ATD; trusted harness `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / `324b3a72d6701e425d8b827b458e393de64abfd4`.
- Capture: 312 suite entries; 1978 test cases recorded, 1973 passed, 5 skipped, 0 failures, 0 errors. Repository instruction coverage: 68.736%.
- Accepted target: original `main` commit/tree `f1fd56baf8641cea99edc7fafa8725fdda21044c` / `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`; tested tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`; run `5826020c-430c-4dc2-82cd-3bee8014a5ae`; AGP 9.5.1 transformed-target provenance. Read-back is in `../t168-candidate-review-candidate-04d8da8-20261209/accepted-target`.
- Comparison: `TransformedTargetComparisonOnly`; comparison result `Passed`; collection `Complete`, tests `Passed`, floors `Passed`, compatibility `Compatible`, regression `Passed`. Promotion eligible `False`; publication `Pending`; integration `Unverified`.
- `:core:bluetooth` is proof-bound as `RemovedFromCandidate`; target baseline module counts are retained and the candidate aggregate uses its remaining code.
- Collector emitted a post-workload cleanup warning: `run-as: unknown package: com.chimali.fido2.test`; the capture otherwise completed and tests passed. Do not treat this warning as confirmed cleanup.

## Reviewer response requested

Review all 348 owner rows in `review-response-template.csv`, all 6 removed-path rows in `removed-row-response-template.csv`, and all 24 candidate inventory additions in `source-inventory-review-template.csv`. Complete the reviewer fields for every row. For each predecessor disposition, explicitly accept or reject carry-forward after checking the cited evidence against this exact candidate. The predecessor review files under `prior-review-3e971cb/` are context only; no outcome transfers automatically.

Focus the source changes listed in `candidate-source-delta.patch`, including removal of the dead authentication chooser (`AuthenticationState.SelectingCredential`, its prompt-screen branch, and `CredentialSelectionDialog`) and clipboard observer test hardening. The active credential-management selection flow is separate and remains in scope. Assess whether prior focused runtime/heap supplements still apply to the exact current source. Identify any row needing new exact-candidate evidence as Unresolved; do not infer runtime, heap or production R8 behavior from host tests or source changes.

## Candidate-bound source inventory

`candidate-source-inventory.json` is a hash-bound snapshot for this exact candidate; it preserves the canonical inventory's historical identity and does not modify that file. It records 747 candidate source/configuration paths and 630 active historical usage records. The snapshot explicitly lists 7 removed paths with 7 associated usage records awaiting candidate-specific disposition, and 24 newly tracked or previously unmapped files whose owner/classification rows remain Open. It also records 115 source hashes that differ from the historical inventory. `source-inventory-review-template.csv` covers all 24 additions: 23 rows include proposed owner-row links as review leads, 14 include exact-candidate JUnit report paths/digests, and one proposes `Assessed-no-relevant-usage` for an annotation marker based on the identical hash and disposition in the prior T121 inventory. Every proposal remains pending independent reviewer confirmation; they do not populate the candidate inventory's owner records or close any row. Entries without a report are identified explicitly and remain open. Run `verify-source-inventory.py --repository <candidate-checkout>` to confirm the candidate tree, complete tracked-source path set, removals, module list, source blob digests, proposed owner IDs, the no-use proposal's prior-candidate basis, and cited report hashes.

Reassess `U-PREF-PROTO-SEED-001` against the exact candidate. Unlike the predecessor review's statement that the schema was unwired, candidate 703 includes `verifyUserPreferencesProtoSchema` in `check`. The `.proto` is a checked language-neutral contract, not a generated runtime serializer; DataStore snapshots, migration copies, heap/WAL/media erasure, and production R8 remain separate questions. The corrected inventory records this distinction without pre-judging the reviewer disposition.

For focused row-level report attribution, the main response template links exact capture XML and SHA-256 values for `U-VAULT-ITEM-MUTABLE-OWNER-001` (`VaultViewModelTest` and `VaultRepositoryImplIntegrationTest`), `U-VAULT-REPOSITORY-READ-OWNER-001` (`VaultRepositoryImplIntegrationTest`), `U-FIDO-HMAC-PROCESSOR-OWNER-001` (`CredentialBoundHmacDeriverZeroingTest` and `GetAssertionSignedAuthenticatorDataTest`), and `U-FIDO-ASSERTION-OBJECT-001` (`GetAssertionSignedAuthenticatorDataTest`). The reports record 20/20 ViewModel tests (including successful-delete list removal and erasure), 11/11 repository integration tests (including delete failure/cancellation cleanup), 4/4 credential-bound derivation tests (including owned-root/result cleanup), and 3/3 signed-assertion tests (including signing an unsupported `hmac-secret` request without extension output). These are host/JVM test reports from the exact capture; they do not establish device heap retention, native/provider erasure, or live CTAP hmac-secret support. The packet verifier checks each cited XML against both its file digest and the capture manifest.

The 24 unmapped additions and 7 removed-path records are deliberately not auto-accepted. Their inclusion makes the candidate inventory more complete while leaving owner mapping and independent dispositions pending.

## Candidate-specific clipboard process-termination evidence

`clipboard-process-termination/` contains exact-candidate API 29 physical Mi A2 and API 35 Android Test ATD synthetic runs. In both, the marker remained observable after ordinary process termination and the scheduled 30-second deadline; the observer then performed an ownership-checked clear and verified absence. This supplement tests the audit harness and platform process boundary only; it does not exercise production password-copy integration, force-stop behavior, clipboard history/sync, or production signing/R8. One preflight attempt before the audit packages were installed is retained and explicitly excluded. The evidence manifest digest is bound in `candidate-binding.json`.

## Limits to retain

This result is a comparison-only result against a transformed AGP 9.5.1 target. It is not ordinary integration or release acceptance. The inventory refresh is structural and hash-bound; it does not itself complete the 24 unmapped owner assessments or any independent review. Hosted integration, production signing/R8, live Bluetooth HID ceremony, untested OEM/runtime destinations, remaining sensitive-data runtime/heap applicability, and the collector cleanup warning remain separately reviewable/unverified. Raw HPROFs remain in the previously disclosed restricted location and are not included here.

## Integrity

Run `python -B verify-packet.py --repository <candidate-checkout>` from this directory. The candidate bundle and assessment are included; the accepted target and trusted harness are referenced from the prior exact-candidate packet to avoid duplicating large evidence files. `SHA256SUMS.txt` covers every file in this packet except itself.
