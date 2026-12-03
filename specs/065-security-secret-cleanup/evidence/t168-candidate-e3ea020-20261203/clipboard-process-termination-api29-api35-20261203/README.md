# T168 exact-candidate clipboard lifecycle observations

## Candidate and capture identity

- Candidate commit: `e3ea020ad9e2610af0a0d21e9754615f0ec18751`
- Candidate tree: `53b4aa7e157181780fe75cd285e9dd16c8838448`
- Scope: isolated synthetic clipboard audit APK, built from the exact candidate source and run on Mi A2/API 29 and Android 15/API 35 ATD.
- Target source: `app/src/clipboardAudit/java/com/chimali/security/ClipboardTargetCopyActivity.kt` (candidate SHA-256 `069d80cabe960d3d7c5db795bfd74e4138291169eb0231899c562ddb25d0ee66`).
- Observer/controller: `tools/security/run-clipboard-observation.ps1` (candidate SHA-256 `d3efa0c05e04939345a75bafa17f566cd6e3de8be5716b44d9a3c2ba91187252`).
- Built target APK SHA-256: `57fe86767436afa834f23a7e2476e0796cffdf8c522b832d635a147cc7cf8511`.
- Built observer test APK SHA-256: `d3a257e03234045518bbcefb4b72355ca81629208fe7f2bee2c3d3891932af3`.

The APKs and raw build outputs are not included in this packet; their hashes are recorded for provenance. Each JSON receipt records only synthetic run IDs, observer classification/metadata, lifecycle outcome, and cleanup status. It does not contain clipboard text or a real credential.

## Results

| Device | Run | Outcome |
| --- | --- | --- |
| Mi A2 / Android 10 / API 29 | `e3-api29-scheduled-attempt-20261203` | Scheduled cleanup was observed; independent observation found the clip absent. `Passed` for this synthetic scheduled-attempt cohort. |
| Android 15 ATD / API 35 | `e3-api35-scheduled-attempt-20261203` | Scheduled cleanup was observed; independent observation found the clip absent. `Passed` for this synthetic scheduled-attempt cohort. |
| Mi A2 / Android 10 / API 29 | `e3-api29-process-term-20261203` | After ordinary background `am kill` and a verified wait past the scheduled deadline, the synthetic marker remained (`marker-match`, `sensitiveFlag=true`). The observer then cleared only the owned synthetic entry and verified it absent. `Observed`, not a cleanup pass. |
| Android 15 ATD / API 35 | `e3-api35-process-term-20261203` | Same outcome: the synthetic marker remained past the deadline after ordinary background process termination; ownership-checked observer cleanup verified absence. `Observed`, not a cleanup pass. |
| Mi A2 / Android 10 / API 29 | `e3-api29-process-death-20261203` | After force-stop, the marker remained. No app terminal cleanup outcome was observable. The observer ownership-checked and removed the synthetic entry. `Unverified`. |
| Android 15 ATD / API 35 | `e3-api35-process-death-20261203` | Same force-stop outcome and limit as API 29. `Unverified`. |

The two ordinary-process-termination observations directly show that in-process scheduled cleanup does not occur after the process is killed, on these tested builds. The scheduled-attempt observations show successful cleanup only while the app process remains available. Force-stop observations are retained as `Unverified` because no target-app terminal outcome was observed; the marker's persistence was observed independently.

## Cleanup and limits

- The observer used an ownership check and cleared only the synthetic entry created by that run; all six receipts record successful synthetic-marker cleanup or that the marker was already absent.
- After capture, both isolated packages (`com.chimali.clipboardaudit` and `com.chimali.clipboardaudit.test`) were uninstalled from both devices. Package absence was verified on 2026-12-03. Current device checks report Mi A2/API 29 screen timeout restored to 30,000 ms; the API 35 ATD timeout is 2,147,483,647 ms.
- Device identity and cleanup are recorded in `clipboard-evidence-manifest.json`. The individual observation JSON format does not include an API/device field, so the run-to-device mapping is capture-operator metadata rather than an independently device-signed receipt.
- These are synthetic `clipboardAudit` runs. They do not establish behavior for production signing/R8, device OEM variants, clipboard history/provider behavior, arbitrary app process death semantics, or real credentials. No secure-erasure claim is made.
- This supplement does not fill reviewer-owned crosswalk dispositions. The independent reviewer must decide applicability to each of the 348 candidate rows; T168 remains open.
