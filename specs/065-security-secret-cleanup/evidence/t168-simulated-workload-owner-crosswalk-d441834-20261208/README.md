# T168 simulated workload metadata owner crosswalk

Date: 2026-12-08

## Finding

The d441834 reviewer response leaves `U-FIDO-SIMULATED-WORKLOAD-METADATA-001` unresolved with `matching_suite_count=0`. The exact candidate capture includes two host suites that directly construct and exercise `SimulatedWorkload`:

- `MeasurementReportTest` passed 12/12. Its `evidence records have no fields for secrets or real identity data` case inspects the evidence model field names, including `SimulatedWorkload`, against a forbidden-name list. Other cases use `SimulatedWorkload` to create reports and check report disposition and evidence handling.
- `SimulatedLatencyAssessmentTest` passed 1/1. `runDeclaredAssessment` constructs workload metadata from synthetic test configuration and limited host/runtime properties, creates a report and serializes it into a build output.

This is exact-candidate Android Host evidence, not a physical device run. It supports the narrow claim that these synthetic test cases construct/serialize the model and that the metadata model has no declared fields with the tested secret/identity names. It does not prove that all future metadata callers are non-sensitive, classify every serialized metadata value, establish cleanup/heap behavior, or prove production/R8 or hosted integration behavior. The reviewer may retain `Unresolved`, but should acknowledge these exact tests.

## Bindings

- Candidate commit/tree: `d44183459dc63d8c4cd18a3cccf344f592f0bcea` / `0b677241f27a84057192422cd27ea73495840807`
- Capture: `d2175280-e3fd-4a37-af7d-72d67084169b`
- Owner source: `feature/fido2/src/androidSharedTest/kotlin/com/chimali/fido2/performance/SimulatedWorkload.kt`, SHA-256 `39969734806980fcb53a9a12e8af61c0177d825b24f486365eba43026d01aed2`
- `MeasurementReportTest` source SHA-256: `e60f25770eac07d84ab246810853a902c75faadcf5657effcb0b9494559b9f83`
- `SimulatedLatencyAssessmentTest` source SHA-256: `ef92f3be61f080ef45c668f1036cd30dec1265c3489eea8c35a256aa22f07247`
- `MeasurementReportTest.xml` SHA-256: `ad02b33194f700b6b6f7b1445d68c4efc9fb9b7e39ad097a08a2577296a16381`
- `SimulatedLatencyAssessmentTest.xml` SHA-256: `e32187306bca13d5a05d8cb4a22592953a55b9e992373baebf78d5a517174ed8`

`verify-crosswalk.py` binds both source files and reports to the exact candidate tree, capture manifest, and sealed packet checksum index. It confirms the targeted tests and that the reviewer disposition remains unchanged; it does not assign a disposition.
