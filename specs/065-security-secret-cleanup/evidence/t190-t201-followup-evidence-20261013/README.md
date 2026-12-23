# T190–T201 follow-up evidence — c90dcff6

New evidence produced for the 12 reviewer-Unresolved rows after T186. All runs at commit `c90dcff66996510ae0f74a2b2fbf94654fe0fc55` / tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2` plus uncommitted test-only additions (new test sources listed per run; no production source modified).

> Dispositions unchanged until independent re-review. This directory is supplemental; `t181-tracking-r2.csv` is not edited in place.

## host-runs/ — `:feature:fido2:testAndroidHostTest` (JVM host)

| Test | Result | Row | Artifact |
|---|---|---|---|
| `UserVerificationTypesOwnershipTest` (7 tests) | 7/7 pass | `USAGE-U-FIDO-UV-TYPES-OWNER-001` (T201) | `TEST-com.chimali.fido2.domain.service.UserVerificationTypesOwnershipTest.xml` + source copy |
| `SimulatedAssessmentFixtureDisposeOwnershipTest` (1 test) | 1/1 pass | `USAGE-U-FIDO-SIMULATED-ASSESSMENT-CREDENTIAL-OWNER-001` (T200) | `TEST-...DisposeOwnershipTest.xml` + source copy |

Details:
- UV types: direct contract assertions on `UserVerificationAvailability`, `BiometricEnrollmentStatus`, `PinConfiguration`, `BiometricType.fromString`, enum surfaces — the named types now have direct ownership assertions.
- Fixture dispose: registration populates `currentSummary.storedPublicKeyEncoding`, `relyingPartyCredential.credentialId`, `generatedKeyBytes` (all verified non-zero via reflection before dispose); `dispose()` zeroes all three buffers (verified all-zero, same lengths after). Credential-owner cleanup is now directly asserted, not inferred from report counts.

## Device run — API 35 emulator (`emulator-5554`, `sec065_candidate3b_aosp35`)

Test APK `fido2-androidTest.apk` SHA-256 `272af5231a25c398d63475d56d729f2b2d89f4548ae4ef3365c0ac81186997ee` (rebuilt after adding `LookupTraceSinkPrivacyDeviceTest`; prior sealed APK was `119250db…`).

| Test | Result | Row | Artifacts |
|---|---|---|---|
| `LookupTraceSinkPrivacyDeviceTest.lookupSectionEmitsSinkEventsWithCorrelationFieldsOnly` | OK (1 test) | `USAGE-U-FIDO-LOOKUP-TRACE-SINK-001` (T199) | `instrument-lookup-trace-sink-privacy.txt`, `logcat-chimaliT062-sink-privacy.txt` |

Details:
- Drives the real path: `PerformanceTrace.section("Fido2.Registration.SettingsLookup")` under `Fido2OperationTraceContext` with Perfetto `atrace_apps` active (config `device-runs/perf-emulator-api35/perfetto-atrace.cfg` semantics; trace `sink-privacy.pftrace` on device).
- Captured logcat tag `ChimaliT062`: 20 sink events across two instrument runs; every line contains only `event`, `process_session`, `operation_cookie`, `lookup_trace_cookie`, `segment_cookie`, `thread_id`, `paired`, `outcome`, `valid`, `complete`, `accepted` fields — **zero whitelist violations**; no RP ID, credential ID, user handle, or other sensitive marker appears.
- Scope limit: covers the sink's logcat emission for the lookup-trace path only; does not cover other log sinks or release/R8 builds.
