# T162 target refresh and canonical comparison

**Status:** Complete for the scoped target refresh and comparison, with limitations. This is not integration acceptance or release approval.

## Target refresh review and publication

- Original protected `main`: commit `f1fd56baf8641cea99edc7fafa8725fdda21044c`, tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`.
- Tested comparison target: commit `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6`, tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`; the only transformation is the recorded AGP `9.4.1` to `9.5.1` version-catalog change.
- Target run: `584b3eff-c473-4b5b-b138-03c31fe8ccfe`; bundle SHA-256 `48ad0f4276eb14ee1774c6a0e823995438b53e58bb0fd7ae7b5e33c1ca64a6ff`; manifest SHA-256 `0061a732ce42a77a8d1d03699c38c1d0e44fa22bcd6bbb19ea06f14a3106900f`.
- Reviewer packet: `t162-agp951-target-refresh-review-bc3f4ab-20261130.md`; reviewer disposition is **Approved with limitations** for this target run. Independent verifier decision SHA-256 `b1ea7ac93f5c2c66411c7f550b34d2a82252c8ac8016321d29f4dc68c187692a`.
- Authenticated owner/admin acceptance: decision `8cc7ad54-0d18-4a07-bf29-00a0e08292b3`, authenticated as repository owner `octaviordz` with `admin` permission. Acceptance record SHA-256 `9aacadd8cc65e56af34ac5854bccd292eaae1c9206af345ffcfdc277ebc9b63f`; archived acceptance record SHA-256 `f11011007d0ae8a42a3a8af891013ecf207a6edc51ce733e1cb0f83f5480c191`.
- Guarded publication succeeded to `swe/coverage-evidence`, archive commit `adb3566c195c984af467bad17d1cf8a13dd422ec`. Receipt: `D:\temp\sec065-t162-target-assessment-bc3f4ab\publication-receipt.json`, SHA-256 `6e61af08775bca1978b9f0a4fa210b39a35e531b4541e9f877258b9bd9b2168e`. Receipt status is `Published`, `content_readback_verified=true`, and binds the target bundle and manifest digests above.
- Read-back verification independently fetched `baselines/current.json` from the archive branch, confirmed run `584b3eff`, provenance `TransformedTargetComparison`, target commit/tree and bundle digest, and confirmed the remote branch ref resolves to archive commit `adb3566c195c984af467bad17d1cf8a13dd422ec`. Read-back index SHA-256 `4599bd5777b2115935b37192392fa3fb31f4eccda8bab85e19f15c29f8d90698`.

## Candidate capture and comparison

- Candidate: commit `00dfb94b8cbf41214b93302b99f5924e2cc34a38`, tree `1ff8840a2709104eae2eb42a68e91d25304881c3`.
- Capture run: `e31b3f82-e689-4a4e-b46b-60a48922bf1d`, stored at `D:\temp\sec065-t162-candidate-capture-bc3f4ab\e31b3f82-e689-4a4e-b46b-60a48922bf1d`. Bundle SHA-256 `8fc879721cf4f7c04ad4c5b1b868235b9013b0ae352e27d48fc5e6a34bcea8e3`; manifest SHA-256 `eedd13006c8d421e72f087f8ccc8ef2d66723b57cc4b948a8730d06a2917e6bb`.
- Captured with the clean trusted harness at commit `bc3f4abb8bb61dad2aada4494e4918c8da26dd8a`, tree `279269cf8519f155d2351dca85df8fc5fcbf5a3a`, on Android API 35 x86_64 emulator `emulator-5554`. Collection is Complete; all 1,887 required tests passed. The manifest records 1,907 tests across 299 suites: 1,902 executed successfully, zero failures/errors, and five skips in non-required suites.
- The final recapture invoked `capture.ps1` directly from the pinned harness. Recorded digests for `capture.ps1`, `coverage-common.ps1`, `policy.json`, and `hdk-coverage.init.gradle` match the exact files in the clean harness checkout. The first capture (`e1687a08`) invoked the workspace collector, whose shared helper differed from the pinned helper; it is superseded and was not used for the final comparison.
- The sealed `removed-module-proof.json` SHA-256 is `cbf858bef0802286fe6860adbe837e120a2a4d5486eb3bb962e5913b0644c328`. It binds both target identities, candidate commit/tree, published target inventory/counters, and the exact `:core:bluetooth` inventory entry. Target counts remain recorded as 304/365 instructions and 12/21 branches. The candidate aggregate is computed from its remaining modules; candidate repository instructions are 106,559/156,564 (**68.061%**).
- Canonical accepted-baseline resolution used the freshly published index and bundle in comparison-only transformed-target mode. Candidate counters SHA-256 `840a161aa0d0c3b67100246d358bf0cd5e71e2411b24e450d9f4a78dee0c7655`; the trusted verifier decision is `D:\temp\sec065-t162-candidate-capture-bc3f4ab\assessment-pinned\decision.json`, SHA-256 `03edc32110441177810ec92a36d6802063743e73ccba659b5329143b811bc5e2`.
- Decision: collection **Complete**; tests **Passed**; floors **Passed**; comparison compatibility **Compatible**; regression **Passed**; `comparison_result=Passed`. The verifier correctly sets `comparison_only=true`, `promotion_eligible=false`, `overall_passed=false`, and integration **Unverified**. No integration or release claim follows from this comparison.

