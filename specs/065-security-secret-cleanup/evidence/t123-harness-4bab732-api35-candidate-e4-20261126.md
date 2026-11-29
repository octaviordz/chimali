# T123 coverage harness and candidate capture — 2026-11-26

## Scope and result

This record covers the final Feature 058 harness revision `4bab732d6b22224b26a2fbb2767e15583f812a6c` and capture attempts against target `6ca153ca3531c3336c007eec15ed63df2d21285f` and candidate `e4c64e947bc9d06740c30068d764570d536a2a39`. Captures ran on the API 35 x86_64 Android ATD emulator `emulator-5554`. Gradle user data was directed to `D:\packages\gradle`.

The target comparison capture completed and its 1,895 tests passed (0 failures, errors, or skips). The candidate capture did not complete: 1,890 of 1,892 tests passed; two failed in the required FIDO2 connected-device run. A full retry also ended with `Collection=Incomplete` and `Tests=Failed`. No candidate pass, floor pass, or regression pass is claimed. T123 remains unchecked.

The separate hosted execution waiver remains active. No hosted runner was reactivated or used.

## Harness change

The isolated harness change explicitly treats the removed `:core:bluetooth` module as optional for runtime-task evidence when the candidate omits it. Comparison fingerprints normalize that module's optional compiler/host-test JVM records, while still requiring all non-optional runtime records and rejecting partial records for the optional module. The harness change was validated with 550 coverage fixture tests passing and policy validation passing. It is frozen at harness commit `4bab732d6b22224b26a2fbb2767e15583f812a6c` (tree `725f41d24f5a5b340c4a7814315cd8f41683eed7`).

## Capture commands

Target comparison capture:

```powershell
$env:GRADLE_USER_HOME='D:\packages\gradle'
pwsh -NoProfile -File 'D:\temp\chimali-t123-harness-fix-e4\tools\coverage\capture.ps1' `
  -RepositoryRoot 'D:\temp\chimali-sec065-target-6ca' `
  -SourceRevision '6ca153ca3531c3336c007eec15ed63df2d21285f' `
  -Purpose Comparison `
  -TargetRevision '6ca153ca3531c3336c007eec15ed63df2d21285f' `
  -HarnessRoot 'D:\temp\chimali-t123-harness-fix-e4' `
  -DeviceSerial 'emulator-5554' `
  -OutputRoot 'D:\temp\sec065-t123-harness-4bab732\target'
