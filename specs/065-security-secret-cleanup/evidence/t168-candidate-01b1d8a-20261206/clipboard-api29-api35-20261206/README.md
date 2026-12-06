# T168 candidate 01b1d8a clipboard evidence: API 29 and API 35

- **Candidate:** `01b1d8ac76f4be3e93498b2fcd1b8f995861d1ca`
- **Tree:** `5e9342d1a4030efc643a985853cf1d85e5bce902`
- **Capture date:** 2026-12-06
- **Disposition:** Candidate-bound synthetic clipboard observations for independent review; T168 remains open.

## Provenance

Six isolated clipboard-audit runs were performed using the exact candidate `clipboardAudit` app and test APKs. They used random synthetic marker values only; no credential or user content was read. The host artifacts contain no marker values. Exact APK, collector, classifier, target activity, observer activity, instrumentation test, manifest, device identity and run hashes are recorded in `clipboard-evidence-manifest.json`.

| API / device | Scenario | Result | Independent observation | Timing | Synthetic marker cleanup |
|---|---|---|---|---|---|
| API 29 Mi A2 physical | scheduled-attempt | Passed (scheduled cleanup request observed; clipboard independently observed as absent) | absent | Verified | already absent at observation |
| API 29 Mi A2 physical | process-termination | Observed (ordinary process terminated; clipboard independently observed as marker-match after scheduled deadline) | marker-match | Verified | verified absent after observer clear |
| API 29 Mi A2 physical | process-death | Unverified (force-stop; no terminal cleanup outcome observed; clipboard independently observed as marker-match) | marker-match | unavailable | verified absent after observer clear |
| API 35 ATD emulator | scheduled-attempt | Passed (scheduled cleanup request observed; clipboard independently observed as absent) | absent | Verified | already absent at observation |
| API 35 ATD emulator | process-termination | Observed (ordinary process terminated; clipboard independently observed as marker-match after scheduled deadline) | marker-match | Verified | verified absent after observer clear |
| API 35 ATD emulator | process-death | Unverified (force-stop; no terminal cleanup outcome observed; clipboard independently observed as marker-match) | marker-match | unavailable | verified absent after observer clear |

## Interpretation and limits

- While the app remained alive, the scheduled clear request was independently followed by an absent clipboard marker on both devices. This is bounded to the debuggable `clipboardAudit` build and two test environments.
- After ordinary `am kill`, the marker remained visible after the 30-second deadline on both devices. The outcome is `Observed`; it demonstrates that app-scheduled cleanup does not run after this process termination. The independent observer then performed ownership-checked cleanup and verified absence.
- After `am force-stop`, the marker remained visible, but no app terminal cleanup receipt existed. The outcome remains `Unverified`, not a successful cleanup. The independent observer then performed ownership-checked cleanup and verified absence.
- Observer cleanup proves only the observer’s isolated cleanup behavior. It does not promote the target app’s process-death outcome, nor prove clipboard-service erasure, OS history removal, zeroization, production R8/signing, or OEM behavior.
- All six runs ended with successful synthetic-marker cleanup; the two audit packages were uninstalled from both devices and their absence verified. Raw run outputs remain in the restricted directory in the manifest; the copied JSON records contain no synthetic marker values.
- The reviewer template remains blank; these observations do not transfer previous-candidate dispositions or close T168.

## Files

- `clipboard-evidence-manifest.json` — exact candidate, APK/source bindings, run identities, outcome classifications, and cleanup receipts.
- `clipboard-observation-*.json` — six sanitized candidate-bound observation records; no synthetic marker values.
- `SHA256SUMS.txt` — hashes for all supplement files except this checksum list.
