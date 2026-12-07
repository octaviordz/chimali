# T168 Application Session Trim Callback Evidence — Candidate `b8859f87`

Date: 2026-12-02

## Candidate-bound source and report

- Candidate commit/tree: `b8859f87c101eb07edc8a6412166fadab1ec0e35` / `21a4afea277fba8833bb51625c66d135eed7beea`.
- Reviewer row: `U-APP-SESSION-TRIM-001`.
- Test source: `app/src/androidTest/kotlin/com/chimali/WalletSessionMemoryPressureCallbackTest.kt`, candidate Git-blob SHA-256 `082ff9d0ca8c046345a7c97e1a7e643bccf144f9191cf7e52e357691d49fd2f8`.
- Candidate test report: `evidence/t168-candidate-b8859f87-20261201/candidate-run/8698d9e8-fd18-429c-9966-1e5715a0eae2/reports/tests/app/build/outputs/androidTest-results/connected/shrunkDebug/TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml`, SHA-256 `62851cef606ce72eeb8675db52a861425147e704044363c46db2fcd50fe1a9c8`.
- Candidate suite index maps the test-source Git-blob SHA to that report. The report contains 22 total tests, 0 failures, 0 errors, 4 skipped; `WalletSessionMemoryPressureCallbackTest` ran 1/1 with no failure or skip.
- Environment in the report: API 35 AOSP ATD, `shrunkDebug` instrumentation.

## What the test establishes

`severeAndroidTrimCallbacksFenceTheProductionWalletGeneration` obtains the real `ChimaliApplication` and its `MasterSeedProvider` from Koin, calls `application.onTrimMemory` for `TRIM_MEMORY_RUNNING_CRITICAL`, `TRIM_MEMORY_BACKGROUND`, and `TRIM_MEMORY_MODERATE`, and verifies that each call advances the provider session generation. A `finally` block calls `provider.clearSession()`.

This is candidate-bound runtime evidence that the production Application callback is wired to the provider and that the selected direct callback invocations fence the session on API 35. It corrects the statement that no b8859 runtime/device execution was retained for this row.

## Limits

The test invokes `onTrimMemory` directly. It does not induce memory pressure or prove that Android delivered these callback levels under real pressure. It also does not prove borrower cancellation, all secret-buffer cleanup, heap/native/provider erasure, or production signing/R8 behavior. The unit test `WalletSessionMemoryPressureTest` separately checks policy level selection and GC-hint ordering; those assertions do not establish platform delivery. Independent reviewer disposition is required.
