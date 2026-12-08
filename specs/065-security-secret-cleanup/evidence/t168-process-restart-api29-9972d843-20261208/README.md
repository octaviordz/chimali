# T168 candidate 9972 process-restart API 29 supplement

This author-run supplement records the actual two-phase `ProductionAppProcessRestartTest` against candidate `9972d843a02d1f924519e8c8f5875feb67ea22d6` / tree `e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b` on the physical Xiaomi Mi A2 / Android 10 / API 29.

## Result

Ran `tools/run-hdk-app-process-restart-test.ps1 -Serial 2ac6876`. The runner generated the required UUID argument, registered a synthetic P-256 credential in the isolated `com.chimali.shrunk` debug app, force-stopped that package, then recovered the credential and signed an assertion in a fresh process. Each phase reported `OK (1 test)`; the runner exited `0`. The instrumentation transcript and post-run package observation are retained here.

The runner only installs, force-stops, and uninstalls `com.chimali.shrunk` and `com.chimali.shrunk.test`. Both were absent after cleanup. The separately installed `com.chimali` package remained installed. The source/test/build/tool hashes match candidate 9972; the only later checkout changes are under `specs/`.

## Review request

Please reassess `U-APP-PROCESS-RESTART-TEST-001` for this exact candidate. The ordinary capture's two invocations were no-ops because the required UUID was not supplied; this supplemental two-phase run supplies it and exercises registration, actual target process termination, fresh process recovery, and signing. Record whether it changes the candidate row disposition and what additional runtime/heap/release evidence remains necessary.

## Limits

- One physical API 29 device and synthetic credential data.
- The isolated `shrunkDebug` variant is debuggable; Android disables R8 optimization and obfuscation. No production signing or production R8 claim is made.
- No heap or provider/native/database/WAL/media erasure, user data migration, live HID interoperability, broad OEM behavior, integration acceptance, or release approval is established.
- This supplement is outside canonical capture `e61b16ac`. It changes no reviewer-owned disposition. T168 remains open.
