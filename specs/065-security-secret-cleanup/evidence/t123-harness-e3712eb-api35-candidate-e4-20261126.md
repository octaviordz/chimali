# T123 refreshed coverage capture and verifier result — 2026-11-26

## Scope and outcome

This capture pair measures target `6ca153ca3531c3336c007eec15ed63df2d21285f` and candidate `e4c64e947bc9d06740c30068d764570d536a2a39` with clean harness `e3712ebbc3a539a0fbafbfc8d1950e15f6588c17` on the API 35 x86_64 Android ATD emulator `emulator-5554`. Gradle user data remained on D: (`D:\packages\gradle`).

The target capture completed, all 1,895 tests passed, and trusted target-refresh verification passed all coverage floors. The target is **eligible** for owner-reviewed refresh, but was not promoted. The candidate capture completed with all 1,892 tests passing and all Tier 1, Tier 2, and repository floors passing. Candidate verification correctly refused the comparison because the trusted `baselines/current.json` still names accepted target `fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2` and a different accepted bundle; it requires exact target commit, digest, run and canonical bundle path. The resulting comparison is Incompatible and regression is Failed. No regression pass is claimed and T123 remains unchecked.

The local target `6ca153ca3531c3336c007eec15ed63df2d21285f` was not accepted and `current.json` was not modified. The accepted-target refresh workflow requires an owner-admin review over an exact live `main` commit/tree; the observed `origin/main` was `f1fd56baf8641cea99edc7fafa8725fdda21044c`, so the 6ca capture cannot be promoted through that workflow. The candidate e4 commit is not based on that live main identity. A correctly based candidate and a valid accepted-target comparison remain required.

The existing hosted-execution waiver remains active. Hosted enforcement, publication and integration are Unverified; no hosted runner was activated.

## Harness correction

The capture manifest is the sealed source for observed test-workload task records; `counters.json` contains analyzed coverage metrics and does not contain a `workload` property. `verify.ps1` incorrectly passed `$countersData.workload` to workload-inventory validation, causing both a complete target run and a complete candidate run to stop with a null-argument error. The verifier now validates `$manifest.workload`. This was frozen in the isolated harness at `e3712ebbc3a539a0fbafbfc8d1950e15f6588c17`; the coverage fixture suite passed 550/550, policy validation passed, and the repository pre-commit local-CI pipeline passed. No product source was changed by this harness correction.

## Exact capture invocations

Both commands ran from the checked-in, clean harness path below, with `GRADLE_USER_HOME` set to `D:\packages\gradle`.

```powershell
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\capture.ps1' `
  -RepositoryRoot 'D:\temp\chimali-sec065-target-6ca' `
  -SourceRevision '6ca153ca3531c3336c007eec15ed63df2d21285f' `
  -Purpose Comparison `
  -TargetRevision '6ca153ca3531c3336c007eec15ed63df2d21285f' `
  -HarnessRoot 'D:\temp\chimali-t123-harness-fix-e4' `
  -DeviceSerial 'emulator-5554' `
  -OutputRoot 'D:\temp\sec065-t123-harness-e3712eb\target'
```

```powershell
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\capture.ps1' `
  -RepositoryRoot 'D:\temp\chimali-sec065-5148c8' `
  -SourceRevision 'e4c64e947bc9d06740c30068d764570d536a2a39' `
  -Purpose Candidate `
  -TargetRevision '6ca153ca3531c3336c007eec15ed63df2d21285f' `
  -HarnessRoot 'D:\temp\chimali-t123-harness-fix-e4' `
  -DeviceSerial 'emulator-5554' `
  -OutputRoot 'D:\temp\sec065-t123-harness-e3712eb\candidate'
```

Target verifier:

```powershell
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\verify.ps1' `
  -RunBundle 'D:\temp\sec065-t123-harness-e3712eb\target\6e200e97-e441-4f0c-aeca-2c39dacb5b64' `
  -PolicyPath 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\policy.json' `
  -TargetBaselineRefresh `
  -OutputDirectory 'D:\temp\sec065-t123-harness-e3712eb\verify-target'
```

