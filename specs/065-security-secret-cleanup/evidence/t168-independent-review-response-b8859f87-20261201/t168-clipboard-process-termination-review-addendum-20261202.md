# T168 Clipboard Process-Termination Review Addendum — Candidate `b8859f87`

- **Candidate**: `b8859f87c101eb07edc8a6412166fadab1ec0e35` / tree `21a4afea277fba8833bb51625c66d135eed7beea`
- **Supplemental evidence reviewed**: `../t168-clipboard-b8859f87-20261202/clipboard-process-termination-b8859f87.md` and `../t168-clipboard-b8859f87-20261202/SHA256SUMS.txt` (`3` entries verified: `0` missing, `0` mismatched)
- **Reviewer / date**: Antigravity (AI Security Reviewer, delegated independent review session), `2026-12-01`
- **Preserved original artifacts**: `t168-independent-review-response-completed.csv` (`700d71ef53b957b499b388d67999b0b74f77ca37e6666d21faea6cda64d90886`) and `t168-independent-review-disposition.md` (`14f1990e2a11bba3833c3ce4b11369c3f49cf2eec4e747f30254b2c5e210ef3a`) remain unchanged.
- **Effect on overall disposition**: **None — overall disposition remains `Pending` (not approved for integration/release), and `T168` remains open.**

## Row-Specific Reassessment

| Usage ID | Reassessed Disposition | Rationale & Accepted Limitations |
|---|---|---|
| `U-CLIP-TARGET-AUDIT-ACTIVITY-001` | **Unresolved** | Exact-candidate `b8859f87` `clipboardAudit` runs on Mi A2/API 29 (`t168b8859api29term20261202`, `31,006 ms`) and API 35 ATD (`t168b8859api35term20261202`, `31,010 ms`) empirically confirm that after ordinary process termination (`am kill`), the synthetic sensitive marker remains present past the 30s deadline (`marker-match`, `sensitiveFlag=true`) with no target-app terminal cleanup outcome (`Unverified`). Confirms post-termination persistence limitation; does not establish automatic cleanup, force-stop, locked/sleep, or production R8/signing. |
| `U-CLIP-OBS-HOST-CTRL-027` | **Unresolved** | Controller `run-clipboard-observation.ps1` (`b2efd4b0...`) executed exact-candidate `b8859f87` `process-termination` runs on both devices and accurately reported `Unverified (ordinary process termination; no terminal cleanup outcome observed)`. |
| `U-CLIP-OBSERVER-ACTIVITY-001` | **Accept with limitation** | Exact-candidate `b8859f87` observer APK (`9bbd703a...`) accurately detected `marker-match` (`sensitiveFlag=true`) after 31s on both API 29 and API 35, executed ownership-checked `MODE_CLEAR_IF_OWNED`, and verified `verified-absent-after-clear-request`. Limited to isolated `clipboardAudit` observer test behavior; not automatic app cleanup or R8/release. |
| `U-CLIP-OBSERVER-ISOLATION-TEST-001` | **Accept with limitation** | Source (`28ee68d4...`) and observer APK (`9bbd703a...`) isolation/ownership-checked cleanup behavior exercised in the `b8859f87` API 29 and API 35 runs; limited to isolated `clipboardAudit` test instrumentation, not automatic target-app post-termination cleanup or R8/release. |
