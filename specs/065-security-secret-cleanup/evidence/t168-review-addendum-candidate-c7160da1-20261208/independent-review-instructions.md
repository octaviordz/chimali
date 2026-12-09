# Independent review instructions — c7160da1

Review this exact candidate only: `c7160da1d692542e2e938230d7eca1f520a34d5e`, tree `4953a9ce1ce976719b2509b12e7625a10957bf47`, capture `2d488709-e755-47e2-8c06-c404c5fcf91a`. First run `python -B verify.py` and confirm the report/source bindings.

For every row in `review-response-template.csv`, record an explicit disposition and rationale. Reassess the Android manifest permission and backup rows in light of the exact c716 source and `AndroidManifestPermissionPolicyTest` report. Reassess each API ownership row using its candidate-bound suite report and source. The tests are host/JVM or source-manifest tests; do not infer cross-platform behavior, all-implementation contracts, runtime/provider/native/heap/database/WAL/media erasure, production R8/signing, or release readiness beyond the evidence.

The prior 9972 response is historical context only. Explicitly state whether the remaining 336 main rows and six removed-passkey rows carry forward; identify any changed source/evidence rows that require fresh review. Do not treat a prior candidate disposition as automatic acceptance of c716. Record reviewer identity/role, date, overall disposition, limitations, exact candidate/capture, and hashes of returned artifacts. T168 remains open unless all specified implementation and release gates are separately satisfied.