Candidate verifier:

```powershell
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\verify.ps1' `
  -RunBundle 'D:\temp\sec065-t123-harness-e3712eb\candidate\d5206b51-6a39-452c-859a-29ba8ee9dc9d' `
  -ComparisonBundle 'D:\temp\sec065-t123-harness-e3712eb\target\6e200e97-e441-4f0c-aeca-2c39dacb5b64' `
  -AcceptedBaselineIndexPath 'D:\octav\coverage-local-validation\baselines\current.json' `
  -PolicyPath 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\policy.json' `
  -ChangedPathsFile 'D:\temp\sec065-t123-harness-e3712eb\candidate\d5206b51-6a39-452c-859a-29ba8ee9dc9d\changed-paths.txt' `
  -OutputDirectory 'D:\temp\sec065-t123-harness-e3712eb\verify-candidate'
```

## Capture and assessment results

| Run | Run ID | Collection/tests | Coverage decision |
| --- | --- | --- | --- |
| Target comparison | `6e200e97-e441-4f0c-aeca-2c39dacb5b64` | Complete; 1,895/1,895 passed; 0 failed/errors/skips | Floors Passed; target refresh Eligible; publication Pending; integration Unverified |
| Candidate | `d5206b51-6a39-452c-859a-29ba8ee9dc9d` | Complete; 1,892/1,892 passed; 0 failed/errors/skips | All floors Passed; comparison Incompatible; regression Failed; publication Pending; integration Failed |

The target and candidate measurement fingerprints match: `3c79090011b340e9fc263b13775a006bfe9600700df49978458ec63e28fa7e48`. Both bind the same harness commit and API 35 device profile. This establishes comparable measurement configuration, not accepted-baseline authority. Verification rejected the comparison because `current.json` names target `fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2`, run `0251dac6-c603-4de9-ad19-e0784460e8ec`, and bundle `t131-commit-07e7099/target-runs/0251dac6-c603-4de9-ad19-e0784460e8ec`; it does not identify the captured 6ca run.

## Artifact SHA-256

| Artifact | SHA-256 |
| --- | --- |
| Target manifest | `5619A770CCFD38FFEF482FB61A9367CAB195C89AFBD42585236D84A35785D106` |
| Target counters | `C4A7D5A14E9559F6C0147AF18C80B4EF8FCB09AA6BE0B94CC133CCCEA35CEACD` |
| Target inventory | `3472201B0D1F3C083508D8A7CEF2ABE86F77186AE3AB325D431ECA2D97FD87FC` |
| Target summary | `A2F4789501285F2D9667132A808B6A57363A247491111BF26D6B9886B67AE0A1` |
| Target verifier decision JSON | `4CF3783AE0DA37F087238460D7BBCD86C8A1DAA25A8A4A3682C1EA0F4AAE5F83` |
| Target verifier decision Markdown | `185315484FD1F123021C226E3235612AC5A72622021DFCC8C8348C1672FCD387` |
| Candidate manifest | `9A2676AD9375937AB0B9DB673AC491C3BFF817D8F1AF86FE365CF9760CB29146` |
| Candidate counters | `28904DEBCCC8AA0288F5472C3068DE1163775852373506544E91FC31B710D4C5` |
| Candidate inventory | `C5E92E56BE23D9AF101FF137B085A57A84627EE67DEFD91A678D72A5DBAA09D2` |
| Candidate summary | `FC678EDFCE37ACF618BEA71FDD120279D4D2C5D127CBE7F9A48CA06FFBA6B312` |
| Candidate verifier decision JSON | `997F226C49D75A9CE60A76F80FE58E9E9C7C9ABB61DFB319733CDE258FC72874` |
| Candidate verifier decision Markdown | `88645664CD404BE171BEB846E8403F98B70889DC5F5CE4E0525626D0404D0122` |
| Candidate FIDO2 connected-device JUnit XML | `53C015F32E91E1719DDE57802195A1B75157C6777D905484259C8AC32E00DA7B` |
| Existing accepted baseline index `D:\octav\coverage-local-validation\baselines\current.json` | `C78B80A5F0D237C54FC1B84FBA5FA2BA6D6912AD8F7346761D639D76FB1963A2` |

