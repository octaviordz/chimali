# T123 accepted-target FIDO suite on Mi A2/API 29 — 2026-11-26

## Scope

- Accepted target: 99b2dd619625be9ac84f52e2fc976e83ea6dc6d8 / tree 3c07fb33511b3d71fabe02d8212b712c4900c499.
- Worktree: C:\w\sec065-t123-baseline; clean HEAD confirmed before the run.
- Physical device: Mi A2 (2ac6876), API 29; ANDROID_SERIAL=2ac6876 constrained the run to this device.
- Command: ./gradlew.bat :feature:fido2:connectedAndroidDeviceTest --no-daemon.
- Runtime: Gradle 9.6.0, JDK 21.0.10; Gradle user home and temporary files on C:.

## Result

The task failed after 5m53s. Its retained JUnit report has 92 cases: 33 failures, 0 errors, 7 skipped. Failures comprise 29 Compose integration/UI cases, one BLE FIDO-service discovery case (0 nearby results within 12 seconds), one credential-list assertion, one notification-cleanup assertion, and one lower-overhead control-exploration assertion. The Compose failures report ComponentActivity ... has already set content during test cleanup.

No coverage capture or canonical counters were produced by this focused retry. It cannot serve as an accepted baseline. The API 29 physical run therefore confirms the accepted-target test failure is not limited to the API 35 emulator; target and policy were unchanged.

## Artifact

- JUnit XML: TEST-Mi-A2-API29.xml (SHA-256 $hash).
- The prior API 35 accepted-target capture remains separately documented in 	123-baseline-coverage-run-796a2349-20261126.md.
