# T168 candidate API 29 ordinary termination post-deadline clipboard observation

## Binding

- Candidate commit/tree: `0fef38a219f01d17fe438899b45caf523c5b033f` / `eef13cad10e47524ed318f00be5c1036ead71a09`.
- Run ID: `t168api29kill31s20261201`.
- Device: Xiaomi Mi A2, Android 10 / API 29, serial `2ac6876`.
- Target/test packages: `com.chimali.clipboardaudit` / `com.chimali.clipboardaudit.test`.
- Target and observer APK SHA-256: `67863b6706def4adb7c2fcf09496bce85e8225218c86bfa17beda0f014931c15` / `287cbab71dc7eca65f616a1e0e53cb6cc6ad3d7a4084bbb392dccfa44b8d5835`; these are the same installed APKs hash-verified for the sibling post-deadline force-stop run. No package installation occurred between the captures.
- Collector SHA-256: `247f4c40b23da628373869fc004892084aee51882619366e2f74913671401e1f`; classification helper SHA-256: `c9daf647f28aa64781e24ccf430f4445297f8f84591b416b16a153cb1b63713b`.
- Collector configuration: `process-termination`, `PostTerminationWaitSeconds=31`.

## Observation

The target published a synthetic clipboard entry with confirmed sensitive metadata (`sensitiveFlag=true`) and a 30,000 ms cleanup schedule. The controller sent the target to the background, confirmed it was no longer foreground, and killed its process with `am kill`. The independent observer still matched the marker 35,736 ms after publication, or 5,736 ms after the scheduled cleanup deadline. The target process remained absent; no cleanup receipt was observed.

The observer then performed ownership-checked synthetic cleanup and a separate observation classified the clipboard as absent. No clipboard text is retained.

The collector reports `Passed (ordinary background process kill observer case)`, meaning only that the scenario and independent observation ran successfully. It is not an automatic cleanup pass. In this run the marker remained present after the 30-second deadline.

## Limits

This is one synthetic post-deadline ordinary-termination observation on one API 29 Xiaomi device using an isolated debug audit target. It does not establish behavior on other API levels or OEMs, locked/sleep conditions, production UI/signing/R8, provider/native/heap/database erasure, or guaranteed cleanup after termination.
