# T168 candidate 2cf0a99 clipboard lifecycle supplement

**Candidate:** `2cf0a99fd0a6cd834fa78d54af3f46afd49a9fce`
**Tree:** `e31e5db2b5642527429d2e9aa5380389d98a961f`
**Capture:** six synthetic observations on Mi A2/API 29 and Android 15/API 35 ATD, 2026-12-05. T168 remains open.

## Provenance

The isolated target and observer APKs were built from the exact candidate. APK, source, controller and classifier hashes are recorded in `clipboard-evidence-manifest.json`. Target package `com.chimali.clipboardaudit` and test package `com.chimali.clipboardaudit.test` were uninstalled from both devices after the observations; absence was verified. The observer used synthetic markers only, recorded metadata rather than clipboard text, and used ownership-checked cleanup. No real credentials were copied.

## Results

| Device | Case | Result |
| --- | --- | --- |
| Mi A2 / Android 10 / API 29 | Scheduled cleanup | Passed: scheduled cleanup request observed; independent observer found the marker absent. |
| Android 15 ATD / API 35 | Scheduled cleanup | Passed: scheduled cleanup request observed; independent observer found the marker absent. |
| Mi A2 / Android 10 / API 29 | Ordinary process termination | Observed: the synthetic marker remained after verified wait past the scheduled deadline; observer then cleared the owned marker. |
| Android 15 ATD / API 35 | Ordinary process termination | Observed: the synthetic marker remained after verified wait past the scheduled deadline; observer then cleared the owned marker. |
| Mi A2 / Android 10 / API 29 | Force-stop | Unverified for app cleanup: marker remained, but no target-app terminal cleanup outcome was observable; observer then cleared the owned marker. |
| Android 15 ATD / API 35 | Force-stop | Unverified for app cleanup: marker remained, but no target-app terminal cleanup outcome was observable; observer then cleared the owned marker. |

All six receipts report successful harness cleanup. In process-termination and force-stop cases, the synthetic marker was independently observed before ownership-checked cleanup; scheduled cases found it absent at observation. Receipt metadata includes the sensitive clipboard flag where observed. No claim is made that process-death cleanup occurs.

## Limits

- These observations use an isolated debug `clipboardAudit` variant, synthetic marker, one physical API 29 handset and one API 35 emulator. They do not establish production signing/R8, OEM diversity, clipboard-history/provider behavior, or handling of real credentials.
- Ordinary process termination leaves the synthetic marker past the 30-second deadline on both tested environments. Force-stop has no app terminal callback evidence and remains Unverified.
- This supplement covers three lifecycle cases only. It is not an independent row disposition and does not change the 348-row response template or its Pending overall state.
- The e3 reviewer disposition does not transfer to 2cf0a99. Independent candidate review remains required; T168 stays open.

## Files

- `clipboard-evidence-manifest.json` — exact candidate, APK/source/controller hashes, device identities, six receipt digests and cleanup state.
- `clipboard-observation-*.json` — six sanitized receipts with synthetic run IDs, observer metadata and lifecycle outcomes; no clipboard text.
- `SHA256SUMS.txt` — hashes for all files in this supplement except the checksum file itself.
