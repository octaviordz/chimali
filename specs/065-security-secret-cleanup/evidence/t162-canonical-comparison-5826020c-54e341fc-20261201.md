# T162 refreshed target and canonical candidate comparison

**Status:** Complete for the scoped target refresh and candidate comparison, with limitations. This result is comparison-only; it is not integration acceptance or release approval.

## Refreshed target review and publication

- Protected `main` at review and candidate capture: commit `f1fd56baf8641cea99edc7fafa8725fdda21044c`, tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`.
- Tested target: commit `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6`, tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`. It differs from protected `main` only by the recorded AGP `9.4.1` to `9.5.1` edit to `gradle/libs.versions.toml`; transform-record SHA-256 `f8d01a1eae1c28438be596a36d1cfbcd824a10817af286ad5566e8eba01caa6e`.
- Target run `5826020c-430c-4dc2-82cd-3bee8014a5ae`: bundle SHA-256 `23a671910c4587f303ee542f4e8cfae3458521feaf89d715ba5f0b26f19e253f`; manifest `b9c67c83576985850c3f57d1c59dec47693b9261fe2f51d1cd40162cfe321834`; inventory `9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c`; counters `10a2d3fb2fe0b33f997a19d0b22af5af9986c6c81731b9169c3118cafcdc12b7`. Target collection, tests and floors passed.
- Exact-run review packet: [`t168-target-refresh-review-72d7c2a-20261201/review-packet.md`](t168-target-refresh-review-72d7c2a-20261201/review-packet.md), SHA-256 `350e8fad8e141eb26d7f126311fcf3a2fc1a9a04dbca6e4733e70ffbb1357101`. The third-party response approved target refresh only. Reviewer G.H. is identified in the supplemental disposition per the owner's instruction; role and an explicit independence attestation were not supplied, so independence remains unverified. The packet’s one-count coverage prose erratum is documented in its supplemental disposition without changing reviewed bytes.
- Authenticated owner/admin acceptance was recorded through the guarded workflow. Canonical owner receipt: `0a3bf280-59e7-410c-a0dd-78636d94e62b`, SHA-256 `ddbefd3fe9352b241c6acdda59bdbb32cf5cdaf7ca1f68046b7973fda0743f68`. Its retained verifier decision is SHA-256 `1b1b26814630bd94defb2ea2631e6757e65eb899048e8a107b0c3ca0274e64f0`; it binds the same target run and reviewer-bound decision digest `5b2e2c96f61f559f6be49f1f5a812c72d8d88a982de8b4aaaba13943dda74d5f`.
- Guarded publication to `swe/coverage-evidence` succeeded at archive commit `f882791344e10b2d378ce2cc0abcb615b4ad94d2`. Receipt SHA-256 `6c58912d01548691a2d76c9e214766d9ca362618875f788a6571b70f5e7cb632`; `content_readback_verified=true`. A remote ref and authenticated contents read-back independently matched that commit, the new current index, target run and tested-tree provenance. The refreshed index SHA-256 is `cb1ea2e3c9236df045b8146163ec477506bc3639abd9918b68b699460936165b`; its acceptance-record digest matches the published index (`e0532ce5de57f69090dce1d425b68d693bdf04bfa9b81591133b7dea4bb07f6a`). The previous accepted index and baseline remain retained locally and the prior run remains in archive history.
- The first publication validation stopped before archive mutation because an immutable owner receipt referenced the workflow’s suffixed retry directory, while the publisher required its canonical directory. A new receipt was produced by rerunning the trusted review workflow into the canonical directory; the subsequent guarded publication succeeded. No trusted tooling was changed.

## Candidate capture and canonical comparison

