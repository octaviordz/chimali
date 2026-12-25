# BLE device-test run provenance — c90dcff6, API 35 emulator

Date: 2026-12-13. Candidate commit `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`,
tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`.

- Device: emulator AVD `sec065_candidate3b_aosp35`, Android 15 / API 35, x86_64
  userdebug (`sdk_slim_x86_64`); fingerprint in `device-fingerprint.txt`.
- Command:
  `ANDROID_SERIAL=emulator-5554 ./gradlew.bat :feature:fido2:connectedAndroidDeviceTest
   "-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.transport.FidoBleAdvertiserDiscoveryDeviceTest,com.chimali.fido2.data.transport.FidoBleSecurityDeviceTest,com.chimali.fido2.data.transport.NordicBleLegacyAdvertisingDeviceTest,com.chimali.fido2.data.transport.BluetoothHidTransportDisconnectDeviceTest,com.chimali.fido2.service.FidoBleLifecycleDeviceTest"`
- Result XML: `TEST-ble-classes-c90-api35.xml` — 11 cases, 8 pass, 3 fail.
- Failures are emulator BLE hardware absence (recorded verbatim in the XML):
  `FidoBleAdvertiserDiscoveryDeviceTest.activeAuthenticatorAdvertisesTheFidoServiceUuid`
  — "Bluetooth LE scanner is unavailable";
  `FidoBleSecurityDeviceTest.androidGattHostRegistersBothServicesBeforeReportingReady`
  — "Android did not provide a Bluetooth GATT server";
  `NordicBleLegacyAdvertisingDeviceTest.connectableLegacyAdvertisingStartsOnApi28Plus`
  — advertiser start NPE. Environment preconditions; not treated as passes or as
  confirmed product defects.
- Test APK: `feature/fido2/build/outputs/apk/androidTest/fido2-androidTest.apk`,
  SHA-256 `119250db0de2f46cf1a3f24d60e3b4b5d5cfbe3908e5431d66153023d4c7dde4`
  (self-instrumenting `com.chimali.fido2.test`, targetSdk 37). Package was
  auto-installed/uninstalled by the Gradle managed-device flow.
- The passing `BluetoothHidTransportDisconnectDeviceTest` case exercises the
  disconnect path on the emulator only; it does not establish physical BLE/HID
  peer interoperability.
