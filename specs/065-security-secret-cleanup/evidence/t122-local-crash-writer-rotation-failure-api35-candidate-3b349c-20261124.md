# T122 local crash writer rotation-failure probe

## Scope and result

The exact frozen candidate's `LocalCrashReportingLogWriter` was exercised in the non-debuggable, release-derived `diagnosticRelease` target on the API 35 AOSP emulator. A synthetic, non-empty directory occupied the backup-file path while a padded synthetic record forced rotation. `CrashLogRotationFailureT122ProbeTest` passed 1/1.

The test verified that rotation failure produced only the fixed stderr message `CrashReportingWriter: log rotation failed`; the synthetic marker, private path and exception details were absent from fallback output. The active log still contained a scrubbed record and omitted both raw and uppercase-hex marker forms. Test data was placed under a unique app-private temporary directory and removed in `finally`.

Retained source, runner output, target/instrumentation APK hashes, source hashes and package cleanup facts are in `candidate-3b-t122-local-log-rotation-failure-api35-20261124/`. The target had `ApplicationInfo.FLAG_DEBUGGABLE` unset; both temporary diagnostic packages were uninstalled after the run.

## Limits

This covers only the rotation-error fallback and subsequent append behavior on one API 35 AOSP emulator. It does not cover production signing, physical OEM filesystems, write-sink failure, all emitters, asynchronous I/O failures, or other release/native destinations. T122 remains open.
