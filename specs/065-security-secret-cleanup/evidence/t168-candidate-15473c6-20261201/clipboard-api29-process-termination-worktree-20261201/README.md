# T168 API 29 process-termination clipboard observation — modified-worktree harness

Date: 2026-12-01

## Result

The Mi A2 (physical API 29, serial `2ac6876`) run reached the scheduled clipboard cleanup deadline, killed the audit target process with `am kill`, waited 31 seconds, and observed the still-current synthetic marker from the separate observer process. No terminal cleanup receipt was available after process termination. The controller recorded this as **Unverified (ordinary process termination; no terminal cleanup outcome observed)** and continued to the observer rather than aborting. The observer verified the marker was still the current entry, then submitted an ownership-checked clear request and verified it was absent afterward. The target PID was absent during observation; the observer PID was present and matched its record. The runner uninstalled both isolated audit packages after the run.

This verifies controller recovery and safe cleanup of the test marker. It does not prove that application cleanup runs after process death; in this run no terminal callback receipt was observed, so the result deliberately remains Unverified.

## Identity and retained artifacts

- Repository HEAD: `cc47ffebca82b082fb5a71511a72de6e22ce0c52`; worktree contained unrelated and T168 uncommitted changes.
- Run ID: `t168cand15473api29term1201`.
- Device: physical Xiaomi Mi A2, API 29, awake/unlocked.
- Synthetic audit target/test package: `com.chimali.clipboardaudit` / `com.chimali.clipboardaudit.test`.
- Observation JSON: `clipboard-observation-t168cand15473api29term1201.json`, SHA-256 `877c37a84f46b40bdd373e76122cca88dbee14676810df23739d1de056981af5`.
- Controller source SHA-256: `b2efd4b0c0ac0360abfa892a851c6bb5d5604544439903a960e3205d7c489a4c`; synthetic regression test SHA-256: `ca0485258198afb771985e8b0171d20fea50fdf5dc10c525c176158fd0f29751`.
- Controller synthetic tests passed, including missing receipts after both force-stop and ordinary process termination, ownership-checked marker cleanup, and failed process-kill confirmation.
- Test result files contain clipboard metadata only. The observer did not read clipboard text.

## Limits

This is modified-worktree harness evidence, not candidate-bound evidence for commit `15473c612ff89c472805f945170854afad6d0bc3`. It covers a synthetic clipboard entry on one physical API 29 device. It does not establish Android behavior on other versions/OEMs, production signing/R8, live app lifecycle behavior beyond this isolated target, or guaranteed cleanup when Android terminates the app. Candidate `15473c6` remains **Do not approve** with 343 reviewer rows unresolved; T168 remains open.