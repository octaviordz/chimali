# Independent security review instructions — T168 candidate 0de1089

Review the exact candidate `0de10891578078bb1f527f825dcfa5c97d3b78af` / tree `1a6f7faf618622be1eddb57a4f1a0a307ff0ef37` in `README.md`. Verify packet checksums with `verify-packet.py` before review. Record reviewer work in a separate sibling response directory; do not edit this packet or its blank 348-row CSV.

1. Verify the effective 237200aa response and its focused addendum. State which unchanged row dispositions carry forward, change, or remain unsupported by current evidence.
2. Reassess all six affected IDs: `U-PREF-PROTO-SEED-001`, `U-CONSENT-USECASE-001`, `U-CORE-DOMAIN-ERROR-MODEL-001`, `U-CORE-OUTCOME-ERROR-CAUSE-001`, `U-CORE-FUNCTIONAL-CATCHING-001`, and `U-APP-FOREGROUND-SESSION-001`.
3. For `U-APP-FOREGROUND-SESSION-001`, inspect the exact-candidate instrumentation source and report. Limit conclusions to the tested `onStop` cancellation and authenticator-owner preservation behavior; do not infer heap erasure, process-death cleanup, production R8, or broader device behavior.
4. For DomainError and Outcome, inspect whether type-only default stringification prevents implicit message/cause exposure. Separately disposition the remaining public `cause`, `exceptionOrNull()` and `getOrThrow()` access paths; the stringification test does not prove those paths safe.
5. Preserve the recorded runtime/heap, clipboard process-death, signing/R8, hosted integration, device/OEM, provider and release limits. Distinguish source/host-test evidence from runtime or release evidence.
6. Return the completed CSV, disposition, findings and checksums in a separate response folder. The candidate decision is comparison-only and does not authorize integration or release.
