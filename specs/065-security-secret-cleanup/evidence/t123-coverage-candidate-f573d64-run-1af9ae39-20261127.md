# T123 candidate coverage run `f573d64` / `1af9ae39` — 2026-11-27

- **Requirement:** FR-013/016; T123; SC-006.
- **Scope:** Full local coverage capture for candidate `f573d64e71396d08019965ea75256dd21d4b6e58` / tree `baa7be5e885e651f37d584e145bf5c5879d32ce8`, targeting `fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2`.
- **Capture:** Run `1af9ae39-dc67-46ec-acad-27f6f203eaee`, API 35 Android ATD x86_64 emulator `emulator-5554`, complete collection. Capture began `2026-11-27T19:39:17Z` and ended `2026-11-27T19:44:11Z`.
- **Harness:** Candidate checkout and trusted harness root `D:\temp\chimali-sec065-candidate-70`, revision `f573d64e71396d08019965ea75256dd21d4b6e58`.
- **Bundle:** `D:\temp\sec065-t123-f573d64e\1af9ae39-dc67-46ec-acad-27f6f203eaee`.
- **Exact capture invocation:**

  ```powershell
  pwsh -NoProfile -File 'D:\temp\chimali-sec065-candidate-70\tools\coverage\capture.ps1' `
    -RepositoryRoot 'D:\temp\chimali-sec065-candidate-70' `
    -SourceRevision 'f573d64e71396d08019965ea75256dd21d4b6e58' `
    -Purpose Candidate `
    -TargetRevision 'fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2' `
    -HarnessRoot 'D:\temp\chimali-sec065-candidate-70' `
    -DeviceSerial 'emulator-5554' `
    -OutputRoot 'D:\temp\sec065-t123-f573d64e'
  ```

- **Workload:** All 296 required suites passed (1,892/1,892 tests); 3 required device tasks and the optional app device task executed and passed. No failures, errors, or skipped tests. The app suite used the `RoutineCoverageExcluded` annotation filter; FIDO2 retained its policy-listed exclusions.
- **Floors:** All configured Tier 1 module instruction/branch floors, Tier 2 instruction floors, and repository aggregate floor passed. Repository instructions were 106,088 covered / 50,464 missed (67.765%). The `:feature:authenticator` Tier 1 zero-instruction proof passed.
- **Floor assessment invocation:**

  ```powershell
  pwsh -NoProfile -File 'D:\temp\chimali-sec065-candidate-70\tools\coverage\verify.ps1' `
    -RunBundle 'D:\temp\sec065-t123-f573d64e\1af9ae39-dc67-46ec-acad-27f6f203eaee' `
    -PolicyPath 'D:\temp\chimali-sec065-candidate-70\tools\coverage\policy.json' `
    -OutputDirectory 'D:\temp\sec065-t123-f573d64e\assessment-floor-only'
  ```

  The decision is intentionally not an overall pass: a Candidate run without its accepted comparison is reported with Compatibility Missing and Integration Failed even though floors pass.

- **Accepted baseline comparison:** The trusted index at `D:\octav\coverage-local-validation\baselines\current.json` identifies the same target commit/tree (`fa93a40...` / `5c0ed87...`) and accepted run `0251dac6-c603-4de9-ad19-e0784460e8ec`. Verification against that exact bundle found the baseline incompatible with this candidate's measured profile: different measurement fingerprint and harness digests, incomplete compiler/host JVM task inventories, extra `:core:bluetooth` production and host-test inventory, and routine-exclusion evidence differences. It also reported lower candidate ratios for domain branch and data instruction/branch coverage; because compatibility failed, these are **not valid regression findings**. Decision: collection complete, tests passed, floors passed, compatibility incompatible, regression failed, publication pending, integration failed.
- **Accepted-index comparison invocation:**

  ```powershell
  pwsh -NoProfile -File 'D:\temp\chimali-sec065-candidate-70\tools\coverage\verify.ps1' `
    -RunBundle 'D:\temp\sec065-t123-f573d64e\1af9ae39-dc67-46ec-acad-27f6f203eaee' `
    -ComparisonBundle 'D:\octav\coverage-local-validation\t131-commit-07e7099\target-runs\0251dac6-c603-4de9-ad19-e0784460e8ec' `
    -AcceptedBaselineIndexPath 'D:\octav\coverage-local-validation\baselines\current.json' `
    -PolicyPath 'D:\temp\chimali-sec065-candidate-70\tools\coverage\policy.json' `
    -OutputDirectory 'D:\temp\sec065-t123-f573d64e\assessment-canonical-index'
  ```

- **Target recapture attempt:** Attempted to recapture target `fa93a40...` with the exact candidate harness to isolate profile compatibility. Run `9a20d6c9-a1ed-4859-978e-e13bb4102871` failed before device preparation or test execution because the candidate policy has no reviewed `production_scope.variants` mapping for target module `:core:bluetooth [src/main/kotlin]`. No target bundle or coverage result was produced. This confirms a policy/source-inventory mismatch that must be resolved before a valid same-profile comparison can be established.
- **Hosted execution:** The existing waiver remains active; hosted integration is **Unverified**.
- **Status:** **Unverified / T123 remains open.** Capture, tests, and floors pass. No compatible accepted-baseline regression result exists; the attempted target refresh could not run with the current candidate policy. Do not interpret incompatible-baseline ratio differences as regression evidence.
- **Key artifact digests (SHA-256):** manifest `2a6e1e0c045628215ec656d1f554b401f38635a18076939f6f2ea4b69c66e56b`; inventory `95fa95d75100679bb822368c7e91b76e2ff84f100243d45dd0bf685149b15fab`; counters `b230974ce4efb0ce24099a2a8c1d76ba0a0f2656c2b7af6598ccfeb39a26d28e`; floor-only decision `55c46f519c9a9e76a659f71fd60d8f5c53e039c696bcab8aba5ebdec09109fc4`; accepted-index decision `0328ede983901c53ca013b4442d8ce64b2973f26474cf4a79077f840b077d3fd`; canonical accepted-index file `c78b80a5f0d237c54fc1b84fba5fa2ba6d6912ad8f7346761d639d76fb1963a2`.
