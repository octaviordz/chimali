# T122 local crash writer sink-write failure probe — API 29

## Scope and result

The frozen candidate's `LocalCrashReportingLogWriter` was exercised directly in the non-debuggable, release-derived `diagnosticRelease` target on the physical Xiaomi Mi A2 running Android 10/API 29. A named pipe was created at the isolated current-log path. A reader opened the pipe and then closed while a large synthetic, non-secret message was being flushed, causing the sink write to fail after opening. `CrashLogWriteFailureFifoT122ProbeTest` passed 1/1.

The captured stderr output was exactly `CrashReportingWriter: write failed`; assertions confirmed that it contained neither the synthetic marker nor the private directory path. The temporary FIFO and app-private test directory were removed in `finally`.

The retained source, runner result, APK hashes and device/build facts are in `candidate-3b-t122-local-log-write-failure-fifo-api29-20261124/`. The package flags contained no `DEBUGGABLE` flag. Both diagnostic packages and staged APKs were removed after the run; the normal app package was untouched.

## Limits

This verifies the writer's inner write/flush error catch using a synthetic FIFO on one physical API 29 device. It uses a directly constructed writer with an isolated app-private directory, not every configured emitter or production-signed package. OEM filesystem behavior, asynchronous write failures and fallback routing for other emitters remain unverified. T122 remains open.
