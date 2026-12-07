# T168 Candidate-Bound Clipboard Lifecycle Evidence — b8859f87

Date: 2026-12-02

## Identity and procedure

- Candidate commit: `b8859f87c101eb07edc8a6412166fadab1ec0e35`
- Candidate tree: `21a4afea277fba8833bb51625c66d135eed7beea`
- Device: physical Xiaomi Mi A2 (`jasmine_sprout`), Android 10 / API 29, serial `2ac6876`.
- Build: exact-candidate `clipboardAudit` target and instrumentation APK; debuggable, unminified, debug-signed.
- Test data: synthetic sensitive marker only; observer exports metadata/classification and never clipboard text.
- APK SHA-256: target `9034061628157455735bbcbf108bb0effaa9d17dff4ffd0f5f79b12cd64600db`; observer/test `9bbd703ad6f4ebddc134e42c82b106d3daee715caabe407df2f43f374cc71890`.

Candidate source SHA-256:

- `AndroidClipboardManagerService.kt`: `2dd6dbc9085ceb4625a9587779dd329b1f3fa5e01ae389c8532fe8b97eb38f8d`.
- `ClipboardModule.kt`: `6c73163c1b3a6b74ef5a3206da4f64d0e276e685174a5780cfef2c57f698f647`.
- `ClipboardTargetCopyActivity.kt`: `069d80cabe960d3d7c5db795bfd74e4138291169eb0231899c562ddb25d0ee66`.
- `ClipboardObserverActivity.java`: `acd092ba8fb10c85044f437af9315ee51908e06f0b82c687f27f67b2ac4af699`.
- `ClipboardObserverIsolationTest.kt`: `28ee68d4e452171803b50b4a68357279c2f1a9a13409514bb43e652763a877f2`.
- `run-clipboard-observation.ps1`: `b2efd4b0c0ac0360abfa892a851c6bb5d5604544439903a960e3205d7c489a4c`.
- `clipboard-observation-classification.ps1`: `c9daf647f28aa64781e24ccf430f4445297f8f84591b416b16a153cb1b63713b`.

## Scheduled cleanup while the app remains alive

Run `t168b8859api29scheduled20261202` copied the synthetic clip with metadata confirmed. The target remained alive through the scheduled callback. The app recorded `ClearRequestSubmitted` 37 ms after the 30-second deadline; its readable ownership check preceded the clear request. The separate observer then classified the clip as `absent` 635 ms later. Controller status: **Passed (scheduled cleanup request observed; clipboard independently observed as absent)**. JSON SHA-256: `798cb83364db4cf421e3c9b071ad77e72f1b85a3781f3ffe603527c030698d24`.

## Force-stop before the scheduled callback

Run `t168b8859api29force20261202b` terminated the target with `am force-stop`. The harness confirmed the target process was absent. After 31,008 ms post-stop (31,921 ms after publication), the observer still saw `marker-match` with `sensitiveFlag=true`; the target had no terminal cleanup outcome. Controller status: **Unverified (force-stop; no terminal cleanup outcome observed)**. This is not an automatic-cleanup pass. The separate observer then submitted an ownership-checked clear request and observed absence. JSON SHA-256: `65809ad7581fbea91cb68dde5676b5f569f380337ca0282a85f05c63a624e6ab`.

Both isolated audit packages were uninstalled and verified absent after the runs. Together, these two runs show the scheduled best-effort cleanup works when the target process remains runnable and cannot execute or report after force-stop. The force-stop result documents a process-lifecycle limitation; it does not establish guaranteed removal or clipboard-history erasure. Scope is one physical API 29 device and one run per scenario, debug/test-only signing, synthetic data. No production R8/signing, API 35/OEM, lock-screen, TalkBack, or other clipboard destination claim.

## Review status

This implementation-authored supplement postdates the prior review. Request independent row disposition using `independent-review-handoff.md`; keep the original reviewer CSV/disposition unchanged. T168 remains open.
