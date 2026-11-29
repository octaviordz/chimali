# T122 row 56: remove the unused legacy Bluetooth HID authenticator

**Evidence state:** dirty working-tree follow-up based on repository commit `3b349c903db7fa495133d29e71d9ebc802980ef0`. This is not a frozen candidate and does not record independent acceptance.

## Owner disposition

The product owner chose to remove the legacy `BluetoothHidAuthenticator` path because the active HID implementation is in `:feature:fido2`, source search found no production callers for the legacy binding, and R8 had already removed the implementation bodies in release. The owner accepted the narrow risk that deleting its constructor-time proxy acquisition also removes that startup side effect.

The change deletes `BluetoothHidAuthenticator.kt`, `BluetoothHidAuthenticatorImpl.kt`, `BluetoothModule.kt`, and `BluetoothHidAuthenticatorImplTest.kt`; removes `bluetoothModule` from `ChimaliApplication` and `VaultPasskeyWiringTest`; and removes the obsolete class/module ownership from `CLS-FIDO-004`. The `:core:bluetooth` Gradle project and `BluetoothHidConstants.kt` remain in place; source search found no consumers for the constants, and removing the project itself was outside the requested scope.

## Verification

- Source search across `app/src/main`, `app/src/androidTest`, `core`, and `feature` found no remaining references to `bluetoothModule`, `BluetoothHidAuthenticator`, or `BluetoothHidAuthenticatorImpl`.
- `:app:connectedShrunkDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.di.VaultPasskeyWiringTest` passed on the Android 15 AVD: 3 tests, 0 failures, 0 errors, 0 skipped.
- App graph source SHA-256: `A84919B46FCD152DD2F7ED12E2391F51C25EC505AD93D6D39DD563D309612B4C`.
- Wiring test source SHA-256: `5B268800449E4DDEE277651594BF437248CE345FB08675C14BDE7FA34EBE114A`.
- JUnit report: `app/build/outputs/androidTest-results/connected/shrunkDebug/TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml`, SHA-256 `7DBF9A97AE688C6654D09F48464DF487468F890FFFE03E3F54E2A1C27186C5EE`.

This instrumentation proves the tested app graph and qualified service wiring remain valid after the binding removal. It does not establish physical HID behavior, production signing/destinations, or independent T122 row review. T122 remains open until its remaining destination/emitter coverage and candidate-bound review gates are resolved.
