# T161 Full Host Regression — HEAD 5148c8b

- Date: 2026-11-29
- Exact tested revision: `5148c8b581237b4484b272d2a0bcdb772b031875` / tree `8a4c9e3e645aa5a5318e22175764cf9fda672a37`.
- Commands: `:core:security:testAndroidHostTest :core:data:testDebugUnitTest :feature:fido2:testAndroidHostTest --no-daemon` (unfiltered full module tasks).
- Result: **1,492 tests across 197 XML reports; 0 failures, 0 errors, 0 skipped**.

| Module/task | Reports | Tests | Failures | Errors | Skipped |
|---|---:|---:|---:|---:|---:|
| `:core:security:testAndroidHostTest` | 13 | 73 | 0 | 0 | 0 |
| `:core:data:testDebugUnitTest` | 9 | 50 | 0 | 0 | 0 |
| `:feature:fido2:testAndroidHostTest` | 175 | 1,369 | 0 | 0 | 0 |
| **Total** | **197** | **1,492** | **0** | **0** | **0** |

The original Gradle XML results are copied into `t161-full-host-regression-head-5148-20261129/` and individually pinned in `SHA256SUMS.txt`.

Limits: these are host/unit suites for three modules. They do not establish Android UI/device behavior, heap behavior, production signing/R8 behavior, live Bluetooth ceremony, T121/T122/T123 claims, or complete coverage of all 66 changed paths. Candidate-specific claim mapping and independent review remain pending.
