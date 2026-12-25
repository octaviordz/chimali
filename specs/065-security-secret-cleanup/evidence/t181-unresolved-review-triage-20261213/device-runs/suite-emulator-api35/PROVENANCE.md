# Remaining device-suite run provenance — c90dcff6, API 35 emulator

Date: 2026-12-13. Candidate commit `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`,
tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`.

- Device: emulator AVD `sec065_candidate3b_aosp35`, Android 15 / API 35, x86_64
  userdebug (`sdk_slim_x86_64`); fingerprint in `device-fingerprint.txt`.
- Command:
  `ANDROID_SERIAL=emulator-5554 ./gradlew.bat :feature:fido2:connectedAndroidDeviceTest
   "-Pandroid.testInstrumentationRunnerArguments.class=<17 classes>"`
  (crypto x5, Fido2SettingsRepositoryTest, UserVerificationServiceDeviceTest,
  performance x3, presentation.ui x6, Fido2AuthNotificationPrivacyDeviceTest —
  full comma-separated list preserved in the session transcript; the five
  `util.performance` classes and BLE classes were run separately and are
  excluded here).
- Result XML: `TEST-remaining-classes-c90-api35.xml` — 55 cases, 55 pass,
  0 failures/errors/skips across 17 classes.
- Scope: assertions actually executed on the emulator only. Does not establish
  provider, OS/IME, production-variant (release/R8), physical-device, or heap
  behavior. Group-suite success does not prove every related owner path.
- Test APK: `feature/fido2/build/outputs/apk/androidTest/fido2-androidTest.apk`,
  SHA-256 `119250db0de2f46cf1a3f24d60e3b4b5d5cfbe3908e5431d66153023d4c7dde4`.
  Package auto-installed/uninstalled by the Gradle managed-device flow.
