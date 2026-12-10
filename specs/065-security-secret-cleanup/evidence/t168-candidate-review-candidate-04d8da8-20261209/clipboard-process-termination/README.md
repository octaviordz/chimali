# T168 candidate clipboard process-termination observation

This supplemental observation is bound to candidate `04d8da83f8b0fe5854ea9eb9bf93cceea9ff84bf` / tree `352ced6849e82b23fd249aeead9c57118f5032c5` and capture `33ff796a-e459-4e19-a067-7d12e19cf93f`.

## Build provenance

The audit-only APKs were built with `-PchimaliClipboardAudit=true :app:assembleClipboardAudit :app:assembleClipboardAuditAndroidTest` from commit `fec8aed2ef8b8400dc03e39bde5fffadd65787d3` / tree `aaad1b85bd48b0a6e5e357a3e1e4506bdf0bdb36`. That commit is a documentation/evidence-only descendant of the reviewed candidate: the Git delta contains no paths outside `specs/`, and all eight build/harness source files listed in `candidate-binding.json` match candidate `04d8da83` Git blobs and SHA-256 digests. The generated target and test APK hashes and merged manifests are retained as build receipts; the APK binaries are not included.

## Results

The exact synthetic clipboard procedure was run on the physical Xiaomi Mi A2 (Android 10 / API 29) and API 35 Android Test ATD. Run IDs are `t168-04d8-api29-process-term-20261209` and `t168-04d8-api35-process-term-repeat-20261209`. Each successful run published a synthetic clipboard entry with sensitive metadata, backgrounded and ordinarily terminated the audit target via `am kill`, waited past the scheduled 30-second cleanup deadline, and independently observed `marker-match` with `sensitiveFlag=true`. The terminated target produced no terminal cleanup outcome. The observer then performed an ownership-checked clear request and verified the entry absent. Both audit-only packages were uninstalled and checked absent after each successful run.

The first date-correct API 35 attempt (`t168-04d8-api35-process-term-20261209`) did not confirm target termination (`TargetProcessTerminationFailed`) and is retained in `attempts/api35-am-kill-not-confirmed/` as `Unverified`; a later repeat succeeded. The raw JSON from the collector uses `executionMode=physical-device` for all non-synthetic ADB runs. That label is inaccurate for the API 35 emulator; device identity files identify it as Android Test ATD. The device identity, not that collector field, determines the cohort type.

This shows that the app cannot perform its scheduled clipboard cleanup after ordinary process termination. It does not show a failure of the scheduled cleanup while the process remains alive, nor does it establish `am force-stop`, clipboard history or sync, production signing/R8, OEM-wide behavior, or heap/provider/native erasure. No real password or credential was copied.

## Verification

`verify-clipboard-process-termination.py` checks the candidate and source bindings, artifact digests, device identities, observation classifications, 30-second deadline, ownership-checked cleanup, and uninstall receipts. The nested `SHA256SUMS.txt` covers all supplement files except itself. The packet-level `verify.py` also verifies every file in the enclosing packet.