```

Candidate capture and full retry used the same command, changing `-RepositoryRoot` to `D:\temp\chimali-sec065-5148c8`, `-Purpose` to `Candidate`, and `-OutputRoot` respectively to:

- `D:\temp\sec065-t123-harness-4bab732\candidate`
- `D:\temp\sec065-t123-harness-4bab732\candidate-retry`

Both candidate runs bound source `e4c64e947bc9d06740c30068d764570d536a2a39` to target `6ca153ca3531c3336c007eec15ed63df2d21285f`, the same frozen harness, and the same emulator.

## Results

| Capture | Run ID | Collection / tests | Test results | Assessment |
| --- | --- | --- | --- | --- |
| Target comparison, 6ca | `dc3be927-ca07-4336-87a0-bfb83a3e78f9` | Complete / Passed | 1,895 passed; 0 failed, errors, or skipped | Target bundle exists. This is a local target capture, not accepted-baseline promotion. |
| Candidate, e4, first attempt | `3a5e0cf0-cb9b-4973-b237-9ddb0477dc6a` | Incomplete / Failed | 1,890 passed; 2 failed; 0 errors or skipped. Required FIDO2 connected suite: 87 tests, 85 passed, 2 failed. | The primary failure was `FidoBleLifecycleDeviceTest.retryAfterFailedStartupConnectsAgainAndRestoresForegroundNotification`; Android raised `ForegroundServiceDidNotStartInTimeException`, then instrumentation reported a process crash. |
| Candidate, e4, full retry | `2598f282-3eea-45de-b9ff-331d346eef4e` | Incomplete / Failed | Capture script returned failure after the required connected-device test phase. | No sealed manifest or archived JUnit XML was produced for this retry; it is retained as a failed attempt only. |

The failed first candidate bundle carries the same measurement fingerprint as the target capture (`db8a8e61939faafe468e547fa26f93259b55ecb06976f6271d5e2076281dfd8f`), and its manifest binds the intended source and target commits. This does not establish a passing comparison because the required candidate workload failed.

Attempting `verify.ps1` on both the target bundle and failed candidate bundle stopped before an assessment: the verifier passed a null `counters.json.workload` value to `Test-WorkloadTaskInventory`. The captured manifests contain workload records, but the canonical counters JSON does not. Consequently floors and regression remain Unverified; do not infer a pass from the counters or the failed candidate bundle.

The target is not the trusted current accepted baseline. `D:\octav\coverage-local-validation\baselines\current.json` still names accepted commit `fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2` and run `0251dac6-c603-4de9-ad19-e0784460e8ec`. The local 6ca capture was not promoted, and no accepted-index file was edited. A valid regression assessment therefore still needs a verifier-compatible workload record and a comparison to a baseline accepted through the normal review process.

## Retained artifacts and hashes

Paths below are on the D: drive to keep build and evidence output off the low-space C: drive.

| Artifact | SHA-256 |
| --- | --- |
| Target manifest: `D:\temp\sec065-t123-harness-4bab732\target\dc3be927-ca07-4336-87a0-bfb83a3e78f9\manifest.json` | `E2EFEE1A3DBA8508FCB58AA424AF6BA35AB9C1D1BDCC9AE1D15D68248CA8E0BF` |
| Target counters: `D:\temp\sec065-t123-harness-4bab732\target\dc3be927-ca07-4336-87a0-bfb83a3e78f9\counters.json` | `B7626E806812346C647EE54C1B0A7E481CA8AD481E2F2340DA436FD717A8B5E5` |
| Target inventory: `D:\temp\sec065-t123-harness-4bab732\target\dc3be927-ca07-4336-87a0-bfb83a3e78f9\inventory.json` | `3472201B0D1F3C083508D8A7CEF2ABE86F77186AE3AB325D431ECA2D97FD87FC` |
| Target summary: `D:\temp\sec065-t123-harness-4bab732\target\dc3be927-ca07-4336-87a0-bfb83a3e78f9\summary.md` | `9DCB08207B8DF9955B6F5841BB3EFDE9FC51F64A12739DC545ACC6F4DAE36614` |
| Candidate manifest: `D:\temp\sec065-t123-harness-4bab732\candidate\3a5e0cf0-cb9b-4973-b237-9ddb0477dc6a\manifest.json` | `67781F0EB5EE45E4B832D68A18B4B4B547B019172B0F75DBE41C6BB648CDCD58` |
| Candidate counters: `D:\temp\sec065-t123-harness-4bab732\candidate\3a5e0cf0-cb9b-4973-b237-9ddb0477dc6a\counters.json` | `23EAB9CA0B03B3FB4F91802D1CF681BAF12F251FFCFB03A0F664F3E0E1AC16AE` |
| Candidate inventory: `D:\temp\sec065-t123-harness-4bab732\candidate\3a5e0cf0-cb9b-4973-b237-9ddb0477dc6a\inventory.json` | `C5E92E56BE23D9AF101FF137B085A57A84627EE67DEFD91A678D72A5DBAA09D2` |
| Candidate summary: `D:\temp\sec065-t123-harness-4bab732\candidate\3a5e0cf0-cb9b-4973-b237-9ddb0477dc6a\summary.md` | `02475CE87B36B3FAE97C8E2F3D2C96F20B53FE26F76165C512AA23DEF9BC289A` |
| Candidate FIDO2 connected JUnit XML: `D:\temp\sec065-t123-harness-4bab732\candidate\3a5e0cf0-cb9b-4973-b237-9ddb0477dc6a\reports\tests\feature\fido2\build\outputs\androidTest-results\connected\androidMain\TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml` | `99EC0E5C2DCABE38DEA45D92732269919A778AE51252B100C0BC30B49EEA0A1C` |

## Remaining work

T123 remains open. The required candidate connected-device workload must pass, canonical counters must include verifier-required workload metadata (or the harness/verifier contract must be corrected and recaptured), and regression must be evaluated against an accepted baseline through `baselines/current.json`. The hosted integration/publication gate remains waived and Unverified; no physical HID, production-signing, or runtime-destination claim is made here.
