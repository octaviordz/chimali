# Configured local writer fallback at the isolated app files directory — candidate 3b

## Candidate and build identity

- Frozen candidate commit/tree: 3b349c903db7fa495133d29e71d9ebc802980ef0 / ea09d615a0386bf9ac4aef64b3356173d00e0774.
- The production implementation sources named below match the candidate; no product source differences were present under app/src/main, core, or feature/fido2/src/androidMain.
- The test used a non-debuggable, R8-minified, resource-shrunk diagnosticRelease variant, development signed and isolated as com.chimali.diagnosticrelease. This is not a production-signed or shippable APK.
- No temporary keep rule was added for the exercised logger. The existing diagnostic rule preserves BaselineMeasurements for a separate probe.
- App and instrumentation APK hashes, source hashes, build configuration and device identities are in candidate-3b-t122-localwriter-filesdir-r8-api29-api35-20261125/build-and-device-facts.txt.

## Procedure and result

The isolated diagnosticRelease application started with the normal app logging configuration. The instrumentation test moved any existing logs directory to a backup inside that isolated package's files directory, placed a regular file at the actual filesDir/logs path, then emitted a synthetic CTAPHID_INIT diagnostic using Kermit. This forced the configured local writer to encounter an unavailable destination and take its System.err fallback. The test captured the fallback and checked that it contained the fixed local-log-unavailable message while excluding the synthetic marker, app files path and filesystem exception detail. It also checked process Logcat and found neither the marker nor the CTAPHID_INIT message. The test restored System.err and the prior logs directory in finally.

| Cohort | Result | Retained report |
| --- | --- | --- |
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed; 0 failures, errors or skips | candidate-3b-t122-localwriter-filesdir-r8-api29-api35-20261125/TEST-Mi-A2-API29.xml (SHA-256 49A7A3D71D415619E787A16B0A8989556D41350BD0B3DE593DCDFB56EFBCFCAE) |
| Android ATD AOSP emulator, Android 15/API 35 | 1/1 passed; 0 failures, errors or skips | candidate-3b-t122-localwriter-filesdir-r8-api29-api35-20261125/TEST-API35-AOSP-emulator.xml (SHA-256 410F58D1F669F1901139FC24CDDB76C9152C698DDAF3B2A80C296DC62E5C89FF) |

## Limits

This demonstrates the startup-configured writer's fallback when its ordinary filesDir/logs destination is a regular-file blocker, on these two diagnosticRelease cohorts. The evidence is limited to one synthetic CTAPHID_INIT diagnostic and the isolated, development-signed diagnosticRelease package. It does not establish exact production signing/R8 mapping, production package behavior, crash-file rotation, other direct sinks or emitters, real Bluetooth, physical API 35, other OEMs, or independent semantic acceptance. The first API 29 installation displayed Android Play Protect's send-for-check prompt. “Don't send” was selected; the APK was not uploaded, and the test passed. Both isolated app/test packages were absent after testing. T122 remains open.

## Supporting artifacts

- Probe source: candidate-3b-t122-localwriter-filesdir-r8-api29-api35-20261125/LocalWriterActualFilesDirFallbackDiagnosticReleaseT122ProbeTest.kt (SHA-256 852B66C7A018D978048A59B006EBDB2DB524261B4920E26A243B1267324F5FC1).
- Sanitized result excerpts: candidate-3b-t122-localwriter-filesdir-r8-api29-api35-20261125/sanitized-output-excerpts.txt (SHA-256 3F50277148E1AB67F481F0D3147687A68C897851722BB4E3D56432F076C7DB98).
- Build and device facts: candidate-3b-t122-localwriter-filesdir-r8-api29-api35-20261125/build-and-device-facts.txt (SHA-256 8ED19669802322938C0110EF0B4305469D6AB1F8A4BF9256F1BD9853D9C44B38).
