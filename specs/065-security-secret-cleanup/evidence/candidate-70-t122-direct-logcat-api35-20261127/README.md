# Candidate 70 direct performance Logcat verification — API 35

- Candidate source freeze: commit `ab36d14710907a06f6dd96a4e8514ec91baf8601`
- Candidate tree: `8fc14cbf17576a4d18c2ceac18eae4a7e03f982c`
- Parent assessed candidate: `69f73b2e4f4b65f6f53f61f948cc3585588fa85e`
- Device: AOSP Android 15 / API 35 emulator `emulator-5554` (`sdk_slim_x86_64`)
- Synthetic inputs only; no credential or user clipboard data used.

## Candidate change

The diagnosticRelease test previously asserted that a debug-only direct Logcat line must be present. The source intentionally suppresses that path when `isDebug == false`, so the release test failed on its assertion instead of verifying the release branch. Candidate 70 now asserts that the target is non-debuggable, that `isDebug` is false, and that the bounded process Logcat segment contains no direct operation/timing or incomplete-disconnect record. Both variants continue to assert that raw, Base64, and hexadecimal synthetic packet markers are absent.

- Debug test source SHA-256: `908ED1CF86FEF7BC1D25BE268D7D55C124626CF60EF0F49112DFB030AA17B31F`
- Release test source SHA-256: `56A11542ACB7513B96F22C8BAA65877C135D8FB50B382B3417C3D7D153917D0E`

## Build and instrumentation

| Variant | Target APK SHA-256 | Test APK SHA-256 | Target debuggable | Result |
|---|---|---|---|---|
| diagnosticDebug | `0360EEBC2BB139613FE8A24C7F1882140032571652246BC60C2A214AA0E6BE75` | `97B9F29FE44C024C6F30AFAD2AE6AD3B579730047E7320A93C4F33392AACCEFB` | Yes | `OK (1 test)` |
| diagnosticRelease | `4410B1994C9E3FA12D1876461FC25CBF1A7BBDE47F910278DA825A771E72D298` | `837C367A0CE69832D6E7E68484E1FAEE4D98D09C12C45EB8BCC7E5CB65A99C96` | No | `OK (1 test)` |

Invocations used JDK 21 and D:-hosted Gradle cache:

```powershell
.\gradlew.bat -g D:\packages\gradle -PchimaliTestBuildType=diagnosticRelease --no-configuration-cache :app:assembleDiagnosticRelease :app:assembleDiagnosticReleaseAndroidTest
.\gradlew.bat -g D:\packages\gradle -PchimaliTestBuildType=diagnosticDebug --no-configuration-cache :app:assembleDiagnosticDebug :app:assembleDiagnosticDebugAndroidTest
adb -s emulator-5554 shell am instrument -w -e class com.chimali.security.DirectFidoPerformanceLogcatPrivacyTest com.chimali.diagnosticdebug.test/androidx.test.runner.AndroidJUnitRunner
adb -s emulator-5554 shell am instrument -w -e class com.chimali.security.DirectFidoPerformanceLogcatPrivacyTest com.chimali.diagnosticrelease.test/androidx.test.runner.AndroidJUnitRunner
```

Target and test packages were uninstalled after each run; both were confirmed absent. Instrumentation output is retained in the adjacent `.txt` files. Full build and host-test logs are retained alongside this report with their exact bytes for digesting.

| Retained log | SHA-256 |
|---|---|
| `diagnosticdebug-build.txt` | `EF72DA07F169314339DD734517747C020A0986563346DFAE76D3B0040420DACC` |
| `diagnosticdebug-instrumentation.txt` | `D5F69795D418B2064764CF91D50FA20AB0165A6FF83FD7AE6952DBCDF9478C2A` |
| `diagnosticrelease-build.txt` | `2066CDDF8C4D03BF084FE2DFCE78C104D0E62BB5DAAFDC4C4E2C9DFBC0187C20` |
| `diagnosticrelease-instrumentation.txt` | `0AA68FABFBB0E1615AA1C732BAA63385CA06D97512BC9E378F53E8863CB7595B` |
| `hosttest-log.txt` | `07126263F604C89133EE4C1666AD3A9C1D7C0B77BEA4802607C0D086B4A97185` |

## Limits

This is API 35 emulator evidence for these two direct performance-log branches only. It is development/test-instrumented evidence, not production signing or a production runtime destination audit. It does not establish physical-device, OEM, provider/native, exception-path, or other-emitter behavior. The emulator run supplements the earlier candidate-bound physical API 29/API 35 probes; candidate 70 is a new source candidate and still needs candidate-specific reviewer disposition and any required coverage refresh.
