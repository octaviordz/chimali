# T123 completion record — 2026-11-29

## Disposition

**T123 is complete with limitations.** The assessed candidate's required local coverage workload and floors passed, its exact-current-main comparison is compatible and non-decreasing, and the candidate run and refreshed target are archived with verified remote read-back. Hosted execution remains waived and **Unverified**. This record does not claim hosted CI success or overall release acceptance.

## Target refresh decision and publication

The independent reviewer accepted target run `0f359071-fb0d-40b3-bb14-f1e77f9076dc` with limitation for a same-tree measurement refresh. On 2026-11-29, authenticated repository owner/admin `octaviordz` recorded `ACCEPT` through `tools/coverage/review-target-baseline-refresh.ps1`, bound to protected `main` commit `f1fd56baf8641cea99edc7fafa8725fdda21044c` / tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487` and prior accepted-index SHA-256 `5ba78b2f5c7d77e40274c435d896d46f9d86537631c2437dc4694583ca24466c`.

The guarded `tools/coverage/publish.ps1 -RefreshAcceptedTarget` published the same-tree target to `swe/coverage-evidence`. Receipt status is `Published`, `retrievable` and `content_readback_verified` are true, and archive commit is `f1a7c3d3b803c4ae955cc8b9fd64d9ac53919d0d`. The new accepted index selects run `0f359071-fb0d-40b3-bb14-f1e77f9076dc`, bundle digest `1e1127fca1d666485f5e22f9974bd0bd1bea7a613560c87eb52b8f9830eb2ff6`, measurement fingerprint `83f0f0889b74c74f2e715b8241aff871b46b0fd839d96e30f7d78ee589ad97a1`, and trusted harness `143a48102d96e3079d1f15f1c4ab9bc4b3d99602`. Its fetched `baselines/current.json` SHA-256 is `051420c5fa976163303c0a01343327bc933feda0f1da976d2d3e7c770ba848a0`; GitHub blob ID is `5dfcff6fe11982eb8ffa87a91e2f7c2a7c74b578`. Recomputed target bundle digest matched the refreshed index. Protected `main` remained at the reviewed commit.

The target run used API 35 x86_64 Android ATD, JDK 21.0.10, Gradle 9.6.0, AGP 9.4.1, Kotlin 2.3.21 and JaCoCo 0.8.15. Its required workload completed 219/219 suites and 1,347/1,347 tests with all configured floors passing. The independent-review packet records the full limits, including API 35 emulator-only capture and hosted integration Unverified.

## Candidate capture and canonical verification

Candidate `e70363d947cf8245d59dd750fe6294daf93f0a21` / tree `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`, run `360623b6-ee54-4bfc-9f16-30d54583fb6e`, used the same trusted harness and measurement fingerprint. The API 35 x86_64 Android ATD capture completed 297 suites and 1,902/1,902 tests with no failures, errors or skips; collection and configured floors passed. Repository instruction coverage was 68.061%. Exact integer comparisons against refreshed target `0f359071` were non-decreasing for every applicable Tier 1 instruction and branch ratio; core-security branch coverage was 273/408 (66.912%) versus target 258/386 (66.839%).

The candidate bundle was separately archived (without promoting it as the accepted target) to `swe/coverage-evidence`. Its receipt reports `Published`, retrievable, and verified read-back at archive commit `763f3106d4244199dcf6aa6fd0368b7b888e811b`; bundle digest is `29d4e6dc3edfa23725df2937ff7c16b7230ed7cf35f6359f5af6ee8598176a40`.

After both publications, the trusted canonical verifier was run against the candidate and the refreshed accepted target/index. Result: `overall_passed=true`, no unmet reasons; collection Complete, tests Passed, floors Passed, comparison Compatible, regression Passed. The verifier reports integration **Unverified**, as required by the hosted-runner waiver. It also reports publication Pending because that field is copied from the sealed candidate capture manifest; the independent candidate publication receipt confirms the later archive publication succeeded. No hosted check was run.

## Exact invocations

### Candidate capture

The sealed candidate manifest has `invocation: null`, and the original shell transcript was not retained. The following complete capture invocation is reconstructed from the immutable run identity, source checkout, harness revision, device serial and output bundle path; it is not presented as a verbatim shell-history record:

```powershell
pwsh -NoProfile -ExecutionPolicy Bypass -File D:/temp/chimali-t123-removed-module/tools/coverage/capture.ps1 `
  -RepositoryRoot D:/temp/chimali-sec065-candidate-70 `
  -SourceRevision e70363d947cf8245d59dd750fe6294daf93f0a21 `
  -Purpose Candidate `
  -TargetRevision f1fd56baf8641cea99edc7fafa8725fdda21044c `
  -HarnessRoot D:/temp/chimali-t123-removed-module `
  -DeviceSerial emulator-5554 `
  -OutputRoot D:/temp/sec065-t123-candidate-main-v3-20261128
```