- Candidate commit `0fef38a219f01d17fe438899b45caf523c5b033f`, tree `eef13cad10e47524ed318f00be5c1036ead71a09`; the checkout was clean. The candidate and refreshed target both resolve AGP `9.5.1`.
- Capture run `54e341fc-4cf0-4ce6-846c-3cc69b20ddb1`; retained bundle digest `80a96f6d547914210b2f45476ae570598b0f4941d057461968cebb1e761358d4`, manifest `b2485b1c1b830e8c4323ee9ae87c47bab0de31e6a521958cdadf50139195d96a`, counters `7bcb8783dce0b004d9da0ba38ebdcca026fb455318f09f3301ab4d2c3bd3d482`, and sealed removal proof `6da64d2f3fc054f9c9544ae7e3c1a3aea1062e4ee923ce1a5bbcb12c75557b6d`.
- Capture used clean trusted harness commit `72d7c2a363a380a006cbf4a086602cdb9892bfe6`, tree `324b3a72d6701e425d8b827b458e393de64abfd4`, and Android API 35 x86_64 emulator `emulator-5554`, matching the target run’s device and measurement profile. The harness excludes `com.android.test` modules from production source discovery; unmapped production modules remain fail-closed.
- Collection was **Complete**. The manifest records 301 suites and 1,915 test cases: 1,910 passed, 0 failed, 0 errors, and 5 skipped in non-required suites. Floors passed. After the capture completed, the runner emitted `Could not remove the temporary Android test-filter file: adb preflight command failed (1): run-as: unknown package: com.chimali.fido2.test`. The Android test package had already been uninstalled by the test workload. This warning did not produce a collection error or invalidate the capture; removal of that temporary file could not be independently observed and remains unverified.
- The V2 `:core:bluetooth` removal proof binds the candidate commit/tree, original protected-target commit/tree, transformed tested-target commit/tree, and the exact published target inventory/counter digests. It confirms the target inventory’s `:core:bluetooth` entry and candidate project/source absence. Target counts remain preserved (7 retained classes; instruction 304 covered / 61 missed / 365 total; branch 12 covered / 9 missed / 21 total). The candidate has no `:core:bluetooth` counter row; its repository aggregate is computed from the remaining modules: 106,555 covered / 49,863 missed / 156,418 total instructions (68.122%).
- Canonical resolution used the accepted current index, its exact published target bundle and the retained owner acceptance record in explicit comparison-only transformed-target mode. The trusted verifier decision SHA-256 is `9f58bffb26421aa9dfa164b04e492cd635aeb819da94d84999ca70182fbb2d89`.
- Decision: collection **Complete**; tests **Passed**; floors **Passed**; comparison compatibility **Compatible**; regression **Passed**; `comparison_result=Passed`. Promotion eligibility is **false**, integration is **Unverified**, and `overall_passed=false` because this is not integration acceptance.

## Reproduction and retention

The exact candidate run, target baseline, acceptance and review receipts, reviewer packet/disposition, canonical resolver output, verifier decision, and all 20 policy-required trusted-harness files are retained under [`t162-retained-candidate-54e341fc-20261201/`](t162-retained-candidate-54e341fc-20261201/). Its README identifies the retained items and exact invocation; `SHA256SUMS.txt` pins each retained file.

Candidate capture invocation:

```powershell
& 'D:\temp\chimali-t168-trusted-harness-bc3f4ab\tools\coverage\capture.ps1' `
  -RepositoryRoot 'D:\temp\chimali-t168-candidate-0fef38a' `
  -SourceRevision '0fef38a219f01d17fe438899b45caf523c5b033f' `
  -Purpose Candidate `
  -TargetRevision 'f1fd56baf8641cea99edc7fafa8725fdda21044c' `
  -HarnessRoot 'D:\temp\chimali-t168-trusted-harness-bc3f4ab' `
  -DeviceSerial 'emulator-5554' `
  -OutputRoot 'D:\temp\sec065-t168-candidate-capture-20261201' `
  -RemovedModuleProofPath 'D:\temp\t168-removed-module-proof-0fef38a-target-5826020c-draft.json' `
  -TargetInventoryPath 'D:\temp\sec065-t162-published-evidence-584b3eff\runs\5826020c-430c-4dc2-82cd-3bee8014a5ae\inventory.json' `
  -TargetManifestPath 'D:\temp\sec065-t162-published-evidence-584b3eff\runs\5826020c-430c-4dc2-82cd-3bee8014a5ae\manifest.json' `
  -TargetCountersPath 'D:\temp\sec065-t162-published-evidence-584b3eff\runs\5826020c-430c-4dc2-82cd-3bee8014a5ae\counters.json'
```

Canonical baseline resolution and comparison used the retained harness `resolve-accepted-baseline.ps1` and `verify.ps1` with the candidate run, current accepted index, published target run, its changed-path manifest, and `-ComparisonOnlyTransformedTarget`.

## Limits

The baseline represents protected `main` under the explicitly authorized AGP 9.5.1 transformation; this comparison does not isolate the AGP upgrade’s coverage effect. The run uses one API 35 emulator profile. The third-party response approved target refresh; reviewer G.H. is identified in the supplemental disposition per the owner's instruction, but role and an explicit independence attestation were not supplied, so independence remains unverified. The post-run filter-file removal warning remains unverified. Hosted integration, production signing/R8, other OEM/runtime destinations, the 347 owner-outcome review, and overall release readiness are outside this result and remain open where tracked. This evidence does not change prior candidate review dispositions. After recording G.H.'s name, the retained 7,054-file SHA-256 manifest and nested reviewer digest manifests were regenerated and verified with zero mismatches.