## Remaining T123 gate

T123 remains unchecked. The candidate workload and floors pass, but no accepted-target regression result exists. Do not promote the unaccepted 6ca target capture or edit the accepted index. Bind a refreshed candidate to the actual integration target and obtain the exact accepted baseline required by the trusted verifier; leave hosted integration/publication Unverified under the existing waiver.

## Accepted-baseline identity rerun (2026-11-27)

A fresh candidate capture used the exact trusted target revision from `baselines/current.json`, rather than the earlier local comparison target `6ca153ca`. The trusted index was read only and not modified.

- Accepted target in `current.json`: commit `fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2`, tree `5c0ed87b07424a3e572bc7328d1136caa2786280`, prior accepted run `0251dac6-c603-4de9-ad19-e0784460e8ec`, bundle digest `b02174bb8af2cf7c4805f2da404a19c974ef7a4e6df757dab4c4096e929289f9`.
- Fresh candidate e4 run: `dd416046-03e2-49aa-bdc4-47f0c50e217c`; source e4, target revision fa93, corrected harness e3712eb, API 35 x86_64 Android ATD `emulator-5554`; collection complete, **1,892/1,892 tests passed**, all Tier 1/Tier 2/repository floors passed.
- Candidate capture decision against the accepted bundle remained `Incompatible` / regression `Failed`: the accepted bundle’s measurement profile and harness digests predate the current policy, and its workload lacks current required module paths.
- A fresh same-tree comparison capture of fa93 (`446d1d8f-358c-4bef-94df-086c8c25f7e3`) completed with **1,895/1,895 tests passed**, but failed the current floors: `:core:bluetooth` 0%, `:core:ui` 0%, `:feature:onboarding` 16.417%, and `:feature:settings` 0%. Target refresh eligibility is Failed; the accepted index remains unchanged.
- A provisional comparison against that fresh fa93 measurement, without the accepted index, was also rejected as incompatible and reported regressions in `:core:domain` branch coverage (71.16% vs 71.28%) and `:core:data` instructions (80.603% vs 86.872%) and branches (62.185% vs 73.333%). It is not an accepted-baseline result.

The capture fingerprints differ (`3c79090011b340e9fc263b13775a006bfe9600700df49978458ec63e28fa7e48` candidate; `9846fc0358187e37cb6e559e0a6cf1d37efd78609569ebece1f72ebba3ea4b15` target). The candidate e4 inventory has 13 modules and omits `:core:bluetooth`; accepted fa93, live `origin/main` at `f1fd56baf8641cea99edc7fafa8725fdda21044c`, and current workspace HEAD `5148c8b581237b4484b272d2a0bcdb772b031875` each configure 14 modules including `:core:bluetooth`. This e4 measurement therefore does not represent the current workspace candidate. T123 remains open pending a compatible current-candidate/target pair, trusted baseline review, and the separately waived hosted integration gate.

Primary artifact SHA-256 values:

