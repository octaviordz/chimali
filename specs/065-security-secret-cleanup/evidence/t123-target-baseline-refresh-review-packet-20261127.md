# T123 target-baseline refresh review packet

**Review status:** Pending  
**Review requested:** Independent review of target run `487e6f6b-3c69-41e6-bbe1-ec8af37139eb` for same-tree baseline refresh eligibility.  
**Purpose:** Enable a valid regression comparison for the exact T123 candidate after baseline review. This packet does not record a candidate acceptance.

## Candidate and target identities

| Item | Candidate | Target refresh |
|---|---|---|
| Run | `ac4ef940-ddaa-4354-949b-6767cee9b57b` | `487e6f6b-3c69-41e6-bbe1-ec8af37139eb` |
| Source revision | `fedde03cc98d7a39e7b8c050c34f15a910132147` | `f1fd56baf8641cea99edc7fafa8725fdda21044c` |
| Source tree | `119b03ff82448eec6410bc93d2ad819248b02d29` | `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487` |
| Capture bundle | `D:\temp\sec065-t123-agp941-refresh\ac4ef940-ddaa-4354-949b-6767cee9b57b` | `D:\temp\sec065-t123-current-main-e3712eb\target\487e6f6b-3c69-41e6-bbe1-ec8af37139eb` |
| Bundle digest | `17d66a495f4728164059a9547b252df16b48696f56d0d4ae7317f9de01e6cf3a` | `ecbe77b473362ae133b1b3ef4da944f0ece6259d33375f1754343c9a9cccba88` |
| Measurement fingerprint | `9846fc0358187e37cb6e559e0a6cf1d37efd78609569ebece1f72ebba3ea4b15` | `9846fc0358187e37cb6e559e0a6cf1d37efd78609569ebece1f72ebba3ea4b15` |

Both runs use the pinned toolchain: JDK 21.0.10, Gradle 9.6.0, AGP 9.4.1, Kotlin 2.3.21, JaCoCo 0.8.15; the trusted harness is commit `e3712ebbc3a539a0fbafbfc8d1950e15f6588c17`. Both ran on the API 35 x86_64 Android ATD emulator `emulator-5554`.

Exact candidate capture invocation:

```powershell
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\capture.ps1' `
  -RepositoryRoot 'D:\temp\chimali-t123-candidate-5148' `
  -SourceRevision 'fedde03cc98d7a39e7b8c050c34f15a910132147' `
  -Purpose Comparison `
  -TargetRevision 'f1fd56baf8641cea99edc7fafa8725fdda21044c' `
  -HarnessRoot 'D:\temp\chimali-t123-harness-fix-e4' `
  -DeviceSerial 'emulator-5554' `
  -OutputRoot 'D:\temp\sec065-t123-agp941-refresh'
```

The target revision and tree match the currently accepted target baseline index: `D:\octav\source\repos\.worktrees\chimali\coverage-evidence\064-trusted-index-baseline-2026-11-12\baselines\current.json`, currently indexed to run `78f8ea3f-4c7a-4500-8079-4a315ee9ec7b` at commit `f1fd56baf8641cea99edc7fafa8725fdda21044c` / tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`.

## Measured results

- Target refresh run: collection complete; 1,346 tests passed, 0 failed, 0 skipped; every applicable module floor passed. The trusted verifier returned **Target Refresh Eligibility: Eligible**. Hosted integration remains Unverified under the existing owner-authorized waiver.
- Candidate run: collection complete; 1,889 tests passed, 0 failed, 0 skipped; every applicable module floor passed. Repository instruction coverage was 67.527%. Tier 1 instruction/branch results: `:core:security` 81.634% / 65.122%; `:core:domain` 77.550% / 71.160%; `:core:data` 80.603% / 62.185%; `:feature:fido2` 77.199% / 65.606%. The other applicable module floors also passed.
- The candidate capture used exact source revision `fedde03...`, the isolated candidate branch `codex/t123-device-test-cleanup`, and the required Feature 058 workload. The candidate's local commit checks passed Ktlint, Detekt, release lint, compilation and Android host tests.

## Why a refresh is needed

The currently accepted run `78f8ea3f-4c7a-4500-8079-4a315ee9ec7b` is incompatible with the current trusted harness and policy: its measurement fingerprint and harness-file digests are stale, and its manifest does not include the required production-module workload paths. The verifier therefore rejects a direct candidate comparison. The new target run has the same measurement fingerprint as the candidate and is eligible to refresh the same target commit/tree. The refresh has **not** been accepted or promoted.

Candidate verification against its floors passes. Its overall candidate decision remains **Fail / incomplete** because the accepted comparison is incompatible or missing; no regression result or T123 coverage acceptance is claimed. The target's overall result is also not a candidate pass: it is a baseline-refresh decision with hosted integration Unverified.

## Artifact digests

| Artifact | Candidate SHA-256 | Target refresh SHA-256 |
|---|---|---|
| `manifest.json` | `a3483e75f2d8abae47655a49f3ee0ad698ab91147340edd978a6f8ddd3e16359` | `ab7ab86df2806b2cac825321279f7b23ef192eeafdf6c1b1c6e5423e12d495b4` |
| `counters.json` | `5da6d185932473d5013a88e11bdbc1e48961bb23baa1fa0cfc3d278cc3c42bce` | `35883cf09682d717f92ca731b94ea9c94427658c267e9010214c82c15269e28e` |
| `inventory.json` | `7bb359158cdbc8f107a9ff9734abb57742a56dd4119838ad06dd85a8598e0178` | `9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c` |

## Reviewer disposition requested

Please independently inspect the target run manifest, counters, inventory and verifier decision at the target bundle path above. Confirm whether the same-tree measurement refresh is acceptable for the exact target commit/tree, and record any limits or reason for rejection. The refresh decision must be made by the repository owner with GitHub admin access through the trusted `review-target-baseline-refresh.ps1` flow; this packet itself does not update the accepted baseline index.

After a refresh is accepted, rerun candidate verification against the newly accepted baseline index. Only that exact verifier result can establish compatibility and regression status. Keep hosted integration Unverified under the existing waiver.

### Reviewer record

- Reviewer / role: Pending
- Disposition: Pending
- Rationale and accepted limits: Pending
- Review date: Pending
