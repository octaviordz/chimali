# T168 Candidate Clipboard App-Switch Observation

- Candidate commit: `0fef38a219f01d17fe438899b45caf523c5b033f`
- Candidate tree: `eef13cad10e47524ed318f00be5c1036ead71a09`
- Run: `t168-mia2-appswitch-0fef38a-20261130`
- Device: Xiaomi Mi A2, Android 10 / API 29, ADB serial `2ac6876`
- Case: `app-switch`, isolated synthetic marker
- Target / observer: `com.chimali.clipboardaudit` / `com.chimali.shrunk.test`
- Collector: candidate `tools/security/run-clipboard-observation.ps1`

## Result

The candidate confirmed a sensitive clipboard entry (`sensitiveFlag=true`) and background transition. At the scheduled 30-second callback it returned `SkippedOwnershipUnavailable` and made no clear attempt. The independent observer classified the synthetic marker as still present at 30,487 ms after publication. This is the designed fail-safe outcome when ownership cannot be confirmed; it is **not** successful removal within 30 seconds. The test controller then used its ownership token to clear the marker and independently verified absence. No clipboard text was retained.

This API 29 case documents best-effort cleanup behavior when the app cannot confirm ownership after switching away. It demonstrates that a copied secret may remain available beyond the 30-second target in this condition; user-facing claims must remain best-effort. It does not establish behavior for other Android/OEM versions, lock/sleep, or heap/provider/database erasure.

## Build identities

- Clipboard audit APK SHA-256: `39ae3aec035d9d14680359c6309bd67c48865085dedd0daef6a9b3f0ab9ab440`
- Observer test APK SHA-256: `f69c659c3a65f674a2a88dd414a6f23fb25b0edfd02a87f73ae3d1660e7c4913`
- Collector source SHA-256: `1e446d4469d9d012cd46de8c4ef3ee395e6e08741d73e7d1cda1e1570bf304a2`
