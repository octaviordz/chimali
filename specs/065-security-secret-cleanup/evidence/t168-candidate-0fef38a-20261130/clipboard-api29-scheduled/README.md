# T168 Candidate Clipboard Scheduled-Cleanup Observation

- Candidate commit: `0fef38a219f01d17fe438899b45caf523c5b033f`
- Candidate tree: `eef13cad10e47524ed318f00be5c1036ead71a09`
- Run: `t168-mia2-scheduled-0fef38a-20261130`
- Device: Xiaomi Mi A2, Android 10 / API 29, ADB serial `2ac6876`
- Case: `scheduled-attempt`, using isolated synthetic clipboard marker only
- Target: `com.chimali.clipboardaudit` built from the candidate `clipboardAudit` variant
- Observer: `com.chimali.shrunk.test`, candidate `shrunkDebug` Android test APK
- Collector: `tools/security/run-clipboard-observation.ps1`

## Result

The target reported `MetadataConfirmed` with `sensitiveFlag=true`. Its scheduled callback reported `ClearRequestSubmitted` at the expected 30-second deadline. An independent observer then classified the clipboard as `absent`. The controller recorded `Passed` and `cleanupSucceeded=true`; no clipboard text was recorded or exported. The marker was synthetic, and its token was not retained in the result.

This supports the scheduled-clear behavior for this one API 29 run. It does not establish behavior after process death, while locked/asleep, on other Android/OEM versions, or heap/provider/database erasure. It does not resolve the other T168 review rows. Reviewer should reassess the affected clipboard rows against this exact candidate-bound observation.

## APK and collector identities

- Candidate clipboard audit APK SHA-256: `39ae3aec035d9d14680359c6309bd67c48865085dedd0daef6a9b3f0ab9ab440`
- Candidate observer test APK SHA-256: `f69c659c3a65f674a2a88dd414a6f23fb25b0edfd02a87f73ae3d1660e7c4913`
- Collector source SHA-256: `1e446d4469d9d012cd46de8c4ef3ee395e6e08741d73e7d1cda1e1570bf304a2`
- Observation JSON SHA-256: `a66f5e485739a87152bcd19fb5fbed111835d7754ca1e535674822270388b8a8`
