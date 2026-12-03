# T168 candidate API 29 force-stop clipboard observation

## Binding

- Candidate commit/tree: 0fef38a219f01d17fe438899b45caf523c5b033f / eef13cad10e47524ed318f00be5c1036ead71a09
- Run ID: t168api29deathx20261201
- Device: Xiaomi Mi A2, Android 10 / API 29, serial 2ac6876; build fingerprint xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys.
- Target/test packages: com.chimali.clipboardaudit / com.chimali.clipboardaudit.test.
- Target variant: isolated candidate clipboardAudit; not production signing/R8.
- Target APK SHA-256: 67863b6706def4adb7c2fcf09496bce85e8225218c86bfa17beda0f014931c15.
- Observer/test APK SHA-256: 287cbab71dc7eca65f616a1e0e53cb6cc6ad3d7a4084bbb392dccfa44b8d5835.
- Controller script SHA-256: 1e446d4469d9d012cd46de8c4ef3ee395e6e08741d73e7d1cda1e1570bf304a2 (matches the exact candidate worktree).

## Observation

The target published a synthetic clip with confirmed sensitive metadata (sensitiveFlag=true) and a 30,000 ms cleanup schedule. The controller force-stopped the target process; the target PID was absent afterward. The independent observer matched the synthetic marker 704 ms after publication. No target cleanup receipt was observed because the target process had been force-stopped before the deadline. The controller status is Passed (force-stop observer case): this means the force-stop scenario and observer worked, not that automatic cleanup succeeded.

The observer's ownership-checked test cleanup submitted a clear request; an independent follow-up observation classified the clipboard as absent. The JSON records timings and cleanup status. No clipboard text is retained.

## Limits

This is one synthetic force-stop observation on one API 29 Xiaomi device. It demonstrates marker availability shortly after force-stop, not retention past the 30-second deadline. It does not establish process-death cleanup at the deadline, other API/OEM behavior, production UI, release signing/R8, provider/native/heap erasure, or release readiness. Do not combine it with the earlier ordinary background-process kill as though the termination methods were the same.
