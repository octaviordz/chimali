# T168 candidate API 29 force-stop post-deadline clipboard observation

## Binding

- Candidate commit/tree: `0fef38a219f01d17fe438899b45caf523c5b033f` / `eef13cad10e47524ed318f00be5c1036ead71a09`.
- Run ID: `t168api29death31s20261201`.
- Device: Xiaomi Mi A2, Android 10 / API 29, serial `2ac6876`.
- Target/test packages: `com.chimali.clipboardaudit` / `com.chimali.clipboardaudit.test`.
- Target and observer APK SHA-256: `67863b6706def4adb7c2fcf09496bce85e8225218c86bfa17beda0f014931c15` / `287cbab71dc7eca65f616a1e0e53cb6cc6ad3d7a4084bbb392dccfa44b8d5835`; both were pulled from the device and matched before the run.
- The installed APK paths and hash verification record are in [`apk-verification.txt`](apk-verification.txt).
- Collector SHA-256: `247f4c40b23da628373869fc004892084aee51882619366e2f74913671401e1f`; classification helper SHA-256: `c9daf647f28aa64781e24ccf430f4445297f8f84591b416b16a153cb1b63713b`.
- Collector configuration: `process-death`, `PostTerminationWaitSeconds=31`.

## Observation

The target published a synthetic clipboard entry with confirmed sensitive metadata (`sensitiveFlag=true`) and a 30,000 ms cleanup schedule. The controller force-stopped the target and verified that its process was absent. It then waited 31,007 ms before starting the independent observer. The observer still matched the synthetic marker at 31,890 ms after publication, or 1,890 ms after the scheduled cleanup deadline. No target cleanup receipt was observed because the app process was force-stopped.

The observer then performed ownership-checked synthetic cleanup and a separate observation classified the clipboard as absent. The JSON records the timing, outcome and cleanup. No clipboard text is retained.

The collector reports `Passed (force-stop observer case)`, meaning only that the configured force-stop scenario and independent observation ran successfully. It is not an automatic cleanup pass. The observed marker remained present after the 30-second deadline in this run.

## Limits

This is one synthetic post-deadline force-stop observation on one API 29 Xiaomi device using an isolated debug audit target. It does not establish behavior on other API levels or OEMs, ordinary app switching, locked/sleep conditions, production UI/signing/R8, or provider/native/heap/database erasure. It does not establish guaranteed cleanup after termination. Treat this as one observed post-deadline retention result, not a universal Android guarantee or a release-readiness conclusion.
