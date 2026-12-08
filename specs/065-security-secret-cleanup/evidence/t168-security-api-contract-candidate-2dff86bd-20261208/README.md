# T168 focused API ownership review — candidate 2dff86bd

## Candidate and capture

- Candidate commit/tree: `2dff86bde4b08cc1d4bcc955236d8c47daec9b79` / `92504c43008ea75a665267ec87784cde0c1657ab`.
- Exact candidate capture: `fbfa3ad8-2a30-4b57-a3ac-8ee0859347be`, API 35 Android Test Device, collection Complete, tests Passed.
- The complete local capture is at `D:\temp\t168-candidate-2dff86bd-capture-20261208\fbfa3ad8-2a30-4b57-a3ac-8ee0859347be`. This focused packet includes the capture manifest, counters, inventory, changed-path list, removed-module proof, toolchain record, and the directly relevant JUnit report. Other large report artifacts remain in that capture directory.
- Trusted harness: `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / tree `324b3a72d6701e425d8b827b458e393de64abfd4`.

## Focused change

The product change since reviewed candidate `9972d843a02d1f924519e8c8f5875feb67ea22d6` is one maintained Android Host contract suite. Production source files are unchanged. The new suite tests the public APIs through interface-typed references:

- `U-CRYPTO-AES-GCM-API-001` — `EncryptedMetadataService`.
- `U-CRYPTO-HMAC-API-001` — `MetadataLookupTokenService`.
- `U-SEC-MASTER-SEED-GENERATOR-API-001` — `MasterSeedGenerator`.

The exact-candidate JUnit report records 3 tests, 0 failures, 0 errors, and 0 skips. The report and source hashes are bound to the candidate and capture in `bindings.json` and `verify.py`.

## Canonical comparison result

The pinned trusted harness compared this candidate to accepted target run `5826020c-430c-4dc2-82cd-3bee8014a5ae` using the published AGP 9.5.1 transformed-target baseline. Floors, compatibility, and regression passed. The result is `TransformedTargetComparisonOnly`; `promotion_eligible` is false, publication is Pending, and integration is Unverified. This is not integration or release approval.

The initial verifier invocations emitted separate preflight failure receipts because one used the branch verifier instead of the pinned harness and one omitted the explicit transformed-comparison-only switch. They are not the final assessment. The final pinned-harness decision is included under `comparison/`.

## Review status

This is a focused reassessment request, not a replacement for the completed 348-row 9972 review response. The 9972 response remains unchanged at 228 `Accepted with limitations` and 120 `Unresolved`. Please reassess the three API rows above against this exact candidate, and state whether the other 345 dispositions carry forward. The four 9972 post-review supplements remain outside that response and their rows remain Unresolved unless separately reviewed. T168 remains open and Pending.

Run `python -B verify.py` from this directory to check the candidate, capture/report binding, transformed-target decision, removed-module proof, and packet checksums.
