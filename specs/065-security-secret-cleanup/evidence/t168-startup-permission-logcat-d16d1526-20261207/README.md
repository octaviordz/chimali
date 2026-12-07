# T168 startup permission Logcat supplement — candidate d16d1526

This author-prepared supplement records the exact-candidate `diagnosticRelease` instrumentation run for the fixed startup-permission warning. It does not alter the sealed candidate packet, its reviewer response, or any reviewer disposition.

## Candidate and build binding

- Candidate commit: `d16d1526bbbabce5454528f84f1b8f0891486e53`
- Candidate tree: `da06f9a54bc4324f91f1e1b666e79377bb2d4c39`
- Capture run: `3d40a43e-33b4-43fd-9bf4-a2c959488763`
- Trusted harness: `72d7c2a363a380a006cbf4a086602cdb9892bfe6`
- Variant: `diagnosticRelease` (R8 enabled, non-debuggable, `devRelease` signed; diagnostic-only, not production signing or production R8)
- Execution checkout: `6205b6a22285b95c0d10db9459220765e525ba44`. The app source/build files used here are byte-identical to candidate `d16d1526`; the checkout difference is documentation/evidence only.
- Command: `gradlew.bat -PchimaliTestBuildType=diagnosticRelease --project-prop android.testInstrumentationRunnerArguments.class=com.chimali.security.MainActivityPermissionDiagnosticInstrumentedTest :app:connectedDiagnosticReleaseAndroidTest --console=plain`

## Result

`MainActivityPermissionDiagnosticInstrumentedTest.deniedPermissionWarningOmitsSyntheticKeyFromLogcat` passed on both connected devices:

| Device | API | Result | JUnit report SHA-256 |
| --- | ---: | --- | --- |
| Xiaomi Mi A2 (`2ac6876`) | 29 | 1 passed; 0 failures, errors, skips | `fa224812930cf122545cb94046bd943cec6d86132fdee003e82031571e53743e` |
| AOSP ATD (`emulator-5554`) | 35 | 1 passed; 0 failures, errors, skips | `cc39c654c9c1088fe6ebe7bf9983d3893934b4826fa31c6e3e1fdf7fa99b4988` |

The test injected a synthetic denied-permission key, invoked `logDeniedStartupPermissions`, and inspected a bounded segment of the test process's Logcat. It found the fixed warning and did not find the synthetic key. The raw Logcat transcript and synthetic key are not retained.

## Exact source and build fingerprints

| Artifact | SHA-256 | Bytes |
| --- | --- | ---: |
| `app/src/androidTest/kotlin/com/chimali/security/MainActivityPermissionDiagnosticInstrumentedTest.kt` | `624845a7c5933183aeb142d14662864a4928e63792f520f479463b584a3f95f9` | 2,303 |
| `app/src/main/kotlin/com/chimali/MainActivity.kt` | `62059b98d1b86964d582004252c348fae220f7e60dca742e5296e8241a05ac9e` | 4,059 |
| `app/build.gradle.kts` | `6f3bce714cf95bb8e4b34e9b7596ff8713c2ee1a326148e835127c4aedd984c8` | 11,733 |
| `app/proguard-rules.pro` | `344c8faa9b8dd40b8b714341434e2e2e3b0c1a313e5873b10be14159057ca766` | 4,705 |
| `app/proguard-rules-diagnostic-probe.pro` | `a9c65913a980f263ceb835da89563402c0ddba85675bcbdc5a2c660d171d2721` | 266 |
| diagnostic target APK | `f293359908451017cf7c57eba953e7eb3a917066885a37fa49cf2d10bf8843d6` | 62,925,168 |
| diagnostic instrumentation APK | `25bd3a969e9433c3054da337da4b02d1be129ba1fe5fdd42ae73be3db924624a` | 3,169,804 |
| R8 mapping | `7251dbe4f62d17ad3cf78f4644e5e8b175701f1ed8c070f80193b9a08bf4905e` | 237,352,264 |
| R8 configuration | `999c6f33083a7b2ee659c16e0ba3310459a37786d23893eb506bc6b3bbae6b4a` | 104,928 |
| R8 usage | `5134af6abad1188d89fccfd4061da2657f90b5ecfb3ca1805ef20dbdd1daa257` | 4,764,530 |

The retained R8 mapping lists `com.chimali.MainActivityKt.logDeniedStartupPermissions(...)` under its unchanged method name. The source rule explicitly keeps that method in the diagnostic release. The R8 usage output lists `MAIN_ACTIVITY_TAG` as removed after inlining, not the warning method. A short excerpt is retained in `r8-retention-excerpt.txt`; its source mapping/configuration/usage fingerprints above identify the full local outputs.

APK and R8 outputs are fingerprinted, not copied into this evidence folder. The test target package and its instrumentation package were absent on both devices after Gradle completed.

## Scope and limitations

- Supports a direct Logcat sink assertion for a synthetic denied-permission map in a non-debuggable, R8-enabled diagnostic variant on one API 29 device and one API 35 emulator.
- The test calls the warning helper directly; it does not launch `MainActivity`, drive Android's permission-result callback, or demonstrate startup ordering.
- `diagnosticRelease` uses `devRelease` signing and a diagnostic R8 seam. This is not evidence of production signing, production R8, hosted integration, or broader OEM behavior.
- The original candidate review response is unchanged. No reviewer disposition is assigned by this supplement. Request reviewer reassessment before changing any row, including `U-APP-STARTUP-PERMISSION-LOG-001`, `U-APP-STARTUP-PERMISSION-LOG-INSTRUMENTED-TEST-001`, or `U-APP-PROGUARD-STARTUP-LOG-047-001`.
- T168 remains open.
