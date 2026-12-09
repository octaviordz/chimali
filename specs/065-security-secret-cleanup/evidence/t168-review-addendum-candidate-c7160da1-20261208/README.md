# T168 focused reviewer addendum — candidate c7160da1

## Status

This packet is ready for candidate-specific independent security reassessment. It does not approve integration or release. T168 remains open. The comparison is transformed-target-only; promotion is ineligible, publication is pending, and integration is unverified.

## Candidate and capture binding

- Candidate commit/tree: `c7160da1d692542e2e938230d7eca1f520a34d5e` / `4953a9ce1ce976719b2509b12e7625a10957bf47`.
- Exact capture: `2d488709-e755-47e2-8c06-c404c5fcf91a` on API 35 Android ATD.
- Trusted harness: `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / `324b3a72d6701e425d8b827b458e393de64abfd4`.
- Target commit: `f1fd56baf8641cea99edc7fafa8725fdda21044c`; accepted target baseline run `5826020c-430c-4dc2-82cd-3bee8014a5ae` is an owner-reviewed AGP 9.5.1 transformed comparison target, not an unmodified-main build.
- Canonical decision: comparison `Passed`, floors/compatibility/regression passed, promotion `False`, publication `Pending`, integration `Unverified`.
- Capture reports 309 suite records; source-derived test XMLs in the capture total 1,966 tests, 0 failures, 0 errors, 5 skips. Repository instruction coverage: 106922/156256 (68.427%).
- The capture retained a post-workload `run-as: unknown package: com.chimali.fido2.test` cleanup warning.
- `:core:bluetooth` remains `RemovedFromCandidate`; the proof is bound to the exact target inventory/counters and this candidate.

## What to review

The 12-row `review-response-template.csv` requests reassessment of three Android manifest rows and nine API ownership rows. It binds the exact c716 source blobs and candidate capture reports. The sources and reports are copied under `sources/` and `reports/`.

For `U-APP-MANIFEST-PERMISSIONS-001` and `U-FIDO-ANDROID-MANIFEST-PERMISSIONS-001`, also review `runtime-permission-api29-api35/`. It records isolated diagnosticDebug fresh-install permission states and explicit grant results on the API 29 Mi A2 and API 35 ATD. It does not exercise the user prompt or Bluetooth operation.

The previous completed 9972 response is included under `prior-review/` for context only. It records 228 Accepted with limitations and 120 Unresolved among 348 rows, plus six removed-passkey rows. Those outcomes do not automatically apply to c716. Please explicitly state whether the other 336 main rows and six removal rows carry forward, change, or remain unresolved. Keep all unsupported runtime, heap, production R8/signing, integration and release claims open.

The 336-row `carry-forward-review-template.csv` and six-row `removed-passkey-carry-forward-template.csv` provide separate places for those decisions. They bind each row to the prior disposition and compare its source path in the exact 9972 and c716 trees. Three source paths are absent from both candidates and overlap the removal template. Run `python -B verify-carry-forward.py` to check the trees, row sets, source states, and blank reviewer fields. No earlier disposition carries forward automatically.

## Verification

Run `python -B verify.py`, `python -B verify-carry-forward.py`, and `python -B merged-permissions/verify-merged-manifests.py` from this directory, then review `independent-review-instructions.md`. The checksum manifest covers every packet file other than itself.
## Merged manifest permission evidence

`merged-permissions/` retains the exact app debug/release and FIDO AndroidMain merged manifests plus merger-blame reports. Run `python -B merged-permissions/verify-merged-manifests.py` to verify the candidate tree, permission caps/flags, the app coarse-location origin, and artifact digests. This is declaration/provenance evidence only; runtime grants, permission necessity, and device behavior remain open. See [Android Bluetooth permissions](https://developer.android.com/develop/connectivity/bluetooth/bt-permissions).
