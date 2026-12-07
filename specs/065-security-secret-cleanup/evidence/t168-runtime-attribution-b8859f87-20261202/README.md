# T168 Candidate Runtime Attribution Supplement — `b8859f87`

Date: 2026-12-02

This supplement addresses exact-candidate API 35 ATD instrumentation reports that are mapped in the candidate test suite index, while preserving the limited scope of the tests. Candidate commit/tree: `b8859f87c101eb07edc8a6412166fadab1ec0e35` / `21a4afea277fba8833bb51625c66d135eed7beea`.

## App shell overlay instrumentation

Rows: `U-APP-SHELL-OVERLAY-001`, `U-APP-SHELL-OVERLAY-TEST-001`.

- Test source: `app/src/androidTest/kotlin/com/chimali/navigation/AppShellWithOverlayTest.kt`; candidate SHA-256 `02ff13057c6b689e477d4e7c7cb4512af6d76a965b78905072e8874172e5d3b6`.
- Report: `candidate-run/8698d9e8-fd18-429c-9966-1e5715a0eae2/reports/tests/app/build/outputs/androidTest-results/connected/shrunkDebug/TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml`; SHA-256 `62851cef606ce72eeb8675db52a861425147e704044363c46db2fcd50fe1a9c8`.
- Both `ceremonyRequestDismissesSettingsWithoutDisposingMainShell` and `systemBackClosesSettingsAndRestoresPendingCeremonyPrompt` are present and passed. The enclosing API 35 report has 22 tests, 0 failures, 0 errors, 4 skips.
- These Compose tests use synthetic navigation/UI state and establish shell retention/restoration behavior only. They do not include real vault/FIDO secret owners or assert terminal secret cleanup, heap state, IME state, or production R8 behavior.

## Paired-device screen lifecycle instrumentation

Row: `U-SEC065-FIDO-013-PAIRED-LIFECYCLE-TEST`.

- Test source: `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/presentation/ui/PairedDevicesSectionLifecycleTest.kt`; candidate Git-blob SHA-256 `5f8d480577bddd17a40d3910d36288b0de3d33d0f96e5abae31f833fdacf5bca`.
- Report: `candidate-run/8698d9e8-fd18-429c-9966-1e5715a0eae2/reports/tests/feature/fido2/build/outputs/androidTest-results/connected/androidMain/TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml`; SHA-256 `5dd28fd9ee44182077edff72800336c70a971a315966907978640c2addc02472`.
- `stoppingScreenCancelsRemovalSnackbarAndRestoresDevice` is present and passed. Its suite has 89 tests, 0 failures, 0 errors, 0 skips on API 35 ATD.
- The test uses a synthetic paired device and lifecycle owner; it proves the snackbar undo path prevents a pending synthetic removal when the Compose screen stops. It does not establish live Bluetooth HID, real host disconnect, secret-buffer cleanup, or device/OEM lifecycle delivery beyond this test.

## Session-trim callback instrumentation

Rows: `U-APP-SESSION-TRIM-001`, `U-WALLET-TRIM-CALLBACK-TEST-001`.

- Test source: `app/src/androidTest/kotlin/com/chimali/WalletSessionMemoryPressureCallbackTest.kt`; candidate Git-blob SHA-256 `082ff9d0ca8c046345a7c97e1a7e643bccf144f9191cf7e52e357691d49fd2f8`.
- It is present and passed 1/1 in the API 35 app report above. It directly calls `ChimaliApplication.onTrimMemory` for three severe levels and checks provider session-generation fencing.
- It does not induce actual memory pressure or prove that Android delivered the callback. The scoped trim note and handoff are also at `evidence/t168-app-session-trim-b8859f87-20261202/`.

## Attribution correction and review request

These reports establish that the tests executed on the exact candidate in API 35 ATD instrumentation. They correct claims that the tests were not executed or that candidate runtime evidence was absent. The tests remain narrow and do not satisfy broader secret-lifecycle, heap/provider, production-signing, or real Bluetooth claims. Request independent row-level reassessment using `independent-review-handoff.md`; the original response CSV and Pending disposition remain unchanged.
