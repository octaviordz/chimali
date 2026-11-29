# T122 direct Logcat probe source applicability — candidate 70

- Prior probe candidate: `ab36d14710907a06f6dd96a4e8514ec91baf8601` / tree `8fc14cbf17576a4d18c2ceac18eae4a7e03f982c`.
- Current coverage candidate: `483be102fa7dce7b465eba5e6dda899ba85747d8` / tree `2bc217a7b7df7567d3adc0b6a9ceae858193d408`.
- Retained runtime probe: `evidence/candidate-70-t122-direct-logcat-api35-20261127/README.md`.
- Comparison: `git diff --name-only ab36d14710907a06f6dd96a4e8514ec91baf8601..483be102fa7dce7b465eba5e6dda899ba85747d8 -- app core feature` returned no paths. The changed candidate paths are coverage policy/fixtures and evidence/documentation; `app/build.gradle.kts`, the version catalog, and the coverage Gradle init script are unchanged.

## Relevant source identities

| Path | SHA-256 at candidate `483be102` |
|---|---|
| `app/src/androidTestDiagnosticDebug/kotlin/com/chimali/security/DirectFidoPerformanceLogcatPrivacyTest.kt` | `908ED1CF86FEF7BC1D25BE268D7D55C124626CF60EF0F49112DFB030AA17B31F` |
| `app/src/androidTestDiagnosticRelease/kotlin/com/chimali/security/DirectFidoPerformanceLogcatPrivacyTest.kt` | `56A11542ACB7513B96F22C8BAA65877C135D8FB50B382B3417C3D7D153917D0E` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt` | `9F56C17A105A83799F559909B90248981D87CC47A625A923343B1DD0F081F840` |
| `app/build.gradle.kts` | `D037873CF66DE271C0BE536A87BA7ACD43B3D6622AA4BD9D4DFD82CFBD35155A` |
| `gradle/libs.versions.toml` | `8FB9B7CD0180476BE459A30FD7E8F8DE401ACD098E04A72560BA031FB472B22C` |

## Disposition and limits

The source and app-build configuration identity supports carrying forward the prior candidate-70 direct Logcat test's applicability to these source paths. The retained API 35 debug and non-debuggable diagnosticRelease runs observed the fixed timing records in debug, suppression in release, and absence of raw, Base64, and hexadecimal synthetic packet markers.

This is source/configuration equivalence evidence, not a fresh APK build or instrumentation run bound to commit `483be102`. It applies only to the `BaselineMeasurements` direct Logcat path on the API 35 emulator. Configured Kermit writers, crash-file rotation/fallback, other emitters and exception paths, physical/OEM behavior, production signing, and reviewer disposition remain open under T122.
