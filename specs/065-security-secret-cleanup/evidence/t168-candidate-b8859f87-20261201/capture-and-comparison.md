# T168 Candidate Capture and Canonical Comparison — `b8859f87`

Date: 2026-12-01 (capture completed 2026-12-02 UTC)

## Identity

- Candidate commit: `b8859f87c101eb07edc8a6412166fadab1ec0e35`
- Candidate tree: `21a4afea277fba8833bb51625c66d135eed7beea`
- Target commit: protected `origin/main` at `f1fd56baf8641cea99edc7fafa8725fdda21044c`
- Target original tree: `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`
- Candidate run: `8698d9e8-fd18-429c-9966-1e5715a0eae2`
- Trusted harness: `72d7c2a363a380a006cbf4a086602cdb9892bfe6`, tree `324b3a72d6701e425d8b827b458e393de64abfd4`
- Device: Android ATD x86_64 emulator, API 35 (`emulator-5554`)
- Published target run: `5826020c-430c-4dc2-82cd-3bee8014a5ae`
- Published target provenance: `TransformedTargetComparison`; AGP `9.5.1` tested tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`

Protected `origin/main` still resolved to the target commit above at the time of this capture. The candidate collection used the trusted harness checkout at the exact commit and tree listed above. A previous attempt, run `112656dd-48bd-4c40-afea-7c512e238380`, stopped before device preparation because a tools-only harness copy lacked the reviewed version catalog. It is retained as a failed preflight and is not evidence of a candidate workload.

## Candidate capture

The trusted collector completed with all configured tests passed. Gradle reported `BUILD SUCCESSFUL` with 574 actionable tasks (301 executed, 273 up-to-date). The bundle is `candidate-run/8698d9e8-fd18-429c-9966-1e5715a0eae2/` and contains 3,665 manifest artifacts. The repository aggregate is 106,848 covered / 49,763 missed instructions and 6,326 covered / 3,679 missed branches.

The hash-verified `candidate-test-report-catalog.csv` indexes 268 candidate XML test reports: 1,934 reported tests, zero failures, zero errors and four skipped tests. All four skips are `LeakCanaryMnemonicOwnerTest` cases whose JUnit assumption requires the separate `heapAudit` target variant. They are not heap-audit passes. The refreshed response template now has evidence-ID/suite-name report pointers for 85 of 347 rows (102 suite links and 64 exact-candidate test source files, with test-source hashes on 84 rows); 262 rows have no such token match. These pointers are navigation hints, not proof that a test assertion adequately covers the associated owner claim. A row without a token match does not mean no test executed. See `candidate-report-crosswalk-summary.json` for the mapping method and counts.

The post-workload cleanup step emitted `run-as: unknown package: com.chimali.fido2.test` while attempting to remove a temporary Android test-filter file. The collector still recorded `Collection: Complete` and `Tests: Passed`; the warning is retained as a cleanup limitation, not treated as a test failure or proof that package-private data was cleared.

The candidate-bound production-source inventory validates at 732 files and 637 usages with zero errors. The removed-module proof binds the exact candidate commit/tree, published target inventory and counters, and records `:core:bluetooth` as `RemovedFromCandidate` (target: 7 retained classes, 304 covered / 61 missed instructions, 12 covered / 9 missed branches). The comparison verifier accepted this removal while preserving target counts and computing the candidate aggregate from its remaining modules.

## Canonical comparison

Accepted-baseline resolution and the trusted verifier both completed successfully against the published target run above. The resolver bound target bundle digest `23a671910c4587f303ee542f4e8cfae3458521feaf89d715ba5f0b26f19e253f`, transform-record digest `f8d01a1eae1c28438be596a36d1cfbcd824a10817af286ad5566e8eba01caa6e`, and target commit `f1fd56baf8641cea99edc7fafa8725fdda21044c`.

The verifier decision is `TransformedTargetComparisonOnly`: collection complete, tests passed, floors passed, compatibility `Compatible`, regression passed, comparison `Passed`. Repository instruction coverage is `68.225%`, above the 50% floor. The decision explicitly leaves publication `Pending`, integration `Unverified`, and `promotion_eligible: false`; `overall_passed: false` is expected for comparison-only transformed-target evidence. This is not ordinary integration promotion or release acceptance.

## Candidate delta and remaining evidence limits

This candidate adds test-owned Android Keystore alias isolation: production construction keeps the production alias, while instrumented test fixtures use UUID-scoped aliases and delete only aliases they created. The first check found that the source hashes in the older worktree README committed with this candidate did **not** match the frozen candidate blobs, so those earlier test results are not claimed as candidate-bound. The focused suite was rerun from the clean detached `b8859f87` checkout against both connected devices. Mi A2/API 29 passed 9/9 tests, and API 35 ATD passed 9/9; both reports show zero failures, errors, or skips. Reports and Gradle transcript are in `keystore-alias-focused-run/`.

The rerun produced the same `fido2-androidTest.apk` for both devices (SHA-256 `186cbc360ee5d2125b09ab2b8d178ea716b2e694985d1d2bb7156ebb232e1501`). XML SHA-256: Mi A2/API 29 `42797c4369de2f10cf9216ce3d2230e4a30b2dd56915f47fc95dd69000a8b7bd`; API 35 ATD `da01c756420a9986eaaf9bfdb368380541c24053cf8624ab1bbb41cc91f2ecbb`. The task completed successfully in 43 seconds from the exact candidate checkout.

Frozen source blob SHA-256 values verified with `git show b8859f87:<path>`: `EncryptionWrapper.kt` `55ff7209951e476205621bed6757dfc41b9a5ba90cad52b57cdba14903124d40`; `LocalProfileLifecycleTest.kt` `ac1f24a30d948f914323f8675dfa7e77ad14f9b249ec7cfcfa6e96f6f0e10e8b`; `EncryptionWrapperAliasIsolationTest.kt` `17070466e54bc5784126c18d6d3dc2c666654ae5b0cb094b93775768197b00d4`. The prior README hashes are retained as historical worktree records only; its pre-freeze status statement and source hashes must not be used to attribute those older results to this candidate.

The earlier `f7c404d` heap captures are not exact-candidate artifacts. See `heap-evidence-applicability.md` for the source-delta analysis and the independent reviewer decision required before any limited carry-forward. The coverage run itself skipped four heap-owner tests because they require the separate `heapAudit` target. Existing physical API 29 and API 35 focused instrumentation is test evidence only; it does not establish production R8/signing, provider/native erasure, persistent-storage erasure, clipboard process-death behavior, broad OEM coverage, or live Bluetooth HID behavior.

## Decision artifact hashes

- Candidate manifest SHA-256: `dc75b71421ad271666906953e997479cc892235f084e32bd5f697c87a1e0eda6`
- Comparison decision SHA-256: `5f3b00032a9775c918024b6cbd9478bd17e09404e704b38a34b804d2e402237f`
- Measurement fingerprint: `ac7b82d83fdb29724172243d80e3a9da4d1b941014e069dcbabc031cb973286f`

The run bundle, decision, source inventory, crosswalk, removal proof and this report are included in the packet checksum manifest. Do not modify the candidate commit to incorporate later changes; any source change requires a new candidate identity and refreshed candidate-bound evidence.
