# T123 candidate coverage capture — `36ccd1e` / run `b200ff08`

## Candidate and capture

- Candidate source: `36ccd1e17c75e54fca041c625c6785ffc8b42beb`; tree `2f0d289aba8bc0976df7a4f88b7f59737c69646f`.
- Comparison target: `f1fd56baf8641cea99edc7fafa8725fdda21044c`.
- Run: `b200ff08-a7f2-46ae-a506-7429564c3598`; device: Android ATD x86_64 emulator, API 35 (`emulator-5554`).
- Toolchain: JDK 21.0.10, Gradle 9.6.0, AGP 9.5.1, Kotlin 2.3.21, JaCoCo 0.8.15.
- Harness: `e3712ebbc3a539a0fbafbfc8d1950e15f6588c17`; collection completed 2026-11-27 06:34:16–06:50:14 UTC.
- Capture bundle: `D:\temp\sec065-t123-current-main-e3712eb\candidate-final4\b200ff08-a7f2-46ae-a506-7429564c3598`.
- Assessment: `D:\temp\sec065-t123-current-main-e3712eb\assessments\b200ff08-floor-only`.

## Invocation

The sealed manifest binds the source, target, harness, device, workload and artifact set. The command is reconstructed from those bound values because the launcher shell history was not retained:

```powershell
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\capture.ps1' `
  -RepositoryRoot 'D:\temp\chimali-t123-candidate-5148' `
  -SourceRevision '36ccd1e17c75e54fca041c625c6785ffc8b42beb' `
  -Purpose Comparison `
  -TargetRevision 'f1fd56baf8641cea99edc7fafa8725fdda21044c' `
  -HarnessRoot 'D:\temp\chimali-t123-harness-fix-e4' `
  -DeviceSerial 'emulator-5554' `
  -OutputRoot 'D:\temp\sec065-t123-current-main-e3712eb\candidate-final4'
```

Required workload outcome in the manifest: 296 suites, 1,889 tests, 1,889 successful, zero failures, errors or skips. Collection status is `Complete`; test status is `Passed`.

## Coverage verification

The pinned policy verifier was first run without a comparison bundle to assess collection, suite outcomes and policy floors:

```powershell
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\verify.ps1' `
  -RunBundle 'D:\temp\sec065-t123-current-main-e3712eb\candidate-final4\b200ff08-a7f2-46ae-a506-7429564c3598' `
  -PolicyPath 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\policy.json' `
  -OutputDirectory 'D:\temp\sec065-t123-current-main-e3712eb\assessments\b200ff08-floor-only'
```

Applicable module floors passed; repository instruction coverage was 67.527% against the 50% floor. Without a comparator, the overall decision is **FAIL**: comparison compatibility is `Missing`, regression is `Failed`, and integration is `Failed`.

The verifier was then run with the trusted archived baseline index at `D:\octav\source\repos\.worktrees\chimali\coverage-evidence\064-trusted-index-baseline-2026-11-12\baselines\current.json`, binding accepted run `78f8ea3f-4c7a-4500-8079-4a315ee9ec7b` (accepted bundle digest `d8f8613fe0e5df247ad7314f2eb1d94db95b677c31369598b7d5917fce450c64`) for the exact target commit. The accepted baseline fingerprint is `d242e5d6221b90aa5c5fe4e14e27cdcf40c06c4d1502ae15ecc3e78af36105c0`; the candidate fingerprint is `3c79090011b340e9fc263b13775a006bfe9600700df49978458ec63e28fa7e48`. The exact invocation was:

```powershell
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\verify.ps1' `
  -RunBundle 'D:\temp\sec065-t123-current-main-e3712eb\candidate-final4\b200ff08-a7f2-46ae-a506-7429564c3598' `
  -ComparisonBundle 'D:\octav\source\repos\.worktrees\chimali\coverage-evidence\064-trusted-index-baseline-2026-11-12\runs\78f8ea3f-4c7a-4500-8079-4a315ee9ec7b' `
  -AcceptedBaselineIndexPath 'D:\octav\source\repos\.worktrees\chimali\coverage-evidence\064-trusted-index-baseline-2026-11-12\baselines\current.json' `
  -PolicyPath 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\policy.json' `
  -OutputDirectory 'D:\temp\sec065-t123-current-main-e3712eb\assessments\b200ff08-accepted-baseline'
```

The verifier rejected the baseline as **Incompatible** with the current candidate policy and harness. The baseline uses AGP 9.4.1, an older measurement fingerprint and older harness/policy digests; its manifest also lacks required production-module workload records expected by the current policy. The current candidate uses AGP 9.5.1. The verifier reported lower instruction/branch ratios in `:core:security`, `:core:domain`, and `:core:data`, but these are not valid regression findings because the baseline compatibility gate failed. No compatible accepted comparison is established. The decision artifacts are `D:\temp\sec065-t123-current-main-e3712eb\assessments\b200ff08-accepted-baseline\decision.json` and `decision.md`.

There is also a fresh target run for the same commit (`487e6f6b-3c69-41e6-bbe1-ec8af37139eb`) with passing floor verification and `baseline_refresh=Eligible`. It is not accepted or promoted, and its AGP 9.4.1 measurement profile differs from the candidate's AGP 9.5.1 profile. No baseline was promoted and no valid regression claim is made. The existing hosted-execution waiver remains in effect; hosted integration is unverified.

## Artifact digests (SHA-256)

| Artifact | SHA-256 |
| --- | --- |
| `manifest.json` | `41f0044e2b4a67a85528de4926164e627dfc4673db7679369f2fdb8806ca8087` |
| `counters.json` | `fda44e72532f3e06b77f747ce5a48452611e6ea0c8fd79ad45092341fc80c2d0` |
| `inventory.json` | `2434fd9f2718b6a8250d3510a4ab9d3c73a1efb936d375af3f5c157130191763` |
| `changed-paths.txt` | `570e825a212c4298d4717a600379a1d5313e5ce2bd49849000a7358fe4768429` |
| `summary.md` | `6551320b55ba242ba2fe7479edbdfb19fe7a2f432eee2324aa1925f141058b0b` |
| `decision.json` | `d9e16c4852b8f07519b4909c0654375203946c1dd544440dbffd28232afd41c9` |
| `decision.md` | `39ad143dab1a950a0398138f2bc0e0a7cf57c8b479b777ce7a26ed41373691e6` |
| Accepted-baseline comparison `decision.json` | `df8721509e8d19a2a6a1c27aa381446c98947187aae9be0c793a809da23c3105` |
| Accepted-baseline comparison `decision.md` | `5c359419ca2656bd5bb6b2158d6edc9f77d868408017cdc737f9cee114729fa6` |
| Accepted baseline index `current.json` | `5ba78b2f5c7d77e40274c435d896d46f9d86537631c2437dc4694583ca24466c` |

## T123 status

The exact candidate's local collection, required test workload and coverage floors are demonstrated. T123 remains **open and Unverified** because the accepted baseline is incompatible with the current policy, harness, and AGP 9.5.1 measurement profile, preventing a valid regression comparison. The hosted-execution waiver is recorded; hosted integration remains unverified. This is not candidate coverage acceptance.
