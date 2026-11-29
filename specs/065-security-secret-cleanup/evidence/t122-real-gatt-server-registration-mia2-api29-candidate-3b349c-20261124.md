# T122 real Android GATT server service registration — Mi A2/API 29 — 2026-11-24

## Candidate and source identity

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Before the run, `app`, `core`, and `feature` matched the frozen candidate; no product-source changes were present.
- Test source: `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleSecurityDeviceTest.kt`, SHA-256 `B1F57A1827DEB7D5C9232DA61310F84BAFA8DA854DACA8BED26F7A44AB4F1652`.
- `androidGattHostRegistersBothServicesBeforeReportingReady()` starts the production Android GATT host, waits for required service-registration callbacks, asserts success, and stops the host in `finally`.

## Run and result

- Device: physical Xiaomi Mi A2, Android 10/API 29; build fingerprint `xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys`; Bluetooth setting was enabled.
- Invocation: `ANDROID_SERIAL=2ac6876 .\gradlew.bat :feature:fido2:connectedAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.transport.FidoBleSecurityDeviceTest`.
- Gradle completed successfully. The XML reports 4 tests, 0 failures, 0 errors, 0 skipped; the named real-stack registration method passed. This class-scoped run includes three other methods from the same device-test class.
- Instrumentation APK SHA-256: `87D906323A7D297C09113B827C78D9B46D6EB433442917D89F7644FB6D581DB4`.
- Retained result: `candidate-3b-t122-real-gatt-server-api29-mia2-20261124/api29-mia2-test-results.xml`, SHA-256 `90FC066C43651370E55DA9C7B4FFDEC6A04A21C0167C01E07369350E8EEEA388`.

## Scope and limits

This is positive-path evidence that the frozen host opens Android's GATT server and receives successful service-registration completion on the physical Mi A2/API 29 stack. Alongside the separate ASUS/API 35 run, it adds two physical Android cohorts. Neither test asserts diagnostic output, uses a remote peer or conducts an over-the-air exchange, nor exercises real-stack error, notification or cleanup branches. Release routing, fallback/rotation and other API/OEM cohorts remain open; T122 remains open.
