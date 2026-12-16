# T181 / T188 direct FIDO Logcat privacy review packet

## Review request

Independently assess the two candidate-bound diagnostic Logcat privacy checks below. Confirm the source and APK bindings, inspect the assertions and results, and provide a row-specific disposition with limitations and rationale. Do not treat this packet as production, release, hosted-integration, or overall T181/T188 acceptance.

## Candidate and build identity

- Candidate commit: `e743a14cced05a8b972a1dde0c333789e35841a7`
- Candidate tree: `6bd75d0e86b52b65f3ac5065d08e8872ba8e31ac`
- Branch: `codex/t189-consent-registration-fix`
- Capture date: 2026-12-16 (local workstation time, America/Mexico_City)
- Toolchain: Gradle 9.6.0, AGP 9.5.1, Kotlin 2.3.21, JDK 25.0.5.1 (Microsoft OpenJDK)
- Device: AOSP Android Test emulator `emulator-5554`, API 35, `x86_64`; full fingerprint is in `runs/device-facts.txt`.
- Runs were invoked directly with ADB server port 5039 using AndroidJUnitRunner. These are instrumentation results, not successful Gradle-connected test task results.

## Rows and observed evidence

| Review row | Variant and test | Result | Exact scope |
| --- | --- | --- | --- |
| `USAGE-U-APP-DIAG-DIRECT-SINK-DEBUG-001` | `diagnosticDebug`; `directPerformanceLogcatSinkEmitsOnlyFixedOperationAndTimingFields` | `OK (1 test)` | The test requires `operation=MakeCredential`, numeric `total_ns` and `user_ns`, and the fixed disconnect record. It checks that packet text, Base64 and hex encodings of the synthetic marker are absent from the bounded Logcat segments. |
| `USAGE-U-APP-DIAG-DIRECT-SINK-TEST-001` | `diagnosticRelease`; `diagnosticReleaseSuppressesDirectPerformanceLogcat` | `OK (1 test)` | The test requires a non-debuggable target and `isDebug == false`; it checks suppression of operation/timing and disconnect records, plus absence of synthetic marker encodings. |

See `runs/diagnosticDebug-instrumentation.txt` and `runs/diagnosticRelease-instrumentation.txt` for complete instrumentation transcripts. `runs/installed-apk-hashes.txt` records local APK digests, device-installed APK digests, and installed paths. The local and device digests match for all four target/test APKs.

## Source and artifact bindings

`source-bindings.csv` records SHA-256 digests for the two exact test sources, `app/build.gradle.kts`, and `BaselineMeasurements.kt`. Copies of those files are under `inputs/`. `runs/device-facts.txt` identifies the emulator. APKs are not embedded because the target APKs are large; their byte sizes and matching local/device SHA-256 values are recorded in `runs/installed-apk-hashes.txt`.

## Limits and outstanding issues

- Synthetic test data only; no credential ceremony or real authenticator traffic was used.
- One AOSP API 35 emulator only. No physical API 35 device, OEM device, API 29 device, iOS, Bluetooth peer, provider, OS, IME, heap-retention, or end-to-end app workflow claim is made.
- `diagnosticDebug` is debuggable and debug-signed.
- `diagnosticRelease` is a release-derived diagnostic variant signed with the local development/debug keystore and carries the diagnostic test-reachability ProGuard seam. It is not production signing or production R8 acceptance.
- Tests exercise `BaselineMeasurements` direct Android Log calls. They do not audit every application Logcat writer or establish hosted integration, release readiness, or task closure.
- A separate Gradle-connected attempt did not produce usable test results: its UTP worker could not resolve the emulator on the non-default ADB server port. It is excluded; the included results came from direct `adb shell am instrument` executions.
- T181 and T188 remain open pending their full criteria and eligible independent review of this packet and other open rows.

## Packet integrity

Verify `SHA256SUMS.txt` before relying on the packet. The reviewer should preserve this packet and return a response that names both row IDs, reviewer identity/independence, disposition, evidence inspected, rationale, limitations, and a SHA-256 manifest for the response artifacts.
