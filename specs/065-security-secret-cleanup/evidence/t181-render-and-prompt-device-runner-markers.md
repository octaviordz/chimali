# Credential render and prompt runner markers

The original logs match their packet manifests. These excerpts retain the named test start and finish markers. Use the packet JUnit reports for outcomes.

## device-logcat.txt

Packet [manifest](t181-credential-render-followup-099d315-asus-api35-20261218/SHA256SUMS.txt). Original SHA-256 `7a84eccabf8e1640a4796525e3628108db5bbae7ef76a65c8ac99e73ed2d30b0`.

```text
TestRunner: started: credentialListRendersAndScrollsLargeDatasetOnDevice(com.chimali.fido2.presentation.management.CredentialListRenderBoundaryDeviceTest)
TestRunner: finished: credentialListRendersAndScrollsLargeDatasetOnDevice(com.chimali.fido2.presentation.management.CredentialListRenderBoundaryDeviceTest)
```

## biometric-test-logcat.txt

Packet [manifest](t181-prompt-identity-asus-api35-67d2e5a5-20261218/SHA256SUMS.txt). Original SHA-256 `6aa27dd2dc359b58aa7f8db7de724194bf939954d70355b62e8d6a3c487319bc`.

```text
TestRunner: started: promptReceivesCurrentIdentityAndCancelsWhenIdentityChangesOrComponentDisposes(com.chimali.fido2.presentation.ui.BiometricPromptComponentIdentityBoundaryDeviceTest)
TestRunner: finished: promptReceivesCurrentIdentityAndCancelsWhenIdentityChangesOrComponentDisposes(com.chimali.fido2.presentation.ui.BiometricPromptComponentIdentityBoundaryDeviceTest)
```

## registration-test-logcat.txt

Packet [manifest](t181-prompt-identity-asus-api35-67d2e5a5-20261218/SHA256SUMS.txt). Original SHA-256 `39de93c50142bfae452670793b2c84144adbbbb83788af6e4dd396214341d6c0`.

```text
TestRunner: started: delayedCallbackFromCancelledPromptKeepsReplacementPromptOwnedAndCarriesOldId(com.chimali.fido2.presentation.ui.RegistrationPromptSystemCallbackDeviceTest)
TestRunner: finished: delayedCallbackFromCancelledPromptKeepsReplacementPromptOwnedAndCarriesOldId(com.chimali.fido2.presentation.ui.RegistrationPromptSystemCallbackDeviceTest)
```
