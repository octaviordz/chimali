# T122 local crash writer write-failure probe boundary

## Attempt and observation

A test-only `diagnosticRelease` instrumentation attempt on the API 35 AOSP emulator created a synthetic symlink at the private current-log path pointing to `/dev/full`. The goal was to let `appendingSink` open the path and force its buffered write/flush to fail, exercising the inner `CrashReportingWriter: write failed` catch.

The branch-specific test assertion failed. Its sanitized classifier observed the earlier `CrashReportingWriter: local log unavailable` fallback instead. The run therefore did not demonstrate that execution reached the `sink.writeUtf8`/`flush` catch. This is an instrumentation-path limitation, not evidence of a product defect; no pass or marker-redaction claim is made from this attempt.

The temporary test source and an attempt-boundary record are retained in `candidate-3b-t122-local-log-write-failure-boundary-api35-20261124/`. The test's `finally` removed its unique app-private directory; both diagnostic packages were subsequently uninstalled and the normal app package was left untouched.

## Follow-up disposition

This `/dev/full` attempt remains a failed probe and does not verify the inner write-sink catch. A follow-up FIFO probe reached that catch and passed on the same API 35 AOSP emulator; see `t122-local-crash-writer-write-failure-fifo-api35-candidate-3b349c-20261124.md`. The sink-write fallback is now verified for that direct-writer synthetic case only. No product-source change was made.
