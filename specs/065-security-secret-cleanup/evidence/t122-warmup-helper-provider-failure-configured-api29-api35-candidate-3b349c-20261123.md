# T122 WarmUpHelper provider failure — 2026-11-23

- Candidate product revision: `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/WarmUpHelper.kt`, SHA-256 `85c179208b56b2b8986359970247af24836a76c506145a4ffdad956ec351221c`; unchanged from the frozen candidate.
- Probe source: `candidate-3b-t122-warmup-failure-api29-api35-20261123/probe-source.kt`, SHA-256 `79283DC80429D84863D1E47C8507415AC1036C68E26F66A5F420E6DA269F9E05`; temporary instrumentation only, not product code.
- Test identity: unique isolated application ID `com.chimali.t122warmupfailure20261123`.
- Procedure: initialize FIDO2 so the configured private/Logcat writers are active and normal Bouncy Castle warm-up has completed. In the app process, replace the bundled BC provider's `KeyPairGenerator.EC` service map entry with a synthetic missing implementation class. First assert direct JCA lookup raises `NoSuchAlgorithmException` (a `GeneralSecurityException`), then invoke `WarmUpHelper.warmUpBouncyCastle()`. Restore the original service entry in `finally`.
- Results: 1/1 passed on physical Xiaomi Mi A2 / Android 10 / API 29 and AOSP Android Test Device emulator / Android 15 / API 35. Both tests assert exactly one fixed “BouncyCastle warm-up FAILED (non-fatal)” operation-failure warning reaches the configured private writer and process-filtered Logcat; the synthetic provider/exception marker is absent from both.
- Cleanup: provider service is restored in `finally`; the isolated test application is removed by Gradle after each cohort. No product source changed.
- Limit: synthetic JCA provider implementation lookup failure only; this does not establish unrelated crypto provider exceptions, release mapping/signing, rotation/fallback, or other OEM behavior. Overall T122 remains open.
- Android device-test APK SHA-256: `82E18D06F0641CD0BF9BDF2C278BF586BA73B4A56B0986ECB190EB019D2BA01E`.

See retained JUnit XML, probe source, summaries and device facts in `evidence/candidate-3b-t122-warmup-failure-api29-api35-20261123/`.

