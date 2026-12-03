# T168 candidate API 35 app-switch clipboard observation

## Binding

- Candidate commit/tree: 0fef38a219f01d17fe438899b45caf523c5b033f / eef13cad10e47524ed318f00be5c1036ead71a09
- Run ID: t168api35switchx20261201
- Device: emulator-5554, Android ATD x86_64 emulator, API 35. The collector JSON labels execution mode physical-device; connected-device inventory identifies an emulator.
- Target/test packages: com.chimali.clipboardaudit / com.chimali.clipboardaudit.test
- Target app: isolated candidate clipboardAudit variant; not production signing/R8.
- Controller script SHA-256: 1e446d4469d9d012cd46de8c4ef3ee395e6e08741d73e7d1cda1e1570bf304a2 (matches the exact candidate worktree).

## Observation

The synthetic sensitive marker was published with confirmed metadata and a 30,000 ms cleanup deadline. The target was backgrounded and backgrounding was confirmed. The observer still matched the marker 15,415 ms after the scheduled deadline. The target process remained alive, but the controller did not observe a terminal cleanup outcome; the result is Unverified (cleanup execution timing is incomplete; background interruption; no terminal cleanup outcome was observed). No cleanup behavior pass or failure is inferred from this incomplete observation.

The controller's ownership-checked synthetic test cleanup then submitted a clear request; an independent follow-up observation classified the clipboard as absent. The JSON retains the timestamps and cleanup outcome. No clipboard text is stored.

## Limits

One synthetic API 35 emulator run only. The cleanup callback's terminal status was not observed, so this does not prove timely cleanup or a product defect. It does not establish physical/OEM behavior, process-death, locked/sleep, production UI, release signing/R8, provider/native/heap erasure, or release readiness. This supplemental observation does not alter the original reviewer dispositions.
