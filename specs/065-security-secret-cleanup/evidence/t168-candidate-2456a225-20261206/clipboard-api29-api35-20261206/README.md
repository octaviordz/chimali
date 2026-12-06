# T168 candidate 2456a225 clipboard evidence: API 29 and API 35

**Candidate:** `2456a2254ef597ccd63e5e34af9626a04c869720`
**Tree:** `a546944d4dbb5a92c428271ab05e4ab98bbc108f`
**Capture date:** 2026-12-06
**Disposition:** Candidate-bound synthetic observations for independent review; T168 remains open.

## Scope and provenance

Eleven isolated `clipboardAudit` runs used synthetic markers only on the physical Mi A2/API 29 and Android Test Orchestrator API 35 ATD. The target and observer were separate packages. Raw controller outputs remain at `D:\temp\SEC065-clipboard-candidate-2456a225-20261206` under a restricted ACL; the copied JSON records contain run metadata and classifications, not clipboard text or synthetic marker values. Both audit packages were uninstalled from both devices and package absence was verified.

## Results

| API / device | Scenario | Result | Observation | Timing | Observer cleanup |
|---|---|---|---|---|---|
| API 29 Mi A2 | app-switch (2456_api29_app_switch_20261206) | Passed (background ownership unavailable; automatic cleanup safely skipped) | marker-match / sensitive=True | Verified | clear-request-submitted / absent |
| API 29 Mi A2 | process-death (2456_api29_force_stop_20261206) | Unverified (force-stop; no terminal cleanup outcome observed; clipboard independently observed as marker-match) | marker-match / sensitive=True | unavailable | clear-request-submitted / absent |
| API 29 Mi A2 | process-termination (2456_api29_process_termination_20261206) | Observed (ordinary process terminated; clipboard independently observed as marker-match after scheduled deadline) | marker-match / sensitive=True | Verified | clear-request-submitted / absent |
| API 29 Mi A2 | clipboard-replaced (2456_api29_replaced_20261206) | Passed (replacement independently observed; automatic cleanup safely skipped because ownership was unavailable) | replaced / sensitive=True | Verified | clear-request-submitted / absent |
| API 29 Mi A2 | scheduled-attempt (2456_api29_scheduled_20261206) | Passed (scheduled cleanup request observed; clipboard independently observed as absent) | absent / sensitive=None | Verified | None / None |
| API 35 Android ATD built for x86_64 | app-switch (2456_api35_app_switch_20261206) | Passed (background ownership unavailable; automatic cleanup safely skipped) | marker-match / sensitive=True | Verified | clear-request-submitted / absent |
| API 35 Android ATD built for x86_64 | process-death (2456_api35_force_stop_20261206) | Unverified (force-stop; no terminal cleanup outcome observed; clipboard independently observed as marker-match) | marker-match / sensitive=True | unavailable | clear-request-submitted / absent |
| API 35 Android ATD built for x86_64 | process-termination (2456_api35_process_termination_20261206) | Observed (ordinary process terminated; clipboard independently observed as marker-match after scheduled deadline) | marker-match / sensitive=True | Verified | clear-request-submitted / absent |
| API 35 Android ATD built for x86_64 | clipboard-replaced (2456_api35_replaced_20261206) | Unverified (cleanup execution timing is incomplete; Unverified (clipboard replacement; no cleanup outcome observed)) | replaced / sensitive=True | unverified | clear-request-submitted / absent |
| API 35 Android ATD built for x86_64 | clipboard-replaced (2456_api35_replaced_retry2_20261206) | Passed (replacement independently observed; automatic cleanup safely skipped because ownership was unavailable) | replaced / sensitive=True | Verified | clear-request-submitted / absent |
| API 35 Android ATD built for x86_64 | scheduled-attempt (2456_api35_scheduled_20261206) | Passed (scheduled cleanup request observed; clipboard independently observed as absent) | absent / sensitive=None | Verified | None / None |

## Interpretation and limits

- Scheduled cleanup passed on both devices: the controller recorded the scheduled attempt and the independent observer found the marker absent.
- Ordinary process termination on both devices was `Observed`: the synthetic marker remained after the 30-second deadline. Force-stop on both devices was `Unverified` because the target produced no terminal cleanup outcome; the observer saw the marker in each run.
- App-switching on both devices and clipboard replacement on API 29 plus the successful API 35 retry passed the safe-skip case when ownership was unavailable. The first API 35 replacement run is retained as `Unverified`: its timing and target terminal receipt were incomplete; a subsequent retry passed the scoped safe-skip assertion.
- In interrupted cases, observer cleanup used the ownership check and verified its own cleanup where the observation record shows that outcome. This is distinct from the target application automatic cleanup result.
- Results are limited to the debuggable synthetic audit target, one physical API 29 handset, and one API 35 emulator. They do not establish production signing/R8, OEM-wide behavior, OS clipboard history removal, secure erasure, or unconditional post-termination cleanup.
- The review CSV remains blank. These observations do not change reviewer dispositions or close T168.


The restricted raw directory also contains `audit-package-cleanup.json`, a sanitized receipt showing all four heap/clipboard audit package IDs absent and stopped on both devices after testing. Its digest is bound in `clipboard-evidence-manifest.json`.

## Files

- `clipboard-evidence-manifest.json` — exact candidate, APK/source hashes, device/run identities, classifications, and raw-output hashes.
- `clipboard-observation-*.json` — sanitized per-run records; no synthetic marker values.
- `SHA256SUMS.txt` — packet-level hashes; excludes itself.
