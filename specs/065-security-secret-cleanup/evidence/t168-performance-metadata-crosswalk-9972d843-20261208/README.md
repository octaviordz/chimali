# T168 candidate 9972 performance metadata crosswalk

This supplement attributes canonical-capture reports to two unresolved performance/evidence-model rows:

- `U-FIDO-MEASUREMENT-REPORT-JSON-OUTPUT-001` — `MeasurementReportJson.kt`, exercised by `SimulatedLatencyAssessmentTest.runDeclaredAssessment()`.
- `U-FIDO-SIMULATED-WORKLOAD-METADATA-001` — `SimulatedWorkload.kt`, exercised by `MeasurementReportTest` and `SimulatedWorkloadIntegrationTest`.

The candidate owner/test Git blobs and JUnit report hashes bind to candidate `9972d843a02d1f924519e8c8f5875feb67ea22d6` / tree `e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b` and canonical capture `e61b16ac-2fe0-45f9-8a40-47d6dd4c3166`. The previous d441834 response showed both rows as Unresolved with no mapped suite.

This is attribution only. The reports use synthetic performance fixtures and do not establish all metadata fields or output sinks, real-credential handling, a performance acceptance threshold, device-wide behavior, production R8/signing, heap/native/provider retention, or persistent-storage behavior. No reviewer disposition was modified.

Run `python verify-crosswalk.py` from this directory.
