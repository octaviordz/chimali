# T161 Reviewer Finding Remediation — Working Tree Evidence

- Date: 2026-11-29
- Base commit remains `5148c8b581237b4484b272d2a0bcdb772b031875`. The worktree restores the 28 source/build paths changed between 5148 and later reviewed commit `e70363d947cf8245d59dd750fe6294daf93f0a21`. The blob crosswalk checks each worktree path against the e703 Git object; matches: 28/28, mismatches: 0.
- This is **worktree evidence**, not a frozen candidate: the repository still has staged and untracked docs/evidence changes, plus T159/T160 worktree changes. Do not treat these results as candidate-bound until the intended change set is frozen and the refreshed index/validation is tied to that commit/tree.

## Host regression

Command: `.\gradlew.bat :core:security:testAndroidHostTest :core:data:testDebugUnitTest :feature:fido2:testAndroidHostTest --no-daemon`

| Suite | Reports | Tests | Failures | Errors | Skipped |
|---|---:|---:|---:|---:|---:|| host-core-security | 13 | 75 | 0 | 0 | 0 |
| host-core-data | 9 | 56 | 0 | 0 | 0 |
| host-fido2 | 176 | 1373 | 0 | 0 | 0 |
| **Total** | **198** | **1504** | **0** | **0** | **0** |

## Diagnostic-release device regression

- Command: `.\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest '-PchimaliTestBuildType=diagnosticRelease' '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.DirectFidoPerformanceLogcatPrivacyTest' --no-daemon`
- Device: Xiaomi Mi A2, API 29 / Android 10.
- Result: `DirectFidoPerformanceLogcatPrivacyTest.diagnosticReleaseSuppressesDirectPerformanceLogcat` passed (1 test; 0 failures/errors/skips). The APK uses the development signing configuration and an isolated diagnosticRelease test seam; this is not production signing/R8 acceptance.
- Retained XML: `device-api29/TEST-Mi A2 - 10.xml`. Raw device Logcat was not copied into the evidence bundle.

The retained host XMLs, device XML and this crosswalk are pinned in `SHA256SUMS.txt`. This evidence addresses the reviewed Logcat, Bluetooth-permission and mnemonic-cleanup code changes at the worktree level. It does not complete T161, refresh T121–T123/T157–T160, or establish overall release readiness.
