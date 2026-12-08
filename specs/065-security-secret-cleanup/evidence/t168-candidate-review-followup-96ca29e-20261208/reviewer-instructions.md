# Independent reviewer instructions — candidate `96ca29e`

Review the exact candidate and capture recorded in `candidate-binding.json`. Do not edit the sealed 9972 candidate response, the six-interface packet, or the memory-trim evidence packet.

## Required record

- Complete `review-response-template.csv` for the six API/interface rows plus `U-APP-SESSION-TRIM-001`.
- Complete `carry-forward-main-template.csv` for every other row, explicitly accepting or rejecting the 9972 disposition carry-forward and recording a concise rationale.
- Complete `carry-forward-removals-template.csv` for all six removed legacy Passkey usage rows. The three overlapping main rows appear in both templates by design.
- Record reviewer identity/role, review date, exact candidate/tree/capture, overall disposition, and accepted limitations in a separate disposition document.

## Candidate delta and limits

Candidate 96 introduces only these non-document changes relative to candidate 9972:

- `EventStoreRepositoryImplTest.kt`
- `SnapshotRepositoryImplTest.kt`
- `VaultAggregateServiceImplTest.kt`
- `SecurityApiOwnershipContractTest.kt`

The six-row packet binds the tests and comparison for the relevant interface/API rows. The memory-trim crosswalk binds exact candidate reports for 3/3 host policy tests and 1/1 API 35 ATD callback instrumentation test. The callback test invokes `onTrimMemory` directly; it is not evidence of OS-delivered memory pressure, heap/provider/native erasure, production signing/R8, or release readiness.

The published target comparison remains transformed-target-only, promotion-ineligible, publication Pending, and integration Unverified. Do not grant integration/release approval from these packets.
