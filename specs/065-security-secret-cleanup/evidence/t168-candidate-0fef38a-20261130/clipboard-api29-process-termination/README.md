# T168 Candidate Clipboard Process-Termination Observation

- Candidate commit: `0fef38a219f01d17fe438899b45caf523c5b033f`
- Candidate tree: `eef13cad10e47524ed318f00be5c1036ead71a09`
- Run: `t168-mia2-processkill-0fef38a-20261130`
- Device: Xiaomi Mi A2, Android 10 / API 29, ADB serial `2ac6876`
- Case: `process-termination`, using an isolated synthetic marker
- Target / observer: candidate-built `com.chimali.clipboardaudit`; `com.chimali.shrunk.test`
- Collector: `tools/security/run-clipboard-observation.ps1`

## Result

The synthetic marker was confirmed on the clipboard with `sensitiveFlag=true`. The controller confirmed the target was backgrounded and its process was terminated with `am kill`; force-stop was not used. At 4,559 ms after publication, the independent observer still classified the marker as present. Test-only ownership-checked cleanup then submitted a clear request and verified the marker absent. The procedure reports Passed for ordinary process-termination observation.

This shows the clipboard entry can remain after the app process exits, for at least this observation interval. It does not show retention past the 30-second deadline or a deadline violation, and does not establish locked/sleep, other API/OEM, heap, provider or database behavior. No clipboard text was retained. This is one candidate-bound API 29 run only.

## Build identities

- Clipboard audit APK SHA-256: `39ae3aec035d9d14680359c6309bd67c48865085dedd0daef6a9b3f0ab9ab440`
- Observer test APK SHA-256: `f69c659c3a65f674a2a88dd414a6f23fb25b0edfd02a87f73ae3d1660e7c4913`
- Collector source SHA-256: `1e446d4469d9d012cd46de8c4ef3ee395e6e08741d73e7d1cda1e1570bf304a2`