| Artifact | SHA-256 |
| --- | --- |
| Candidate manifest | `C5B4D892195EC2896AECE5840418E88151AFC5B2685B2EDC8AF2F239C83792A4` |
| Candidate counters | `4CABE0F12FA587DAE8342C5287560DA83CB66A6BCF158EB141A93DEEED05820E` |
| Candidate inventory | `C5E92E56BE23D9AF101FF137B085A57A84627EE67DEFD91A678D72A5DBAA09D2` |
| Candidate summary | `CBACB18B4D95F7DDC4CCFEF0E1C3FCF60532BC2A1F9ED5A9F6E8EF0E14624D09` |
| Candidate accepted-index decision JSON | `62D56745A525ED78B32A67FDC375E0A9970B5FE29A99821D52240B25EA533175` |
| Candidate accepted-index decision Markdown | `9DBD0A9BC56EFDDF65A47815037B6C9D265B1FBD2AFADFE55D861EC9C890E816` |
| Fresh fa93 target manifest | `6B46FC69A3EE21F952635F18D66C82B3884A3EEDABC424EB49814E1EFE350A71` |
| Fresh fa93 target counters | `9C959E2B27162BC2A8E9E60BC95989E9F7ED79DA974F3E57D312CA1A857737DE` |
| Fresh fa93 target inventory | `CBB1E98225DCA05407043CD3A855B596A1BD5102369E67393E22F87B6190A6F4` |
| Target-refresh decision JSON | `DFA58EF80FE42DBDE643925D9A464575CC302745BCC9801662272157AC5782FB` |
| Provisional comparison decision JSON | `45885A9493B242F362D24370460473D9E041847310207AC7E5038808A4BC833E` |

Runs and reports are retained under `D:\temp\sec065-t123-fa93-e3712eb\`. No bundle was promoted and no accepted-baseline file was changed.
### Exact invocations for this rerun

```powershell
$env:GRADLE_USER_HOME='D:\packages\gradle'
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\capture.ps1' `
  -RepositoryRoot 'D:\temp\chimali-sec065-5148c8' `
  -SourceRevision 'e4c64e947bc9d06740c30068d764570d536a2a39' `
  -Purpose Candidate `
  -TargetRevision 'fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2' `
  -HarnessRoot 'D:\temp\chimali-t123-harness-fix-e4' `
  -DeviceSerial 'emulator-5554' `
  -OutputRoot 'D:\temp\sec065-t123-fa93-e3712eb\candidate'
```

```powershell
$env:GRADLE_USER_HOME='D:\packages\gradle'
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\capture.ps1' `
  -RepositoryRoot 'D:\octav\coverage-local-validation\t131-target-fa93a40' `
  -SourceRevision 'fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2' `
  -Purpose Comparison `
  -TargetRevision 'fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2' `
  -HarnessRoot 'D:\temp\chimali-t123-harness-fix-e4' `
  -DeviceSerial 'emulator-5554' `
  -OutputRoot 'D:\temp\sec065-t123-fa93-e3712eb\target-refresh'
```

```powershell
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\verify.ps1' `
  -RunBundle 'D:\temp\sec065-t123-fa93-e3712eb\candidate\dd416046-03e2-49aa-bdc4-47f0c50e217c' `
  -ComparisonBundle 'D:\octav\coverage-local-validation\t131-commit-07e7099\target-runs\0251dac6-c603-4de9-ad19-e0784460e8ec' `
  -AcceptedBaselineIndexPath 'D:\octav\coverage-local-validation\baselines\current.json' `
  -PolicyPath 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\policy.json' `
  -ChangedPathsFile 'D:\temp\sec065-t123-fa93-e3712eb\candidate\dd416046-03e2-49aa-bdc4-47f0c50e217c\changed-paths.txt' `
  -OutputDirectory 'D:\temp\sec065-t123-fa93-e3712eb\verify-candidate'
```

```powershell
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\verify.ps1' `
  -RunBundle 'D:\temp\sec065-t123-fa93-e3712eb\target-refresh\446d1d8f-358c-4bef-94df-086c8c25f7e3' `
  -PolicyPath 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\policy.json' `
  -TargetBaselineRefresh `
  -OutputDirectory 'D:\temp\sec065-t123-fa93-e3712eb\verify-target-refresh'
```

The provisional comparison omitted `-AcceptedBaselineIndexPath` and used the fresh fa93 run as `-ComparisonBundle`; the verifier correctly rejected that arbitrary bundle for candidate integration. Exact output and artifact hashes are in the sections above.