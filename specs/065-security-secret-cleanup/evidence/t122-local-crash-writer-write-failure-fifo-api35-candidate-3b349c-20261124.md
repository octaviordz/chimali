# T122 local crash writer sink-write failure probe

## Scope and result

The frozen candidate's `LocalCrashReportingLogWriter` was exercised directly in the non-debuggable, release-derived `diagnosticRelease` target on the API 35 AOSP emulator. A named pipe was created at the isolated current-log path. A reader opened the pipe and then closed while a large synthetic, non-secret message was being flushed, causing the sink write to fail after the path was opened. `CrashLogWriteFailureFifoT122ProbeTest` passed 1/1.

The captured stderr output was exactly `CrashReportingWriter: write failed`. Assertions confirmed that it contained neither the synthetic marker nor the private directory path. The temporary FIFO and app-private test directory were removed in `finally`.

The retained test source, runner result, APK hashes and device/build facts are in `candidate-3b-t122-local-log-write-failure-fifo-api35-20261124/`. The target had `ApplicationInfo.FLAG_DEBUGGABLE` unset. Both diagnostic packages were uninstalled after the run; the normal app package was untouched.

## Limits

This verifies the writer's inner write/flush error catch using a synthetic FIFO on one API 35 AOSP emulator. It uses a directly constructed writer with an isolated app-private directory, not every configured emitter or production-signed package. Physical OEM filesystems, asynchronous write failures and fallback routing for other emitters remain unverified. T122 remains open.
