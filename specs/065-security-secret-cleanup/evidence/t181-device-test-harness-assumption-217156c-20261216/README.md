# T181 device-test harness precondition follow-up

This evidence addresses the harness failure for `U-FIDO-PERF-OVERHEAD-CONTROL-DEVICE-TEST-001`. Candidate `217156ca121b3e4453176502ba7ab36fdfa233d7` changes the disabled-tracing precondition from a thrown `IllegalStateException` to a JUnit assumption skip.

The committed source compiles. A directly invoked API 35 AOSP emulator run with tracing disabled reports `AssumptionViolatedException`, status `-4`, and `OK (1 test)`. The failed Gradle connected-test attempt is retained and excluded because its XML reports zero tests. The earlier c90 API 29 report is retained for comparison and shows the original harness error.

This is not evidence that the trace-enabled overhead workload passed on candidate 217156c. It is a bounded validation of correct skip behavior when the tracing prerequisite is false. No API 29 rerun was performed. The build checkout had unrelated untracked device-test sources, so the APK is hash-bound but is not represented as a clean-checkout build. The emulator test APK is retained for reproducibility; it is approximately 163 MB.

Run `python verify_packet.py --repository <candidate-checkout>` to validate the packet. The source commit and tree, source blob, APK digest, test transcript, prior failure XML and excluded zero-test report are checked. `tracking-delta.csv` is an additive overlay only; the R4 source ledger remains unchanged and the canonical row stays unresolved pending review.
