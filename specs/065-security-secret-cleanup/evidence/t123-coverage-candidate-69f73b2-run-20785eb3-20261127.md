# T123 final-candidate coverage capture — `69f73b2` / run `20785eb3`

## Candidate, target, and capture

- Candidate commit/tree: `69f73b2e4f4b65f6f53f61f948cc3585588fa85e` / `6a28c41d99581b7d54fb8af2eae30d193f449793`.
- Target commit/tree: `f1fd56baf8641cea99edc7fafa8725fdda21044c` / `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`.
- Run: `20785eb3-793b-419d-93ec-a8b9f065fda4`; purpose `Comparison`; collection complete.
- Device: API 35 Android ATD x86_64 emulator `emulator-5554`.
- Time: 2026-11-27 10:19:12–10:36:19 UTC.
- Toolchain: JDK `21.0.10+1-b1163.105`; Gradle 9.6.0; AGP 9.4.1; Kotlin 2.3.21; JaCoCo 0.8.15.
- Trusted harness: commit `e3712ebbc3a539a0fbafbfc8d1950e15f6588c17`, tree `1aa829574518279f295bf170605d10b20ea1396e`.
- Bundle: `D:\temp\sec065-t123-final-cleanup\20785eb3-793b-419d-93ec-a8b9f065fda4`.
- Assessment against the then-accepted baseline: `D:\temp\sec065-t123-final-cleanup\assessment-69f-accepted-baseline`.

The capture manifest binds the candidate and target commits, clean preflight/postflight, toolchain, harness file digests, device, workload, execution data, and artifact set. The original launcher shell transcript was not retained; the invocation below is reconstructed from those sealed manifest fields.

```powershell
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\capture.ps1' `
  -RepositoryRoot 'D:\temp\chimali-t123-candidate-5148' `
  -SourceRevision '69f73b2e4f4b65f6f53f61f948cc3585588fa85e' `
  -Purpose Comparison `
  -TargetRevision 'f1fd56baf8641cea99edc7fafa8725fdda21044c' `
  -HarnessRoot 'D:\temp\chimali-t123-harness-fix-e4' `
  -DeviceSerial 'emulator-5554' `
  -OutputRoot 'D:\temp\sec065-t123-final-cleanup'
```

## Workload and observed results

- Manifest records 296 required suites and 1,892 tests: 1,892 executed and successful, zero failed, zero errors, zero skipped.
- Verifier decision records collection **Complete**, tests **Passed**, and all applicable module floors **Passed**.
- Tier 1 coverage: `:core:security` 81.634% instructions / 65.122% branches; `:core:domain` 77.550% / 71.160%; `:core:data` 80.603% / 62.185%; `:feature:fido2` 77.495% / 65.951%.
- Repository instruction coverage: 67.765% (106,088 covered; 50,464 missed).
- Hosted integration remains Unverified under the existing waiver.

## Regression decision and limitation

The verifier output is **Fail / incomplete**, not a valid candidate regression disposition. The accepted baseline index at the time pointed to run `78f8ea3f-4c7a-4500-8079-4a315ee9ec7b`; that run is incompatible with the trusted harness and workload policy (stale measurement/harness digests and missing required observed production-module and host-test workload data). The verifier therefore cannot establish a valid comparison. Its reported candidate regression values against this incompatible baseline are not evidence of a valid regression finding or acceptance.

A same-tree target refresh was separately captured as run `487e6f6b-3c69-41e6-bbe1-ec8af37139eb`. The trusted verifier reports it **Eligible** for refresh, with collection/tests/floors passed; hosted integration remains Unverified. The target has not been promoted to the accepted baseline index. After authorized review/promotion, candidate `69f73b2` must be reverified against that exact accepted index before T123 can close.

See [the candidate-bound baseline refresh review packet](t123-target-baseline-refresh-review-packet-candidate-69f73b2-20261127.md) for the owner review request and target digests.

## Artifact digests

| Artifact | SHA-256 |
|---|---|
| Candidate `manifest.json` | `88bba186bdefc4700dd1c6b145302fd2fc8e22fba3401c70cc4a3676459d2485` |
| Candidate `inventory.json` | `95fa95d75100679bb822368c7e91b76e2ff84f100243d45dd0bf685149b15fab` |
| Candidate `counters.json` | `d1b3128c26b13a65d67686d0d91c7e57b54da4ea93d7194ebbdf30a30a48450e` |
| Candidate verifier `decision.json` | `219d99b84f7d562882d4b002d18b9137d0bb5d50f384e930efb991357ed39f98` |

