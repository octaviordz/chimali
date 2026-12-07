# T168 Clipboard DI Resolution Evidence — Candidate `b8859f87`

Date: 2026-12-02

## Candidate identity

- Candidate commit: `b8859f87c101eb07edc8a6412166fadab1ec0e35`
- Candidate tree: `21a4afea277fba8833bb51625c66d135eed7beea`
- Reviewer row: `U-APP-CLIPBOARD-DI-001`
- Source under review: `app/src/main/kotlin/com/chimali/ChimaliApplication.kt` (candidate CSV SHA-256 `a84919b46fcd152dd2f7ed12e2391f51c25ec505ad93d6d39dd563d309612b4c`)

## Exact-candidate test source and report

The exact-candidate instrumentation test `com.chimali.di.VaultPasskeyWiringTest#productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder` is present in `app/src/androidTest/kotlin/com/chimali/di/VaultPasskeyWiringTest.kt` (SHA-256 `3e4e515ec7b1f64d8ccfb12f476e862371e7f4c0a46541e3977b95d77dffe448`). It performs these assertions:

1. Resolves `ClipboardManagerService` from the running `ChimaliApplication` Koin graph and asserts that it is `AndroidClipboardManagerService`.
2. Constructs isolated Koin graphs with core modules before feature modules and in reverse order; resolves the same service in each and asserts its Android implementation.
3. Closes each isolated graph in `finally`.

The candidate test-suite index maps this source hash to the exact-candidate `shrunkDebug` API 35 report:

`candidate-run/8698d9e8-fd18-429c-9966-1e5715a0eae2/reports/tests/app/build/outputs/androidTest-results/connected/shrunkDebug/TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml`

Report SHA-256: `62851cef606ce72eeb8675db52a861425147e704044363c46db2fcd50fe1a9c8`. The XML contains the named test case; its containing suite has 22 tests, 0 failures, 0 errors, and 4 skips. The candidate suite index records 4 `VaultPasskeyWiringTest` cases, 0 failures/errors/skips, and the matching source/report hashes.

## Scope and limits

This is candidate-bound runtime evidence for clipboard DI binding resolution and module-order compatibility on one API 35 ATD `shrunkDebug` run. It corrects the statement that the candidate test only checks that a Koin object exists: this test resolves the clipboard service in all three graphs.

It does not exercise copy, sensitive clipboard metadata, ownership checks, scheduled clearing, replacement, process death, clipboard history, production signing/R8, or heap retention. Those remain separate lifecycle/security questions and must not be inferred from DI resolution. The finding that downstream lifecycle owners remain unassessed is still valid.

The original 347-row reviewer CSV and Pending disposition remain unchanged. This supplement requests a focused reassessment of `U-APP-CLIPBOARD-DI-001` only; it does not change the effective tally or close T168.
