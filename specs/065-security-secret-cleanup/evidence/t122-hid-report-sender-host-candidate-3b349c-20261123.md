# HidReportSender driver failure diagnostic — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/HidReportSender.kt`, SHA-256 `5cd0b00d1562499476aea397dc440d3e97d64b424dc82f53b24c03c43acc639b`.
- Exercised test source: `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/HidReportSenderTest.kt`, SHA-256 `c110548b4895f5cc03d433fc270dccc1fbb5d0db067a250327f2b178159325a9`.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.transport.HidReportSenderTest' --console=plain --no-daemon` (Windows; Gradle 9.6.0; JDK 25).
- Result: 3/3 passed. The source-specific driver exception test captured a nonempty diagnostic and omitted the synthetic platform exception detail/throwable while checking failure behavior.
- XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.data.transport.HidReportSenderTest.xml`, SHA-256 `77c04647a576040d5574a8641e04d877e5309be332cc820a763377758c8b7692`.
- Scope: host-only for HID driver send failure; physical HID and configured Android diagnostics destinations remain Unverified.
