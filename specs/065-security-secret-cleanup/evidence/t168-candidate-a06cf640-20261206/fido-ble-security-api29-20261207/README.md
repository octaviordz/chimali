# Candidate-bound FIDO BLE security device follow-up — `a06cf640`

This supplement adds the physical Mi A2/API 29 result for `FidoBleSecurityDeviceTest` from exact candidate test source. All four instrumentation cases passed. The same class was included in capture `4fb9a9c4` on API 35; its manifest records 4/4 passing there as well.

The tested cases inspect the GATT control point and notification descriptor MITM-encryption permissions, generic device-information values, successful local GATT service registration, and rejection of an unpaired control-point write before packet admission. The test uses a synthetic mocked device address for the rejection case. The GATT service registration test starts and stops a local server in a `finally` block.

This is Android `androidDeviceTest` evidence on two Android versions. It does not exercise a paired remote authenticator, a live BLE FIDO ceremony, a real pairing flow, production signing/R8, or iOS. The API 29 report, candidate/source/build bindings, test APK digest, and post-run package observations are in `fido-ble-security-evidence.json`. The APK remains in the local Gradle build output and is not committed. Run `python verify-fido-ble-security.py` to verify the report, source, candidate capture record, and local APK when present.
