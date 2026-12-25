# Independent reviewer instructions — T181 device-test harness follow-up

Review `U-FIDO-PERF-OVERHEAD-CONTROL-DEVICE-TEST-001` against the exact commit and tree in `candidate-and-run.txt`.

1. Verify `SHA256SUMS.txt`, then run `python verify_packet.py --repository <candidate-checkout>`.
2. Confirm reviewer identity and whether you authored the implementation or prior T188 assessment; state any cross-session independence uncertainty.
3. Inspect the bound source change. Decide whether using a JUnit assumption for disabled tracing correctly classifies an unmet device prerequisite as skipped rather than failed.
4. Assess the direct API 35 run and its limits. The raw transcript reports one assumption skip because `debug.atrace.tags.enableflags=0`; the Gradle connected attempt reports zero tests and is explicitly excluded. The prior c90 XML records the original harness failure.
5. Provide a row disposition and rationale. Keep it limited to the corrected skip behavior. The trace-enabled overhead workload was not rerun at 217156c, API 29 was not rerun, and the APK was built in a checkout with unrelated untracked test sources. Decide whether further exact-candidate execution is needed before accepting the row.
6. Return a completed response with reviewer identity/independence, exact row ID, disposition, rationale, accepted limitations, and a SHA-256 manifest. Do not infer T181/T188 closure, release, production, hosted-integration, publication or promotion acceptance.
