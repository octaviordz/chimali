# T168 d441 candidate clipboard runtime supplement

## Candidate and purpose

This supplement records four synthetic `clipboardAudit` observations on exact candidate `d44183459dc63d8c4cd18a3cccf344f592f0bcea` (tree `0b677241f27a84057192422cd27ea73495840807`): scheduled cleanup while the process remained alive, and ordinary background-process termination (`am kill`) followed by observation after the 30-second deadline. Each case ran on the physical Xiaomi Mi A2 (Android 10 / API 29) and Android ATD x86_64 (Android 15 / API 35).

The audit target and isolated observer were built from this candidate using `gradlew.bat -PchimaliClipboardAudit=true :app:assembleClipboardAudit :app:assembleClipboardAuditAndroidTest --no-configuration-cache`. The exact APK digests, merged observer manifest digest, candidate source bindings, device identities and receipt digests are in `evidence-manifest.json`. APK binaries are not retained here (the target APK is 124,598,627 bytes); the run receipts and their digests are retained.

## Results

| Device | Scenario | Result |
| --- | --- | --- |
| Mi A2, API 29 | Scheduled attempt while alive | `ClearRequestSubmitted`; observer verified marker absent after the request. |
| Mi A2, API 29 | `am kill`, observe after deadline | Marker remained (`marker-match`, sensitive flag true); no target terminal cleanup outcome; observer performed ownership-checked clearing and verified absence. |
| Android ATD, API 35 | Scheduled attempt while alive | `ClearRequestSubmitted`; observer verified marker absent after the request. |
| Android ATD, API 35 | `am kill`, observe after deadline | Marker remained (`marker-match`, sensitive flag true); no target terminal cleanup outcome; observer performed ownership-checked clearing and verified absence. |

All four receipts contain synthetic-only observations and no clipboard text or real credential. The target/observer packages were removed and their absence verified on both devices after the runs. The run controller removed its private token/receipt files. `SHA256SUMS.txt` covers all files in this supplement; run `verify-clipboard-runtime.py` from the repository root to check the candidate/tree binding, source hashes, receipts, cleanup records and checksums.

## Limits

This is diagnostic `clipboardAudit` evidence for two devices and synthetic input. It shows that the scheduled cleanup request works while the process is alive in these runs, and that in-process cleanup does not execute after ordinary process termination. It does not establish force-stop behavior, clipboard-provider/history semantics, production signing or production R8 behavior, OEM coverage, erasure from system storage, or removal of real credential data. The observations do not independently close any review row or approve integration/release. T168 remains open.
