# T168 Clipboard DI Binding API 35 Worktree Run

## Result

The test `VaultPasskeyWiringTest#productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder` passed **1/1** on API 35 ATD emulator `emulator-5554`. In each of two Koin module orders, it resolves `ClipboardManagerService` and asserts the resolved object is `AndroidClipboardManagerService`.

This directly contradicts the candidate review rationale that the test “never resolves the clipboard service.” Candidate `15473c6` already contains this test and its assertion. The invoked method body SHA-256 is identical in the candidate and current test source: `E491ECE00BF74A8F09D9569FBB99ABC7935182CDAE22D950E2A7383C46F4EF64`. The production app source, `core/common` clipboard implementation, and their Gradle build files also match candidate `15473c6`.

## Run identity and limits

The test was launched from a modified worktree built with `:app:assembleShrunkDebug :app:assembleShrunkDebugAndroidTest -PchimaliTestBuildType=shrunkDebug --no-configuration-cache`. The worktree contains an unrelated additional vault deletion test in the same instrumentation file, so this is not a clean-checkout candidate run. The invoked method and production implementation inputs are candidate-identical. `shrunkDebug` is debuggable; AGP disables its R8 optimization and obfuscation.

The test verifies DI resolution and concrete platform binding only. It does not call copy/clear, inspect clipboard contents, assert `EXTRA_IS_SENSITIVE`, or exercise delayed cleanup, ownership replacement, interruption, process death, or other runtime outcomes. Therefore it supports only the clipboard DI binding owner, `U-APP-CLIPBOARD-DI-001`; it does not close broader clipboard lifecycle or release claims.

| Artifact | SHA-256 |
|---|---|
| Candidate test method body (normalized source block) | `E491ECE00BF74A8F09D9569FBB99ABC7935182CDAE22D950E2A7383C46F4EF64` |
| `VaultPasskeyWiringTest.kt` at run | `4B2BDFC729DBE6CAE2D64E4BA85CC788F385A68B4FA8C50E00EC83665D01FB7B` |
| `app-shrunkDebug.apk` | `AF13159145B9A98CB71EB00F7481347D3898D447DEA1010924BA3C180FFC7ABC` |
| `app-shrunkDebug-androidTest.apk` | `6262C4FD1DEA1A664FB0E4FA1E2E30FD2006CACE385AE0428FE6C3130129B9EB` |
| Focused instrumentation output | `3AEFEA06D70C58FD519E8BCF8D9BC058610867D79ACAC821B67D5E194FB76B29` |

Captured output is `modified-worktree-test/VaultPasskeyWiringTest-clipboard-binding-API35-20261201.txt`. The audit APKs were uninstalled after the run. This report supplies evidence for a later independent review; it does not change the original **Do not approve** disposition. T168 remains open.
