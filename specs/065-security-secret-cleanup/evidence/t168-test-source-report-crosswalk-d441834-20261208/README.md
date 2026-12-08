# T168 exact-candidate test-source/report crosswalk

Date: 2026-12-08

## Finding

The d441834 reviewer response leaves seven test-owner rows `Unresolved` with `matching_suite_count=0`. However, the exact-candidate capture contains their test classes in its API 35 `feature:fido2` and app connected-device JUnit reports. Each test-source digest matches the reviewer row's `candidate_source_sha256`; both reports are in the sealed candidate packet's checksum manifest. The fido2 report records 89 tests, 0 failures, 0 errors, and 0 skips. The app report records 25 tests, 0 failures/errors and 5 skips; the skipped tests are in an unrelated heap-audit class, and neither mapped app-suite test is skipped. This is a source/report attribution gap in the row mapping, not newly produced runtime evidence.

| Usage row | Candidate test source SHA-256 | Exact report suite and asserted method(s) | Cases |
| --- | --- | --- | ---: |
| `U-FIDO-LOCAL-PROFILE-DB-TEST-001` | `ac1f24a30d948f914323f8675dfa7e77ad14f9b249ec7cfcfa6e96f6f0e10e8b` | `LocalProfileLifecycleTest`: `emptyEncryptedRecoveryStoreInitializesAndReconstructsTheSameWalletAndDatabase`; plus six wallet-owner, provider, generation-fence and projection-rollback tests | 7 |
| `U-SEC065-FIDO-013-PAIRED-LIFECYCLE-TEST` | `5f8d480577bddd17a40d3910d36288b0de3d33d0f96e5abae31f833fdacf5bca` | `PairedDevicesSectionLifecycleTest#stoppingScreenCancelsRemovalSnackbarAndRestoresDevice` | 1 |
| `U-SEC065-FIDO-013-STATE-LIFECYCLE-TEST` | `d00e8540be3f54e4ce3320cfe87f18d6a1b54a826473d493d5c11cf58e32633e` | `LifecycleClearedStateTest#stopsDisplayingAndReleasesLastStateValueWhenLifecycleStops` | 1 |
| `U-SEC065-FIDO-015-LIFECYCLE-STATE-TEST` | `d00e8540be3f54e4ce3320cfe87f18d6a1b54a826473d493d5c11cf58e32633e` | `LifecycleClearedStateTest#stopsDisplayingAndReleasesLastStateValueWhenLifecycleStops` | 1 |
| `U-SEC065-FIDO-024-EDIT-SCREEN-TEST` | `dfadb0f56fd5f0f5b4e80c59f92326ec6a036fc467492c17bc70d872df5c203d` | `EditPairedDeviceScreenLifecycleTest#clearsUnsubmittedAliasDraftWhenStoppedAndRestoresPersistedAliasOnResume` | 1 |
| `U-APP-SHELL-OVERLAY-TEST-001` | `02ff13057c6b689e477d4e7c7cb4512af6d76a965b78905072e8874172e5d3b6` | `AppShellWithOverlayTest#ceremonyRequestDismissesSettingsWithoutDisposingMainShell`; `#systemBackClosesSettingsAndRestoresPendingCeremonyPrompt` | 2 |
| `U-FIDO-AUTH-PROMPT-TEST-OWNER-001` | `a76e8e3d2789e7f388a851a9f9ac34f2ba6b63c9971e93c62e333beb1bc17d9f` | `AuthenticationPromptScreenTest` synthetic UI-state assertions | 7 |

The first test's lifecycle suite is exact-candidate Android device evidence for synthetic encrypted recovery/database reconstruction and related provider/owner behavior. The three Compose tests assert narrow synthetic lifecycle transitions. They do not prove heap/native/IME/accessibility retention, production signing/R8, iOS behavior, physical-media/WAL erasure, or all behaviors of the source files. The reviewer should reassess each row's scope and retain those limits.

## Bindings

- Candidate: `d44183459dc63d8c4cd18a3cccf344f592f0bcea`, tree `0b677241f27a84057192422cd27ea73495840807`
- Capture: `d2175280-e3fd-4a37-af7d-72d67084169b`
- Device: Android 15/API 35 emulator `emulator-5556`
- Report: `t168-candidate-d441834-20261208/candidate-run/reports/tests/feature/fido2/build/outputs/androidTest-results/connected/androidMain/TEST-t168_api35_4e902fa(AVD) - 15.xml`
- Report SHA-256: `50409131f10a9691569d346db1c7c9ff7044860af7c850ec08a3f5d8e812b9e7`
- App report: `t168-candidate-d441834-20261208/candidate-run/reports/tests/app/build/outputs/androidTest-results/connected/shrunkDebug/TEST-t168_api35_4e902fa(AVD) - 15.xml`, SHA-256 `1b0d05c38c5f43bb5201c23777564befd04d758818c09fa1f73242408cae142f`.
- Both reports are covered by the sealed candidate packet's `SHA256SUMS.txt` and `candidate-run/manifest.json`.

`verify-test-source-report-crosswalk.py` checks candidate/run identity, reviewer-row state and hashes, source-file digests, both report digests/indexing and the expected passing test methods. Its output is in `verification-output.txt`; this supplement does not alter the sealed packet or reviewer response. The canonical `ProductionAppProcessRestartTest` also appears in the general `shrunkDebug` report, but its methods exit without exercising the two-phase path when the dedicated run ID is absent; only the separate process-restart supplement reports that behavior.
