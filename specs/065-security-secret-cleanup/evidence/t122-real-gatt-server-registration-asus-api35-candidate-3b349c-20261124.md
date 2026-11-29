# T122 real Android GATT server service registration — ASUS/API 35 — 2026-11-24

## Candidate and source identity

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Before the run, `app`, `core`, and `feature` matched the frozen candidate; no product-source changes were present.
- Test source: `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleSecurityDeviceTest.kt`, SHA-256 `B1F57A1827DEB7D5C9232DA61310F84BAFA8DA854DACA8BED26F7A44AB4F1652`.
- The test method `androidGattHostRegistersBothServicesBeforeReportingReady()` calls `AndroidFidoBleGattServerHost.start()`, asserts success after required GATT services register, and calls `stop()` in `finally`. On API 35 it grants the test app `BLUETOOTH_CONNECT` through UI automation.

## Run and result

- Device: physical ASUS AI2302, Android 15/API 35; build fingerprint `asus/WW_AI2302/ASUS_AI2302:15/AQ3A.240812.002/35.0604.0404.165:user/release-keys`; Bluetooth setting was enabled.
- Invocation: `ANDROID_SERIAL=R7AIB7002901AZ3 .\gradlew.bat :feature:fido2:connectedAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.transport.FidoBleSecurityDeviceTest -Pandroid.testInstrumentationRunnerArguments.method=androidGattHostRegistersBothServicesBeforeReportingReady`.
- Gradle completed successfully. The resulting XML reports 4 tests, 0 failures, 0 errors, 0 skipped; `androidGattHostRegistersBothServicesBeforeReportingReady` passed. Although a method filter was supplied, Gradle executed the four methods in the selected class; this report does not claim the other three were excluded.
- Instrumentation APK SHA-256: `87D906323A7D297C09113B827C78D9B46D6EB433442917D89F7644FB6D581DB4`.
- Retained result: `candidate-3b-t122-real-gatt-server-api35-asus-20261124/api35-asus-test-results.xml`, SHA-256 `45D938C009BA1A7C347BD9C38756865E25AC1D4146CA822E845147EF5206C4FF`.

## Scope and limits

This supplies positive-path evidence that the frozen host can open Android's GATT server and receive successful service-registration completion on this ASUS/API 35 stack. It complements the mocked failure-branch probes. It does not assert or capture diagnostic output destinations, exercise a remote peer or over-the-air exchange, test failure/notification/cleanup callbacks on the real stack, establish release routing or fallback/rotation, or represent other OEM/API cohorts. It closes only the real-stack service-registration success gap for this device; T122 remains open.
