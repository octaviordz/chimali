# T168 additional d441834 source/report crosswalk

Date: 2026-12-08

## Scope

This supplement identifies exact-candidate JUnit suites relevant to four rows that remain `Unresolved` with `matching_suite_count=0` in the reviewer response. It binds both production and test-source blobs to candidate `d44183459dc63d8c4cd18a3cccf344f592f0bcea` / tree `0b677241f27a84057192422cd27ea73495840807`, and each report to capture `d2175280-e3fd-4a37-af7d-72d67084169b`.

| Usage row | Candidate source | Exact-candidate suite / relevant methods | Cases |
|---|---|---|---:|
| `U-APP-SHELL-OVERLAY-001` | `AppShellWithOverlay.kt` | `AppShellWithOverlayTest`: `ceremonyRequestDismissesSettingsWithoutDisposingMainShell`; `systemBackClosesSettingsAndRestoresPendingCeremonyPrompt` | 2 |
| `U-FIDO-REGISTRATION-PROMPT-SCREEN-UI-OWNER-001` | `RegistrationPromptScreen.kt` | `RegistrationPromptScreenTest`: RP/user and consent text, TalkBack grouping, progress/error states and confirm/cancel callbacks | 8 |
| `U-FIDO-UV-SERVICE-CONTRACT-001` | `UserVerificationService.kt` | `UserVerificationServiceDeviceTest`: `fidoPromptConfigurationBuildsForThisAndroidVersion`; `deviceCredentialAvailabilityMatchesAndroidPlatformSupport` | 2 |
| `U-SEC065-FIDO-013-LIFECYCLE-HELPER` | `LifecycleClearedState.kt` | `LifecycleClearedStateTest`: `stopsDisplayingAndReleasesLastStateValueWhenLifecycleStops` | 1 |

## Report bindings

- API 35 connected `feature:fido2` report: `t168-candidate-d441834-20261208/candidate-run/reports/tests/feature/fido2/build/outputs/androidTest-results/connected/androidMain/TEST-t168_api35_4e902fa(AVD) - 15.xml`, SHA-256 `50409131f10a9691569d346db1c7c9ff7044860af7c850ec08a3f5d8e812b9e7` (89 tests, 0 failures, 0 errors, 0 skips).
- API 35 connected `app:shrunkDebug` report: `t168-candidate-d441834-20261208/candidate-run/reports/tests/app/build/outputs/androidTest-results/connected/shrunkDebug/TEST-t168_api35_4e902fa(AVD) - 15.xml`, SHA-256 `1b0d05c38c5f43bb5201c23777564befd04d758818c09fa1f73242408cae142f` (25 tests, 0 failures, 0 errors, 5 unrelated heap-audit skips).
- Both report hashes are present in the sealed candidate packet manifest and `SHA256SUMS.txt`.

## Limits for reassessment

These are test/report attribution findings, not new execution or blanket security acceptance. The overlay tests establish synthetic navigation/retention behavior only. Registration screen tests establish visible text and UI callback behavior, not heap erasure of Compose, TalkBack or system prompt copies. The user-verification tests exercise the Android implementation on one API 35 emulator and do not prove all interface implementors or physical/OEM behavior. The lifecycle helper test covers its one tested stop transition; framework-renderer and accessibility snapshots remain outside the test's erasure claim. Request the independent reviewer to reassess only these bounded claims. Do not alter the sealed packet or reviewer-owned response.

`verify-crosswalk.py` checks candidate/tree/capture identities, source and test-source hashes, unchanged reviewer row states, report hash/index bindings, suite counters, and expected testcase names.