The candidate checkout currently resolves to the recorded commit/tree and is clean. The retained bundle manifest confirms the target, harness, device and executed required workloads.

Owner/admin review:

```powershell
pwsh -NoProfile -ExecutionPolicy Bypass -File tools/coverage/review-target-baseline-refresh.ps1 `
  -Repository octaviordz/chimali `
  -RunBundle D:/temp/sec065-t123-target-main-v1-20261127/0f359071-fb0d-40b3-bb14-f1e77f9076dc `
  -EvidenceRoot D:/temp/sec065-t123-live-baseline-f1fd-20261128 `
  -TrustedHarnessRoot D:/temp/chimali-t123-removed-module `
  -AcceptedBaselineIndexPath D:/temp/sec065-t123-live-baseline-f1fd-20261128/baselines/current.json `
  -Decision ACCEPT `
  -Reason 'Owner/admin accepts the independently reviewed exact-current-main same-tree target measurement refresh for candidate-compatible T123 verification; hosted integration remains waived and Unverified.'
```

Guarded target publication:

```powershell
pwsh -NoProfile -ExecutionPolicy Bypass -File tools/coverage/publish.ps1 `
  -RunBundle D:/temp/sec065-t123-target-main-v1-20261127/0f359071-fb0d-40b3-bb14-f1e77f9076dc `
  -EvidenceRoot D:/temp/sec065-t123-live-baseline-f1fd-20261128 `
  -Repository octaviordz/chimali `
  -AcceptedBaselineIndexPath D:/temp/sec065-t123-live-baseline-f1fd-20261128/baselines/current.json `
  -VerificationHarnessRoot D:/temp/chimali-t123-removed-module `
  -TargetRefreshReviewRecordPath D:/temp/sec065-t123-live-baseline-f1fd-20261128/reviews/baseline-refresh/0f359071-fb0d-40b3-bb14-f1e77f9076dc/e9890493-d212-43d6-9d98-b566112ea1f2.json `
  -OutputReceiptPath D:/temp/sec065-t123-live-baseline-f1fd-20261128/receipts/0f359071-target-refresh.json `
  -RefreshAcceptedTarget
```

Guarded append-only candidate artifact publication (no accepted-target promotion):

```powershell
pwsh -NoProfile -ExecutionPolicy Bypass -File tools/coverage/publish.ps1 `
  -RunBundle D:/temp/sec065-t123-candidate-main-v3-20261128/360623b6-ee54-4bfc-9f16-30d54583fb6e `
  -OutputReceiptPath D:/temp/sec065-t123-candidate-main-v3-20261128/receipts/360623b6-candidate-publication.json
