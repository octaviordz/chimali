# Candidate-bound clipboard force-stop follow-up — `a06cf640`

This supplement records two exact-source `clipboardAudit` force-stop observations for candidate `a06cf6400fae57c991cbf2a4be97ded66fce269f` / tree `aeed8e59a53375f9da513773564584bb4ac2cd26`, capture `4fb9a9c4-3022-42bf-a643-c39ee818afc4`. It improves the observation procedure by waiting 31 seconds after force-stop before the independent observer checks the clipboard. The collector is separately bound to commit `3e53491e5a5bd4e206ff2761d3355768a3673a90` / tree `5c53b9c06d7eeb7fe838fb9a37195e4292a1f88e`; it is evidence tooling, not product source in the candidate.

| Device | Run | Deadline timing | Clipboard at observation | Target result | Observer cleanup |
| --- | --- | --- | --- | --- | --- |
| api29-mi-a2 | `a06_api29_force_stop_20261206_retry1` | Verified, 1816 ms after scheduled time | `marker-match`, sensitive=True | `NoTerminalOutcomeObserved` | `clear-request-submitted` / `absent` |
| api35-atd | `a06_api35_force_stop_20261206` | Verified, 1786 ms after scheduled time | `marker-match`, sensitive=True | `NoTerminalOutcomeObserved` | `clear-request-submitted` / `absent` |

Both application outcomes remain `Unverified` because the target was force-stopped and emitted no terminal cleanup receipt. The observer's later ownership-checked clear and verified absence is a separate test cleanup action. These runs therefore demonstrate marker persistence past the scheduled deadline under force-stop; they do not claim that the app attempted or completed cleanup.

The first API 29 attempt is retained as an excluded preflight failure: the isolated packages were not yet installed, and no clipboard publication occurred. The two valid runs were repeated after installation. The target APK and instrumentation APK hashes, exact candidate source hashes, collector commit/hash, sanitized run records, post-run package-absence receipt, and raw-output directory ACL are bound in `clipboard-force-stop-evidence-manifest.json`. Raw controller output remains outside Git at `D:\temp\SEC065-clipboard-candidate-a06cf640-20261206` with inheritance disabled.

Run `python verify-clipboard-force-stop.py` to validate the candidate/run bindings, source and collector hashes, observation outcomes, artifact hashes, APK hashes, cleanup receipt, and local raw-output ACL. The 348-row independent review template remains unchanged. These records do not close T168 or establish production/release acceptance.
