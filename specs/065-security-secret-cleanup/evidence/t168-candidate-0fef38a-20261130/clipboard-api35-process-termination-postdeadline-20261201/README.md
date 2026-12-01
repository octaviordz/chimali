# T168 candidate API 35 ordinary termination post-deadline clipboard observation

## Binding

- Candidate commit/tree: `0fef38a219f01d17fe438899b45caf523c5b033f` / `eef13cad10e47524ed318f00be5c1036ead71a09`.
- Run ID: `t168api35kill31s20261201`.
- Device: Android ATD x86_64 emulator `emulator-5554`, API 35, fingerprint `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`.
- Target/test packages: `com.chimali.clipboardaudit` / `com.chimali.clipboardaudit.test`.
- Target and observer APK SHA-256: `67863b6706def4adb7c2fcf09496bce85e8225218c86bfa17beda0f014931c15` / `287cbab71dc7eca65f616a1e0e53cb6cc6ad3d7a4084bbb392dccfa44b8d5835`; these are the same installed candidate APKs hash-verified for the sibling API 35 force-stop capture. No package installation occurred between runs. Paths and hashes are retained in [`apk-verification.txt`](../clipboard-api35-process-death-postdeadline-20261201/apk-verification.txt).
- Collector SHA-256: `247f4c40b23da628373869fc004892084aee51882619366e2f74913671401e1f`; classification helper SHA-256: `c9daf647f28aa64781e24ccf430f4445297f8f84591b416b16a153cb1b63713b`.
- Collector configuration: `process-termination`, `PostTerminationWaitSeconds=31`.
- The collector JSON labels `executionMode` as `physical-device`; this label is generic and inaccurate for this emulator run. Device inventory and fingerprint identify the emulator.

## Observation

The isolated target published a synthetic clipboard entry with confirmed sensitive metadata (`sensitiveFlag=true`) and a 30,000 ms cleanup schedule. The controller sent the target to the background, confirmed it was no longer foreground, and killed its process with `am kill`. The independent observer still matched the marker 33,416 ms after publication, or 3,416 ms after the scheduled deadline. The target process remained absent; no cleanup receipt was observed.

Ownership-checked synthetic test cleanup then removed the entry, and a separate observation classified the clipboard as absent. No clipboard text is retained.

The collector reports `Passed (ordinary background process kill observer case)`, meaning only that the scenario and independent observation worked. It is not an automatic cleanup pass. In this run the marker remained visible past the deadline.

## Limits

This is one synthetic run on one API 35 debug emulator using an isolated audit target. It does not establish physical/OEM behavior, production UI/signing/R8, locked/sleep behavior, provider/native/heap/database erasure, or guaranteed cleanup after termination.
