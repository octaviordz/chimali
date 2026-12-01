# T168 candidate API 35 scheduled clipboard cleanup

## Binding

- Candidate commit/tree: `0fef38a219f01d17fe438899b45caf523c5b033f` / `eef13cad10e47524ed318f00be5c1036ead71a09`
- Run ID: `t168api35schedx20261201`
- Device: `emulator-5554`, Android ATD x86_64 emulator, API 35. The collector JSON labels its execution mode `physical-device`; the connected-device inventory and `getprop` identify this target as an emulator.
- App/test packages: `com.chimali.clipboardaudit` / `com.chimali.clipboardaudit.test`
- Candidate build: `clipboardAudit` plus `clipboardAuditAndroidTest`, built from the clean candidate commit. This isolated debuggable audit variant is not production signing/R8 evidence.
- Target APK SHA-256: `67863b6706def4adb7c2fcf09496bce85e8225218c86bfa17beda0f014931c15`
- Observer/test APK SHA-256: `287cbab71dc7eca65f616a1e0e53cb6cc6ad3d7a4084bbb392dccfa44b8d5835`
- Controller `tools/security/run-clipboard-observation.ps1` SHA-256: `1e446d4469d9d012cd46de8c4ef3ee395e6e08741d73e7d1cda1e1570bf304a2`

## Observation

The host-controlled `scheduled-attempt` scenario used synthetic data only and recorded no clipboard text. The target reported a focused copy with `MetadataConfirmed` and an exact 30,000 ms deadline. It submitted the clear request 33 ms after the scheduled elapsed time; the observer independently classified the clipboard as `absent` 251 ms after that deadline. The observer's positive and mismatch capability controls also passed, with `sensitiveFlag=true`. The target process remained alive during observation. The collector returned `Passed`, `behaviorFailure=false`, `cleanupSucceeded=true`, and `syntheticMarkerCleanupStatus=marker-not-present-at-observation`.

The JSON records the control, target-ready, target-outcome, and observer timestamps and is retained beside this README. The expected observer token file was absent after the run. The script's ownership check and the post-run absence observation provide cleanup evidence for this synthetic emulator run.

## Limits

This is one API 35 emulator run of the isolated `clipboardAudit` path. It does not establish physical-device/OEM behavior, process-death or locked/sleep behavior, production UI integration, release signing/R8, or provider/native/heap erasure. The standard `shrunkDebug` instrumentation run separately skipped `ClipboardObserverIsolationTest` because its test controller did not provision the token file; this host-controlled script run does not convert that JUnit case into a pass.
