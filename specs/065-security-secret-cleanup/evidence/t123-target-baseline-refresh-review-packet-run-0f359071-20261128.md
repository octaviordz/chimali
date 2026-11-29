# T123 target-baseline refresh review packet - run 0f359071

**Review status:** Reviewed — Accept with limitation (eligible for owner/admin same-tree baseline refresh; publication pending).
**Review requested:** Independent owner/admin review of exact-current-main target capture `0f359071-fb0d-40b3-bb14-f1e77f9076dc` for same-tree accepted-measurement refresh.
**Purpose:** Resolve the measurement-profile mismatch between the live accepted baseline and a refreshed candidate. This packet does not accept a candidate or publish the accepted index.

## Exact target and capture

| Item | Value |
|---|---|
| Protected main commit/tree | `f1fd56baf8641cea99edc7fafa8725fdda21044c` / `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487` |
| Target run | `0f359071-fb0d-40b3-bb14-f1e77f9076dc` |
| Sealed target bundle | `D:/temp/sec065-t123-target-main-v1-20261127/0f359071-fb0d-40b3-bb14-f1e77f9076dc` |
| Bundle digest | `1e1127fca1d666485f5e22f9974bd0bd1bea7a613560c87eb52b8f9830eb2ff6` |
| Measurement fingerprint | `83f0f0889b74c74f2e715b8241aff871b46b0fd839d96e30f7d78ee589ad97a1` |
| Trusted harness | `143a48102d96e3079d1f15f1c4ab9bc4b3d99602` |
| Device/toolchain | API 35 x86_64 Android ATD; JDK 21.0.10; Gradle 9.6.0; AGP 9.4.1; Kotlin 2.3.21; JaCoCo 0.8.15 |
| Workload | 219 suites; 1,347/1,347 tests passed; collection Complete |
| Trusted target-refresh decision | Eligible; floors Passed; publication Pending; hosted integration Unverified |

## Why review is needed

The live accepted index is already bound to this exact protected-main commit/tree, but its accepted run `78f8ea3f-4c7a-4500-8079-4a315ee9ec7b` uses the older measurement fingerprint `d242e5d6221b90aa5c5fe4e14e27cdcf40c06c4d1502ae15ecc3e78af36105c0` and harness `b1a546134c6409593ec725908587875e75f55c58`. The new target capture uses the current trusted profile/harness and is eligible for a same-tree refresh under the verifier. No accepted index has been changed.

Candidate `e70363d947cf8245d59dd750fe6294daf93f0a21` has now completed a matching API 35 capture under the same harness/fingerprint. Exact integer comparisons against this target are non-decreasing across all applicable Tier 1 instruction and branch ratios, including core-security branch 273/408 (66.912%) vs target 258/386 (66.839%). The candidate packet is `t123-coverage-candidate-e70363d9-run-360623b6-20261128.md`. This is useful comparison context, not authority to accept the target or candidate.

## Reviewer request

Please inspect the target bundle manifest, counters, inventory, exact commit/tree, full test workload, floor-only decision and hashes. Decide whether this same-tree capture is acceptable to refresh the measurement profile for protected main. Record the reviewer identity, disposition, rationale and limits below. In particular, retain the hosted-runner waiver as Unverified.

An accepted refresh must be recorded through the trusted `review-target-baseline-refresh.ps1` workflow and published only through the guarded `publish.ps1 -RefreshAcceptedTarget` flow. Do not manually edit `current.json`. After publication, rerun the trusted canonical verifier for the candidate against the newly accepted index. Keep T123 unchecked until that exact compatible verifier result passes and all applicable gates are dispositioned.

## Artifact hashes

- Target manifest: `58b48c9d40d7439f7310e26f847117315d07320ea03b5d32d810cfdbb7e15203`
- Target counters: `27c96df63503adc6caeb1cd17f6ca61a1e74445c27cb4c2954ceedc02bf74953`
- Target inventory: `9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c`
- Target-refresh decision: `d7ea8e0e6ed214cf81dfb1058fdaec0660940b8dbdc4f9ca710077606112032b`

## Reviewer record

- Reviewer / role: Independent security reviewer (Antigravity session `65bf4670`) — independent semantic/evidence reviewer, not repository owner/admin or publication authority
- Disposition: **Accept with limitation** (eligible for owner/admin same-tree baseline refresh of protected `main` commit `f1fd56baf8641cea99edc7fafa8725fdda21044c` / tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`)
- Rationale and accepted limits: Independently verified against sealed bundle `D:\temp\sec065-t123-target-main-v1-20261127\0f359071-fb0d-40b3-bb14-f1e77f9076dc`: (1) `manifest.json` (`58b48c9d...`), `counters.json` (`27c96df6...`), `inventory.json` (`9b83d716...`), `decision.json` (`d7ea8e0e...`), bundle digest (`1e1127fc...`), and all 3,349 manifest artifact SHA-256 hashes match (`0` mismatches); (2) `manifest.git` binds `source_commit`, `target_commit`, and `source_tree` to exact protected `main` with `clean_preflight=True` and `clean_postflight=True`; (3) full workload passed `219/219` suites and `1,347/1,347` tests (`0` failures/errors/skips), all applicable Tier 1/Tier 2 floors passed (`56.654%` repository instruction coverage >= `50%`), and `:feature:authenticator` is `NotApplicable` under `AnalyzedZeroProofV1`; (4) measurement fingerprint (`83f0f088...`) and harness (`143a4810...`) match candidate `e70363d9`. **Accepted limits:** hosted-runner integration remains `Unverified` (waived); capture ran on API 35 x86_64 ATD emulator only; owner/admin execution of `review-target-baseline-refresh.ps1` and guarded `publish.ps1 -RefreshAcceptedTarget` is still required to update `current.json`; and T123 remains open until publication and compatible canonical candidate verification pass.
- Review date: 2026-11-28