```

Both publisher invocations required `CHIMALI_COVERAGE_PUBLISH_TOKEN`; it was scoped to each process from the already authenticated owner/admin GitHub CLI credential and removed after the command. No token value is recorded. An initial target-publisher attempt without that variable stopped at credential preflight and made no remote change; the guarded retry succeeded.

Final canonical candidate verification, using the clean trusted harness at commit `143a48102d96e3079d1f15f1c4ab9bc4b3d99602`:

```powershell
pwsh -NoProfile -ExecutionPolicy Bypass -File D:/temp/chimali-t123-removed-module/tools/coverage/verify.ps1 `
  -RunBundle D:/temp/sec065-t123-candidate-main-v3-20261128/360623b6-ee54-4bfc-9f16-30d54583fb6e `
  -ComparisonBundle D:/temp/sec065-t123-live-baseline-f1fd-20261128/runs/0f359071-fb0d-40b3-bb14-f1e77f9076dc `
  -AcceptedBaselineIndexPath D:/temp/sec065-t123-live-baseline-f1fd-20261128/baselines/current.json `
  -PolicyPath D:/temp/chimali-t123-removed-module/tools/coverage/policy.json `
  -ChangedPathsFile D:/temp/sec065-t123-candidate-main-v3-20261128/360623b6-ee54-4bfc-9f16-30d54583fb6e/changed-paths.txt `
  -OutputDirectory D:/temp/sec065-t123-candidate-main-v3-20261128/assessments/accepted-target-refresh-post-publication-0f359071-20261129
```

## Artifact hashes (SHA-256 unless identified otherwise)

| Artifact | Digest |
|---|---|
| Independent target-review packet | `98d440710949eb6047d659b3e13b65c3ad44365576312ed0a0ad56d8e7acd26b` |
| Owner review record | `53b1592ad517fa219577dc5220b099e72debf98c3a545237c453f2b6c923ed9e` |
| Target publication receipt | `226244d0a4c50dbf3ca4774eeee6e0c2b95878d41e81ca055596844e14e75f6e` |
| Refreshed accepted `current.json` | `051420c5fa976163303c0a01343327bc933feda0f1da976d2d3e7c770ba848a0` |
| Target bundle digest | `1e1127fca1d666485f5e22f9974bd0bd1bea7a613560c87eb52b8f9830eb2ff6` |
| Target manifest / counters / inventory | `58b48c9d40d7439f7310e26f847117315d07320ea03b5d32d810cfdbb7e15203` / `27c96df63503adc6caeb1cd17f6ca61a1e74445c27cb4c2954ceedc02bf74953` / `9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c` |
| Candidate capture report | `2e4f939badb63bdf2c7fbde9e8e89ae6c284ab1a3de2b1b766d1072379804688` |
| Candidate bundle digest | `29d4e6dc3edfa23725df2937ff7c16b7230ed7cf35f6359f5af6ee8598176a40` |
| Candidate publication receipt | `df023179d5468e89fa66df21616908209a7653b11839657bc3a81fb8b6d705c8` |
| Candidate manifest / counters / inventory | `9e5bade7d1f8cdd25c52b260d5e19a4e38703d9d2ca99824e99c58f37ccea318` / `9f3c7d0ce5dbbda596b9cc9412f411fa9fd6584fac204575c36e56cb3ad648ab` / `33b04e8f008fa324f16272eab84ae02b309180210f57914939786ca8558366d2` |
| Final canonical decision JSON / Markdown | `6cf66316aa3d5dbcfecb03ee36b4b950516ba2771889ce3a90ef8e1b74776d2c` / `9d3d0e563d44fce80c0fec9f63bedd4639c201dabe8bb2f78ad83e632bc3b60a` |

Archived publication records are available at [target refresh acceptance](https://github.com/octaviordz/chimali/blob/swe/coverage-evidence/assessments/0f359071-fb0d-40b3-bb14-f1e77f9076dc/target-refresh-acceptance.json), [target publication summary](https://github.com/octaviordz/chimali/blob/swe/coverage-evidence/assessments/0f359071-fb0d-40b3-bb14-f1e77f9076dc/publication.json), [candidate publication summary](https://github.com/octaviordz/chimali/blob/swe/coverage-evidence/assessments/360623b6-ee54-4bfc-9f16-30d54583fb6e/publication.json), and [candidate coverage summary](https://github.com/octaviordz/chimali/blob/swe/coverage-evidence/runs/360623b6-ee54-4bfc-9f16-30d54583fb6e/summary.md).
