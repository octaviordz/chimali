# T168 candidate evidence — 9321715 (2026-12-05)

## Exact identities

- Candidate commit: `93217150a2639b59cfc425922eb9e28996c28bf0`
- Candidate tree: `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`
- Candidate capture: `1d32ed62-c8db-4f5b-a3f6-c4ebd9fe683d`
- Trusted harness: `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / tree `324b3a72d6701e425d8b827b458e393de64abfd4`
- Original protected target: `f1fd56baf8641cea99edc7fafa8725fdda21044c` / tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`
- Published transformed target: `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`, AGP `9.5.1`
- Published target run: `5826020c-430c-4dc2-82cd-3bee8014a5ae`

## Results

The candidate capture ran on API 35 ATD and completed with required tests passing. The canonical comparison against the accepted, published transformed target passed: floors, compatibility, and regression all passed; repository instruction coverage was `68.325%`. The verifier decision is explicitly `TransformedTargetComparisonOnly`, `promotion_eligible=false`, with integration `Unverified` and publication `Pending`.

The exact-candidate report `candidate-run/1d32ed62-c8db-4f5b-a3f6-c4ebd9fe683d/reports/tests/feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml` contains the new `successful delete erases and removes listed item when reload fails` regression as passed (the 20-case suite has zero failures, errors, or skips).

The capture also retained the known post-workload cleanup warning: `run-as: unknown package: com.chimali.fido2.test`. Do not claim cleanup of that temporary filter file was confirmed.

## Candidate-specific runtime evidence

- heap-api29-20261205/: five successful exact-candidate synthetic heap cohorts on the physical Mi A2/API 29, with 20 HPROFs analyzed. Positive control rooted in every dump; no strongly rooted target marker at disposal/deletion or terminal checkpoints. Unrooted hits remain.
- heap-api35-20261205/: four successful synthetic cohorts (vault deletion, passkey, vault detail, password/card) across 15 checkpoints on API 35 ATD. Passkey attempts 1 and 2 crashed during startup; retry 3 passed. Mnemonic disposal remains incomplete.
- `clipboard-api29-20261205/`: exact-candidate scheduled cleanup, ordinary process termination, force-stop, and clipboard-replacement observations on the physical Mi A2/API 29. Scheduled cleanup was observed absent; process termination left the synthetic marker past 30 seconds; force-stop cleanup remains Unverified; replacement safely skipped automatic clearing when ownership was unavailable, and the observer later cleared its synthetic marker.
- `clipboard-api35-attempt-20261205/`, `clipboard-api35-retry-20261205/`, and `clipboard-api35-retry2-20261205/`: three earlier API 35 ATD attempts that did not produce valid target publication receipts. The first target activity ANR'd and observer instrumentation crashed; its metadata-only absence observation and failed ownership-checked retry do not establish publication or final cleanup. The second failed before target launch because observer instrumentation could not attach and timed out; its record reports no marker needed cleanup and controller cleanup succeeded. The third failed at private-token handoff while Android package/activity services were unavailable, before any token or clipboard operation; controller cleanup was incomplete, but both audit packages were later uninstalled after services recovered. A focused instrumentation probe also crashed at target startup.
- `clipboard-api35-retry3-20261205/`: exact-candidate scheduled-attempt retry passed on the API 35 ATD. The controller observed `ClearRequestSubmitted`, verified timing, and an independent observer found the synthetic marker absent.
- `clipboard-api35-process-termination-20261205/`: exact-candidate `am kill` run observed `marker-match` with `sensitiveFlag=true` after the scheduled deadline. Outcome is `Observed`; ownership-checked observer cleanup verified absence.
- `clipboard-api35-process-death-20261205/`: exact-candidate force-stop run observed `marker-match` with `sensitiveFlag=true`, but no terminal cleanup outcome was observable; outcome remains `Unverified`. Ownership-checked observer cleanup verified absence.
- `clipboard-api35-app-switch-20261205/`: target backgrounding was confirmed and the observer found the marker, but no scheduled deadline or terminal cleanup outcome was observed; outcome remains `Unverified`. Ownership-checked observer cleanup verified absence.
- `clipboard-api35-app-switch-retry2-20261205/`: app-switch safe-skip retry Passed. The target reported `SkippedOwnershipUnavailable` while backgrounded; the observer found the marker still present, then ownership-checked cleanup verified absence.
- `clipboard-api35-clipboard-replaced-20261205/` and `clipboard-api35-clipboard-replaced-retry2-20261205/`: the old controller labeled both runs `Failed` because no terminal target receipt arrived. The receipt confirms metadata publication and replacement observation, but has no target cleanup outcome or terminal timing; do not infer product behavior failure from those old classifications.
- `clipboard-api35-clipboard-replaced-retry3-20261205/`: rerun with the corrected controller. It records `Unverified` because there was no target terminal receipt or complete timing; the independent observer confirmed the synthetic replacement remained and verified ownership-checked cleanup. No automatic cleanup result is inferred.
- The controller correction classifies a missing `clipboard-replaced` terminal receipt as `Unverified`; the classifier and synthetic controller suite now cover that case. Original runs retain the original controller and classifier hashes. The corrected retry 3 records its own controller/classifier hashes in `clipboard-api35-evidence-manifest.json`.
- All eight completed API 35 runs removed both disposable packages and verified their absence. They are limited to synthetic cases on one AOSP ATD emulator; the generic JSON `executionMode=physical-device` field is not a hardware classification. Other API 35 OEMs and production behavior remain unverified.
- `clipboard-api35-evidence-manifest.json` summarizes all eight completed receipts, per-run controller/classifier hashes, outcomes, package cleanup and scope limits.
- Raw HPROFs, marker dictionaries, capture summaries and controller output remain outside Git in restricted local directories. The included evidence is sanitized. API 35 heap coverage is limited to four synthetic cohorts on one emulator; mnemonic disposal remains incomplete. API 35 clipboard evidence includes scheduled cleanup, ordinary termination, force-stop, two app-switch attempts, and three replacement attempts with distinct Passed / Observed / Unverified outcomes. Production R8/signing, other OEMs, native/provider/storage erasure and hosted integration remain unverified.

## Scope and open items

The change after candidate `2cf0a99` is the VaultViewModel deleted-item owner cleanup and its regression test. The previous 2cf0a99 independent-review response, clipboard observations, and heap observations are not dispositions or exact-candidate runtime/heap evidence for this tree. No dispositions carry forward. This evidence set does not establish production signing/R8, hosted integration, live HID, physical device or OEM behavior, or native/provider/storage erasure. T168 remains open pending a new candidate-specific independent review and remaining evidence/gates.

The `published-target-readback/` files are a copy of the accepted target bundle/readback from the earlier packet; the publication identity and bundle digest are unchanged.

## Provider review navigation

`t168-master-seed-provider-evidence-navigation-9321715.md` maps the exact candidate interface, its single production implementation, the 17-case candidate-run host report, and the partial API 29 mnemonic heap cohort for `U-SEC-MASTER-SEED-PROVIDER-API-001`. It is author-prepared navigation only; the row remains blank for reviewer disposition, the API 35 mnemonic cohort is incomplete, and no broad provider/native erasure claim is made.
