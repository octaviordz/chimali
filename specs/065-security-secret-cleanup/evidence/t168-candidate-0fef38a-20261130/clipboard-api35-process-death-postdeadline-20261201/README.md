# T168 candidate API 35 force-stop post-deadline clipboard observation

## Binding

- Candidate commit/tree: `0fef38a219f01d17fe438899b45caf523c5b033f` / `eef13cad10e47524ed318f00be5c1036ead71a09`.
- Run ID: `t168api35death31s20261201`.
- Device: Android ATD x86_64 emulator `emulator-5554`, API 35, fingerprint `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`.
- Target/test packages: `com.chimali.clipboardaudit` / `com.chimali.clipboardaudit.test`.
- Target and observer APK SHA-256: `67863b6706def4adb7c2fcf09496bce85e8225218c86bfa17beda0f014931c15` / `287cbab71dc7eca65f616a1e0e53cb6cc6ad3d7a4084bbb392dccfa44b8d5835`; both were pulled from the emulator and matched before the run. Paths and hashes are in [`apk-verification.txt`](apk-verification.txt).
- Collector SHA-256: `247f4c40b23da628373869fc004892084aee51882619366e2f74913671401e1f`; classification helper SHA-256: `c9daf647f28aa64781e24ccf430f4445297f8f84591b416b16a153cb1b63713b`.
- Collector configuration: `process-death`, `PostTerminationWaitSeconds=31`.

## Observation

The isolated target published a synthetic clipboard entry with confirmed sensitive metadata (`sensitiveFlag=true`) and a 30,000 ms cleanup schedule. The controller force-stopped the target and verified that its process was absent. It waited 31,012 ms after termination. The independent observer still matched the marker 31,413 ms after publication, or 1,413 ms after the cleanup deadline. No target cleanup receipt was observed because the process had been force-stopped.

Ownership-checked synthetic test cleanup then removed the entry, and a separate observation classified the clipboard as absent. No clipboard text is retained.

The collector reports `Passed (force-stop observer case)`, meaning only that the force-stop scenario and independent observation worked. It is not an automatic cleanup pass. The marker remained visible beyond the deadline in this run.

## Limits

This is one synthetic run on one API 35 emulator using a debuggable audit target. It does not establish physical-device/OEM behavior, production UI/signing/R8, locked/sleep behavior, provider/native/heap/database erasure, or guaranteed cleanup after termination.
