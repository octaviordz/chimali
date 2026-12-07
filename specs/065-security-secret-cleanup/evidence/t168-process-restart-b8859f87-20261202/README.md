# Candidate process-restart instrumentation — `b8859f87`

Date: 2026-12-02

## Candidate and build identities

- Candidate commit/tree: `b8859f87c101eb07edc8a6412166fadab1ec0e35` / `21a4afea277fba8833bb51625c66d135eed7beea`.
- Production target APK (`shrunkDebug`) SHA-256: `ea409f3d04704fa9f9cfb669aa55b1141a9851d1aa2d3f5f56653fd8db634ed0`.
- Instrumentation APK SHA-256: `94a6673e7a1a1eda81b1c3f745070be588c166752559d39db69169a0d8fe19dc`.
- Candidate test source `app/src/androidTest/kotlin/com/chimali/ProductionAppProcessRestartTest.kt` SHA-256: `9c6e9fe72187e1d16d3388c00713e167200347b67ebbdf4dcbf6ccdcb420aa72`.
- Candidate runner `tools/run-hdk-app-process-restart-test.ps1` SHA-256: `5bcb0cbe6f4537183404a2a0cf6dc0236074560edea7e5709c1869506c0f9a01`.
- Build task succeeded: `:app:assembleShrunkDebug :app:assembleShrunkDebugAndroidTest`.

## Execution and results

The exact-candidate runner installed only `com.chimali.shrunk` and `com.chimali.shrunk.test`, ran both phases with a generated synthetic P-256 credential, force-stopped the target between phases, then uninstalled both packages in `finally`.

- Physical Xiaomi Mi A2, Android 10/API 29, serial `2ac6876`: registration phase `OK (1 test)`; fresh-process recovery and assertion-signing phase `OK (1 test)`; runner completed successfully.
- Android 15/API 35 ATD x86_64 emulator, serial `emulator-5554`: registration phase `OK (1 test)`; fresh-process recovery and assertion-signing phase `OK (1 test)`; runner completed successfully.
- Post-run checks on both devices found neither disposable package installed and no `com.chimali.shrunk` target process.

The two console transcripts are retained in this folder. The runner uses a fresh internal UUID per invocation but does not print that UUID; the transcript plus device serial, exact candidate identity and APK/source hashes bind each retained run. Direct `am instrument` output is used; this runner does not emit a Gradle JUnit XML report.

## Limits

`shrunkDebug` is debuggable. AGP disables code optimization and obfuscation for debuggable builds, and the APK uses development signing. These runs demonstrate the synthetic process-restart test path for this exact candidate on one physical API 29 Xiaomi and one API 35 ATD emulator. They do not demonstrate production R8/signing, other OEMs, live FIDO HID/CTAP2, real credentials, complete heap/provider/native erasure, or cleanup if the test runner itself is forcibly interrupted. Reviewer row `U-APP-PROCESS-RESTART-TEST-001` remains subject to independent reassessment; no original CSV disposition or overall Pending status is changed.