## Reproduction record

Capture invocation (the candidate checkout, evidence output and proof are retained at the paths above):

```powershell
pwsh -NoProfile -ExecutionPolicy Bypass -File 'D:\temp\chimali-t162-harness\tools\coverage\capture.ps1' `
  -RepositoryRoot 'D:\temp\chimali-t162-candidate' `
  -SourceRevision '00dfb94b8cbf41214b93302b99f5924e2cc34a38' `
  -Purpose Candidate `
  -TargetRevision 'f1fd56baf8641cea99edc7fafa8725fdda21044c' `
  -HarnessRoot 'D:\temp\chimali-t162-harness' `
  -DeviceSerial 'emulator-5554' `
  -OutputRoot 'D:\temp\sec065-t162-candidate-capture-bc3f4ab' `
  -RemovedModuleProofPath 'D:\temp\t162-removed-module-proof-candidate-00dfb94-target-584b3eff-draft.json' `
  -TargetInventoryPath 'D:\temp\sec065-t162-target-run-refresh-bc3f4ab\584b3eff-c473-4b5b-b138-03c31fe8ccfe\inventory.json' `
  -TargetManifestPath 'D:\temp\sec065-t162-target-run-refresh-bc3f4ab\584b3eff-c473-4b5b-b138-03c31fe8ccfe\manifest.json' `
  -TargetCountersPath 'D:\temp\sec065-t162-target-run-refresh-bc3f4ab\584b3eff-c473-4b5b-b138-03c31fe8ccfe\counters.json'
```

Resolution used the pinned harness `resolve-accepted-baseline.ps1` with `-EvidenceRoot 'D:\temp\sec065-t162-published-evidence-584b3eff'`, the final candidate bundle above, expected target commit `f1fd56baf8641cea99edc7fafa8725fdda21044c`, and `-ComparisonOnlyTransformedTarget`; it resolved run `584b3eff` with provenance `TransformedTargetComparison`. Verification used the pinned harness `verify.ps1` with candidate bundle `D:\temp\sec065-t162-candidate-capture-bc3f4ab\e31b3f82-e689-4a4e-b46b-60a48922bf1d`, comparison bundle `D:\temp\sec065-t162-published-evidence-584b3eff\runs\584b3eff-c473-4b5b-b138-03c31fe8ccfe`, index `D:\temp\sec065-t162-published-evidence-584b3eff\baselines\current.json`, policy `D:\temp\chimali-t162-harness\tools\coverage\policy.json`, output `D:\temp\sec065-t162-candidate-capture-bc3f4ab\assessment-pinned`, and `-ComparisonOnlyTransformedTarget`.

## Limits

The target is measured after the authorized AGP transformation, so this comparison does not isolate the AGP upgrade's effect. The target used one API 35 emulator; hosted integration is waived/Unverified. Production signing/R8, other OEM/runtime destinations, and overall release readiness remain outside this evidence. Candidate verification intentionally remains non-promotable.
