# T123 — refreshed candidate coverage assessment — 2026-11-26

## Candidate and capture

- Candidate source commit: `e4c64e947bc9d06740c30068d764570d536a2a39`
- Candidate source tree: `a8acf6c59230d2a6e69de89d35aaba65d08acabc`
- Intended comparison target: `6ca153ca3531c3336c007eec15ed63df2d21285f`
- Policy: `chimali-coverage-v1`
- Measurement fingerprint: `62835c1402b8c624b65c2cf47c79db8b90b9b7a5768840df5b35f25899987268`
- Capture run: `c97f2d09-b609-43cb-bd21-634aa7063dfe`
- Capture bundle (retained outside the checkout on D:): `D:\temp\sec065-t123-capture-e4c64e9\c97f2d09-b609-43cb-bd21-634aa7063dfe`
- Device: `emulator-5554`, Android ATD x86_64, API 35
- Toolchain: JDK 21.0.10, Gradle 9.6.0, AGP 9.5.1, Kotlin 2.3.21, JaCoCo 0.8.15
- Capture interval: 2026-11-26 20:42:20–20:54:43 UTC
- Git preflight and postflight were clean. Collection completed with no collection errors.

The original shell history did not retain the full command line. The immutable manifest and run record retain the exact arguments; the following PowerShell 7 invocation reconstructs them for reproduction:

```text
pwsh -NoProfile -File tools/coverage/capture.ps1 `
-RepositoryRoot D:\temp\chimali-sec065-5148c8 `
-SourceRevision e4c64e947bc9d06740c30068d764570d536a2a39 `
-Purpose Candidate `
-TargetRevision 6ca153ca3531c3336c007eec15ed63df2d21285f `
-HarnessRoot D:\temp\chimali-sec065-5148c8 `
-DeviceSerial emulator-5554 `
-OutputRoot D:\temp\sec065-t123-capture-e4c64e9
```

The required host and connected-device workloads completed: 1,892 tests across 296 suites, 1,892 successful, zero failures, zero errors, and zero skips. The manifest records the required FIDO2, common, and settings connected-device tasks as executed and passing; the optional app connected test also executed and passed. Policy-declared empirical/audit exclusions are recorded in the manifest and inventories.

## Verification result

The candidate bundle was assessed with `tools/coverage/verify.ps1`, using the candidate policy and writing the immutable assessment outside the sealed run bundle. The original shell history did not retain its full command line; the exact recorded arguments are:

```text
pwsh -NoProfile -File tools/coverage/verify.ps1 `
-RunBundle D:\temp\sec065-t123-capture-e4c64e9\c97f2d09-b609-43cb-bd21-634aa7063dfe `
-PolicyPath D:\temp\chimali-sec065-5148c8\tools\coverage\policy.json `
-OutputDirectory D:\temp\sec065-t123-capture-e4c64e9\assessments\c97f2d09-b609-43cb-bd21-634aa7063dfe-floor-only
```

All applicable module and repository coverage floors passed. The repository instruction result was 67.765%; all applicable Tier 1 module instruction and branch floors passed. This is a floor-only result, not an overall candidate acceptance: the decision is **FAIL** because no accepted comparison bundle was supplied. The verifier records comparison compatibility as Missing, regression as Failed, publication as Pending, and integration as Failed. Its unmet reason is that a baseline comparison bundle is required for a Candidate run.

The accepted-target capture was retried from the clean target checkout at `6ca153ca3531c3336c007eec15ed63df2d21285f`, using the e4c64e9 harness and the API 35 emulator. Exact command:

```text
pwsh -NoProfile -File D:\temp\chimali-sec065-5148c8\tools\coverage\capture.ps1 `
  -RepositoryRoot D:\temp\chimali-sec065-target-6ca `
  -SourceRevision 6ca153ca3531c3336c007eec15ed63df2d21285f `
  -Purpose Comparison `
  -TargetRevision 6ca153ca3531c3336c007eec15ed63df2d21285f `
  -HarnessRoot D:\temp\chimali-sec065-5148c8 `
  -DeviceSerial emulator-5554 `
  -OutputRoot D:\temp\sec065-t123-capture-e4c64e9\target-retry-20261126
```

The attempt started as run `1bde0e2e-79b2-480c-b5c0-504cc64eea2d` and stopped during target APK build, before APK creation, device reset, or test execution. The target still contains production source in `:core:bluetooth`, which the current reviewed candidate policy does not map to `production_scope.variants`; the harness rejected that unmapped module. No target coverage bundle was produced, so candidate regression comparison remains unverified. Capturing the target under a different policy and comparing its counters would not be valid because the measurement fingerprints would differ. Captured console output: `evidence/t123-target-comparison-preflight-candidate-e4c64e9-20261126.txt` (SHA-256 `1ad690a00cd74abeceb9f0baeafbd02f6d618dfbc1c487d26df366ae9ca30e47`).

The existing hosted-execution waiver remains active; no hosted runner was enabled or claimed as passed.

## Key artifact hashes

SHA-256 values below are verified against the retained capture bundle. The bundle's `manifest.json` also lists hashes for the complete captured artifact set, including raw JaCoCo execution data, reports, test XML, and inventories.

| Artifact | SHA-256 |
| --- | --- |
| `manifest.json` | `97735a1007be33f7f3b79ee314c6db198ca6bee5b036e103d3b41748131e4472` |
| `counters.json` | `68144d011092f3b531ebd2c255d67f51ab02e9a2cff8a62783cbf9b266e486e7` |
| `inventory.json` | `c5e92e56be23d9af101ff137b085a57a84627ee67defd91a678d72a5dbaa09d2` |
| `summary.md` | `4fda206c64414f49bdf32d9775301e3c7d14bedd3f7f234d581d1373f2b2e4ac` |
| `changed-paths.txt` | `ce23e1a00a95b45a5dd86be19a2cabc8aec951cc8e46e1a2eb6dc2e945cdc530` |
| `fido2-not-tests.txt` | `df32fa64d738ec096bcb49e76daa7dff63fa957d5a25e890bbb9a560506d26cf` |
| `app-not-tests.txt` | `710af59ae37eddad446a3e13b3c8b5fc6cabd34cf570e36bfdfbc963599f50a9` |
| `decision.json` | `143b59cd9a3d0f78635df2d2fdaf863f057e94543afee41accadcbff991fb9a7` |
| `decision.md` | `c8f7410661f66b65fb41edf516a7459944d20085e8da5c101af3168bf8806594` |

## T123 disposition

Local candidate collection, required test workload, and coverage floors are demonstrated for this exact candidate. T123 remains **open** because the accepted-target regression comparison is unavailable and the hosted integration is waived/unverified. This record does not make an overall coverage acceptance claim.
