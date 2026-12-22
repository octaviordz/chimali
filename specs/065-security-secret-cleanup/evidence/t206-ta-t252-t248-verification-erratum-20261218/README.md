# T206 T252/T248 verification addendum — R16 ledger identity

**Date:** 2026-12-18  
**Purpose:** Clarify the source revision used to generate the reconciled T188 R16 view without altering the original T206 response package, reviewer CSVs, R10/R15 ledgers, or original T206 verification record.

## Verified review decisions

The T.A. response package and both nested response archives were reverified. The three decisions remain:

| Register | Row | Reviewed candidate / tree | Disposition |
| --- | --- | --- | --- |
| T181 | USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001 | 099d315f36e85ce55b224a3b1ffa3fe527c065b9 / 5c0af14c44650e96a485fffaed195b3f8bb08163 | Accepted with limitations |
| T207 | USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001 | 099d315f36e85ce55b224a3b1ffa3fe527c065b9 / 5c0af14c44650e96a485fffaed195b3f8bb08163 | Accepted with limitations |
| T188 | USAGE-U-FIDO-BLE-PHYSICAL-CORPUS-CLIENT-PRIVACY-001 | 3b03ea064874a7590ebf4e3e474d19a0d5812d4a / 585385ab35d5a3371c98e9221d5c67c690112c8c | Accepted with limitations |

T.A. disclosed prior assessment participation, attested no authorship/material implementation of these candidates or tests, and reported no known actual conflict. The owner-confirmed rule allows disclosed prior participation. The original response archives and response CSVs remain preserved in t206-ta-t252-t248-response-verification-20261218/source/.

## Integrity and reconciliation

- Outer response ZIP SHA-256: fef99a52a1ae0518a6b728fd53b0b2936be6741ee1af4e0913a9c5c695f6ee72; its manifest SHA-256 is 30387f5620549e517414266d3d5dda72966d3ef4c74916e6b5c13c2db5988bfa.
- Nested T252 response ZIP: e398b18d287315dba7c79eaeeb1d52b128cfd7e2a36b5bd5bfeb40f287068279.
- Nested T248 response ZIP: f0d3b6246966d197898e2e765c8ba3c208b14b629aeb297525ccd8b5d7c61979.
- The full reconciliation verifier passed against its exact output snapshot at 195fbf758018774aa666f191879e8d61d6b97a9d / tree 8f34de5ded8dac7e1b58e751eca0859fff4bfdc1. It verifies both candidate packets, exact response IDs and immutable columns, reviewer fields, candidate/source bindings, ZIP CRCs and nested manifests, and the preserved R10/R15 input manifests.
- Reconciled totals remain T181 R11 66 Accepted with limitations / 17 Unresolved, T207 R11 93 / 43, and T188 R16 86 / 10.
- The original T206 folder manifest now verifies all 20 artifacts. Its t188-candidate-aware-effective-r16.csv digest is restored to the pinned 6c6bdcd5e9efe619130bfe53eda6e4be796b65d9e2d542c3ec3c3e446ee43545.

## Identity clarification

The R16 CSV embeds r16_current_head and tree. Its original pinned digest is reproduced when the reconciliation script runs at 195fbf7 / 8f34de5. Running the same script at T248 candidate 3b03ea0 produces digest f2f647516438b6e3271e614427a6dd8fef2d85d5ff5e4754cb65ab3468e7bc8c; at later checkout 04afa4ca0975e0b218744989d800b4b2d386498a / tree 072af7bc4a921aa6e0df1a59bbb48a2b6781f1c2 it produces 36ced4aaf9024ce4c1fcf5f28cdd7c48ed7a8a2a6ae98964a5fdeddddbd48e144. These are different current-source snapshots, not different reviewer responses. The prior T206-VERIFICATION.md labels 3b03ea0 as “Current HEAD/tree”; that line identifies the T248 reviewed candidate context and should not be read as the generation identity of the R16 CSV. The actual R16 generation identity is directly recorded in the CSV and is the commit whose rerun reproduces its pinned digest.

The mismatch observed during a later rerun at 04afa4c was caused by the ledger’s current-head columns changing. The original file has been restored byte-for-byte from the reproducible 195fbf7 output. The original manifest and verification report were not edited.

## Scope and retained limitations

T252 acceptance is limited to the synthetic identity semantics/rendering assertions and evidence crosswalk described by T.A.; viewport visibility via assertIsDisplayed, pixel evidence, broader mismatch pairs, performance thresholds, heap/cache erasure and other devices/builds are not established. T248 acceptance is limited to host-tested cleanup of the six original synthetic corpus-array references after simulated setup/permission-adoption failure. Android permission behavior, physical BLE peer/corpus, GATT races, concurrent reset, provider/native/OS erasure, production/release and hosted integration remain unverified.

T251 remains a separate, already verified T181/T207 decision and is not double-counted here. T248 and T252 close only their bounded task objectives. Overall T181, T188 and T207 remain open; no production, release, hosted-integration, publication or promotion acceptance is implied.