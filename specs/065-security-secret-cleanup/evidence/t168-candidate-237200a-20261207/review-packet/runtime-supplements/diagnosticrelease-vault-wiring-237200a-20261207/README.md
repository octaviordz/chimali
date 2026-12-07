# Diagnostic-release vault and clipboard wiring — candidate 237200a

This supplement records the candidate-bound `diagnosticRelease` instrumentation run for `U-APP-DIAGNOSTIC-VAULT-R8-001` and `U-APP-CLIPBOARD-DI-001`. It corrects the packet mapping gap: the canonical capture’s `shrunkDebug` report is not evidence for the `diagnosticRelease`-only R8 rule.

`VaultPasskeyWiringTest` passed **5/5** on the physical Xiaomi Mi A2/API 29 and **5/5** on AOSP ATD/API 35. The focused test includes diagnostic graph initialization, the vault R8 reachability seam, vault/passkey graph separation and persistence, synthetic deletion, and clipboard production binding/module-order resolution. Exact source, APK, R8 output, device, report, and capture bindings are in `evidence-manifest.json`.

The isolated target/test package IDs are `com.chimali.diagnosticrelease` and `com.chimali.diagnosticrelease.test`. Both were absent before and after each run. The Mi A2’s unrelated pre-existing `com.chimali.diagnosticrelease.t122probe` package was preserved.

**Limits:** this variant is non-debuggable and R8-minified, but uses `devRelease` signing and diagnostic-only keep rules. It does not prove production signing/R8, clipboard data lifecycle or cleanup, heap/provider/native/WAL/physical-media erasure, hosted integration, or release readiness. The evidence is author-generated and needs independent reassessment.
