# T168 modified-worktree FIDO process-restart validation

Date: 2026-12-01

This validation used the modified C: worktree at `C:\temp\chimali-sec065-candidate-device-31a7a33-20261201`, based on commit `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e` / tree `b0318380cb0466f59bf8ece7be91c73a81570a03`. It is supplementary worktree evidence, not a clean candidate capture or independent review. T168 remains open.

## Procedure and result

The dedicated `tools/run-hdk-app-process-restart-test.ps1` runner built and installed only the isolated `com.chimali.shrunk` (`shrunkDebug`) app package and its matching instrumentation package. It ran two phases on each device:

1. Register a synthetic ES256 P-256 credential through the app's production FIDO service, verify the attestation signature with a non-BC platform provider, and persist only the synthetic credential ID and prior process ID in the isolated app package's files directory.
2. Force-stop the app, verify its process is gone, launch the instrumentation in a fresh app process, recover the synthetic credential from the app's encrypted repository, create an assertion, verify the signature with a non-BC platform provider, and check the credential sign counter.

Observed result on both devices: phase 1 `OK (1 test)`, phase 2 `OK (1 test)`, and final runner message `Production app-process recovery passed with a synthetic P-256 credential.`

- Physical Xiaomi Mi A2, Android 10 / API 29, serial `2ac6876`: both phases passed.
- Android API 35 ATD emulator, serial `emulator-5554`: both phases passed.

The runner's `finally` block force-stopped and uninstalled only `com.chimali.shrunk` and `com.chimali.shrunk.test`. Post-run `pm path` checks returned no paths for either package on either device. It did not clear or uninstall the user's ordinary app package. The synthetic app-private fixture was removed with the disposable package uninstall.

## Artifact identity

SHA-256 values for the exact worktree inputs and assembled APKs used by the run:

| Artifact | SHA-256 |
| --- | --- |
| `app/build/outputs/apk/shrunkDebug/app-shrunkDebug.apk` | `9554E45DDC385007351F77A22B87D7E2D45FAB838236CFBD40308CB116E1E06C` |
| `app/build/outputs/apk/androidTest/shrunkDebug/app-shrunkDebug-androidTest.apk` | `3F96A4DC957DC294FBD539D7D781A1D8616FD72D08C0309864FB1F4556BB0B33` |
| `app/src/androidTest/kotlin/com/chimali/ProductionAppProcessRestartTest.kt` | `9C6E9FE72187E1D16D3388C00713E167200347B67EBBDF4DCBF6CCDCB420AA72` |
| `tools/run-hdk-app-process-restart-test.ps1` | `5BCB0CBE6F4537183404A2A0CF6DC0236074560EDEA7E5709C1869506C0F9A01` |
| `app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt` | `370F79FE621BAA207690B4E98166B01EBB49DA7BD4BF8E22396B9197C1659C2C` |
| `app/src/androidTest/kotlin/com/chimali/di/VaultPasskeyWiringTest.kt` | `E412691B0CA75B557877324EB7C050A103FEAD09565D37C29C1414090BE35E91` |

## Limits

- This is a `shrunkDebug` diagnostic configuration, not a production-signed release or production R8 validation.
- It validates synthetic P-256 registration, encrypted-repository recovery, and signing across app process death. It does not exercise `hmac-secret`, real relying-party traffic, biometric/user-presence policy, live Bluetooth HID, clipboard lifecycle, or candidate-wide behavior.
- No heap capture or provider/native/physical-erasure claim is made.
- The restart test source and runner match committed candidate `31a7a33`. However, the APKs were assembled in a worktree that also contained the two uncommitted app-test isolation edits recorded in `worktree-app-test-isolation-20261201/`; therefore this build/run is not an exact-candidate capture.
