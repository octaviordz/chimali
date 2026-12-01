# T168 target refresh review packet — harness 72d7c2a

## Review request

Independently review this exact transformed-target coverage refresh before any publication. Verify the run bundle and artifact hashes, protected `main` identity, one-file AGP transformation, trusted harness change and identity, collection/test/floor results, and limitations. Record a disposition in the reviewer record. This packet is only for target refresh; it is not candidate acceptance, integration acceptance, or release approval.

## Exact run

- Repository: `octaviordz/Chimali`
- Run: `5826020c-430c-4dc2-82cd-3bee8014a5ae`
- Bundle: `D:\temp\sec065-t168-target-refresh-72d7c2a\5826020c-430c-4dc2-82cd-3bee8014a5ae`
- Manifest SHA-256: `b9c67c83576985850c3f57d1c59dec47693b9261fe2f51d1cd40162cfe321834`
- Inventory SHA-256: `9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c`
- Counters SHA-256: `10a2d3fb2fe0b33f997a19d0b22af5af9986c6c81731b9169c3118cafcdc12b7`
- Verifier decision: `D:\temp\sec065-t168-target-assessment-72d7c2a-retry\decision.json`
- Decision SHA-256: `5b2e2c96f61f559f6be49f1f5a812c72d8d88a982de8b4aaaba13943dda74d5f`
- Trusted harness commit/tree: `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / `324b3a72d6701e425d8b827b458e393de64abfd4`
- Harness branch: `codex/unvetted/t168-test-module-coverage` (local only)
- Policy suite: `580 passed, 0 failed`; local CI and preparatory APK build passed.

## Target identity and transformation

- Protected `main`: commit `f1fd56baf8641cea99edc7fafa8725fdda21044c`, tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`.
- Tested target: commit `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6`, tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`.
- Transformation: only `gradle/libs.versions.toml`, AGP `9.4.1` → `9.5.1`; record digest `f8d01a1eae1c28438be596a36d1cfbcd824a10817af286ad5566e8eba01caa6e`.
- The run is an explicitly transformed comparison target, not an unmodified `main` build.

## Results

- Capture reported `collection=Complete`, `tests=Passed`; trusted verifier decision: collection Complete, tests Passed, floors Passed, `TargetBaselineRefresh Eligible`, `baseline_refresh_ready=true`. Overall decision is not passing because publication remains pending; integration is Unverified.
- Repository instruction coverage: `75,380 / 133,061` (`56.651%`, 50% floor). Repository branch counters are recorded in `counters.json`.
- `:core:bluetooth` remains in the target inventory so its exact target contribution can be used for candidate removal accounting.
- The candidate’s new `:macrobenchmark` module was excluded from production-source ownership checks because it applies the `com.android.test` plugin. The harness diff is limited to this classification in `tools/hdk-coverage.init.gradle`. Reviewer should confirm this exclusion cannot hide production code and that existing unmapped production modules still fail closed.

## Required reviewer checks

1. Recompute manifest-listed artifact hashes and confirm no missing, mismatched or unlisted payload files.
2. Verify live protected `main` still matches the target identity above.
3. Verify the transformation record and original/tested trees, and resolve AGP 9.5.1 from retained toolchain output.
4. Inspect harness commit `72d7c2a3`, its exact diff, policy suite output, and both behaviors: a real `com.android.test` workload module is omitted from production scope; an ordinary unowned production module is rejected.
5. Verify the target inventory still includes `:core:bluetooth`, and inspect all floor results and the verifier decision.
6. Record accepted limits: one API 35 emulator, hosted integration Unverified, production signing/R8 and other OEM/runtime coverage outside this evidence.

## Reviewer record

- Reviewer / role: Pending
- Independence from implementation author: Pending
- Review date: Pending
- Disposition: Pending
- Rationale and accepted limitations: Pending
- Verifier decision SHA-256 checked: Pending

Do not publish until an independent review is recorded and authenticated owner/admin acceptance is obtained through the guarded workflow. Do not proceed with candidate capture/comparison until guarded publication and archive read-back succeed.
