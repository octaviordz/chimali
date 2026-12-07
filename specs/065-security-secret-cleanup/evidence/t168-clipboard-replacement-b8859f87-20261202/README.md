# T168 Clipboard Replacement/Ownership Skip — Candidate `b8859f87`

Date: 2026-12-02

## Candidate and APK identity

- Candidate commit/tree: `b8859f87c101eb07edc8a6412166fadab1ec0e35` / `21a4afea277fba8833bb51625c66d135eed7beea`.
- Device: physical Xiaomi Mi A2, Android 10/API 29, serial `2ac6876`.
- Target APK SHA-256: `9034061628157455735bbcbf108bb0effaa9d17dff4ffd0f5f79b12cd64600db`.
- Observer/test APK SHA-256: `9bbd703ad6f4ebddc134e42c82b106d3daee715caabe407df2f43f374cc71890`.
- APK hashes match the previously verified exact-candidate `clipboardAudit` artifacts. Both isolated packages were uninstalled after the runs and synthetic cleanup.
- Device test script hash: `run-clipboard-observation.ps1` SHA-256 `b2efd4b0c0ac0360abfa892a851c6bb5d5604544439903a960e3205d7c489a4c`.
- Classifier hash for corrected runs: `clipboard-observation-classification.ps1` SHA-256 `3b65d7522d59cadb2cbf20cc692d6041238853827120f9132ed5c1bc548d87dc`. This post-candidate harness update is separately recorded in the working source; it did not change either APK.
- Current working-tree classifier SHA-256: 375ba6478be0b22e207c16f59cc67dc0c08444cc779242bc8b2c4a22b5f06f0f; it adds an explicit negative self-check for ownership-unavailable while the observer still sees Chimali's marker. Classification, timing and post-termination self-checks passed. The physical JSONs retain the classifier hash used for their runs above.

## Physical outcome

Run `t168b8859api29replace20261202c` copied a synthetic sensitive clip, then the observer replaced it with a different synthetic sensitive clip before the scheduled 30-second callback. The observer confirmed `replaced` before the callback. The target callback ran after the deadline, but returned `SkippedOwnershipUnavailable` and recorded no clear attempt. The independent observer still classified the replacement as `replaced` with `sensitiveFlag=true` after the callback. The corrected harness reported **Passed with limitation (ownership unavailable; automatic cleanup skipped and replacement remained)**.

The result supports the fail-safe behavior when ownership is unreadable: the app skipped automatic clearing and the later clipboard entry remained. It does not show that the target itself read and recognized the replacement; the target reported ownership unavailable. It also does not remove the inherent race between an ownership check and the platform clear request, or establish behavior on other APIs/OEMs or production R8/signing.

Two corrected runs produced the same outcome (`...replace20261202b` and `...replace20261202c`). The earlier `...replace20261202` run has status **Failed** because the original harness accepted `SkippedReplaced` but omitted the valid `SkippedOwnershipUnavailable` + observer `replaced` case. The underlying app/observer outcome was the same. The classifier now accepts ownership-unavailable only when the independent observer confirms `replaced`; marker-match remains a failure. Its classification, timing and post-termination self-checks passed after the change.

## Synthetic cleanup receipt

After the final run, the observer performed a separate ownership-checked cleanup of the known synthetic replacement. `clipboard-observer-cleanup-receipt-api29.json` records `clear-request-submitted` followed by `absent`. No clipboard text is included. Both test packages were then uninstalled and verified absent.

## Scope

This is one-device/API 29 evidence for the replacement and unreadable-ownership path using a debuggable, unminified, debug-signed test target and synthetic clipboard data. It is not evidence of production signing/R8, clipboard history/sync erasure, process-death cleanup, another API/OEM, or release readiness. Independent candidate-specific disposition remains required for the clipboard target/controller rows; the original reviewer CSV and Pending disposition remain unchanged.

