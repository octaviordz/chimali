# Candidate-bound direct FIDO Logcat follow-up â€” a06cf640

This supplement covers the direct `BaselineMeasurements` Android Log sink rows for exact candidate `a06cf6400fae57c991cbf2a4be97ded66fce269f`. Each diagnostic variant ran the relevant synthetic-marker instrumentation test on physical Xiaomi Mi A2/API 29 and API 35 AOSP ATD.

- `diagnosticDebug`: 1/1 passed on each device; expected fixed operation/timing fields are present while raw, base64 and hex synthetic packet markers are absent.
- `diagnosticRelease`: 1/1 passed on each device; direct performance and incomplete-disconnect Logcat records are suppressed.
- `MainActivityPermissionDiagnosticInstrumentedTest` on `diagnosticDebug`: 1/1 passed on each device; the fixed startup warning appears while the synthetic permission name does not. The variant is devRelease-signed and uses diagnostic-only R8 keep rules, not production signing or an unmodified production R8 configuration.

JUnit XMLs are retained without raw Logcat. The test itself inspected process-scoped Logcat and asserted marker absence/presence as appropriate. The verifier binds each report to the candidate source hashes, checks its one-test pass result, verifies APK digests against local build outputs when present, and verifies absence of the four isolated diagnostic packages on both devices. Raw Logcat is excluded because it includes generated synthetic marker strings.

Run `python verify-diagnostic-evidence.py` from this directory. These tests support the direct performance sink in the two diagnostic variants and the synthetic startup-warning helper in diagnosticDebug; other logging destinations, startup/fallback paths, production signing/R8 and T168 closure remain outside scope.
