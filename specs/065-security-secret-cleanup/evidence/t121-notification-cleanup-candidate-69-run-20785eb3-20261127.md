# T121 notification cleanup evidence — candidate 69f73b2

## Bound identities

- Candidate commit/tree: 69f73b2e4f4b65f6f53f61f948cc3585588fa85e / 6a28c41d99581b7d54fb8af2eae30d193f449793.
- Coverage run: 20785eb3-793b-419d-93ec-a8b9f065fda4; manifest SHA-256 $manifestHash.
- Source: eature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/service/Fido2AuthNotificationPrivacyDeviceTest.kt; candidate source SHA-256 $srcHash (matches the candidate-69 T121 inventory row).
- Test result: com.chimali.fido2.service.Fido2AuthNotificationPrivacyDeviceTest, 2 tests, 2 passed, 0 failures/errors/skips. The case cleanupRemovesSyntheticAuthenticationNotificationFromAndroidManager executed.
- Report XML: eports/tests/feature/fido2/build/outputs/androidTest-results/connected/androidMain/TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml; SHA-256 $xmlHash.
- Runtime: API 35 x86_64 AOSP Android test emulator mulator-5554.

## What the candidate-bound case establishes

The test confirms its synthetic notification is posted and observable through Android NotificationManager, invokes clearStaleAuthenticationRequestNotification(context), then waits for notification ID 1002 to disappear from ctiveNotifications. It also checks the synthetic RP marker is absent from the notification's public title/text. Because the case passed with zero skips, its notification permission/enabled preconditions were satisfied during this run. Its inally block cancels ID 1002 and deletes the synthetic channel.

This is a same-process API 35 emulator assertion of the helper's effect through NotificationManager. Despite the test's “fresh-process cleanup” assertion message, the case does not restart ChimaliApplication or kill/relaunch the app; it directly invokes the helper in the instrumentation process. It does not establish SystemUI/lock-screen display or retention, real process-death cleanup, physical/OEM behavior, or provider/native/heap release. T121 reviewer disposition remains pending.

## Candidate run references

The run bundle is local at $bundle. Its candidate, harness and device metadata are bound in manifest.json; the XML suite entry appears in the manifest as the Fido2AuthNotificationPrivacyDeviceTest suite. This report does not treat this one case as broad T121 closure.
