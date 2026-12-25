# T190/T191 — R8 retention proof for diagnosticRelease vault seam and diag-writer keep rules (c90dcff6)

Candidate: c90dcff6 (tree fac6ddcd…). All artifacts produced by the c90 variant builds recorded in
`t181-unresolved-review-triage-20261213/variant-runs/`.

## T190 — USAGE-U-APP-DIAGNOSTIC-VAULT-R8-001

Reviewer ask: "Need mapping or minified vault invocation."

Evidence (this directory):
- `diagnosticRelease-vault-seam-mapping.txt` — identity mappings in
  `app/build/outputs/mapping/diagnosticRelease/mapping.txt` proving the
  `proguard-rules-diagnostic-vault.pro` keep rules retained, under their original names:
  `VaultRepositoryImpl`, `VaultService`, `VaultItem`, `Outcome$Success`, `MasterSeedProvider`.
- `diagnosticRelease-dex-seam-descriptors.txt` — raw dex scan of
  `app-diagnosticRelease.apk`: all five seam class descriptors present in `classes2.dex`
  (and `VaultItem` additionally in `classes.dex`), unobfuscated.

Scope note: this proves the *test-only diagnostic seam* survives R8 in diagnosticRelease.
It does not claim production release retention (the proguard file header states the same).

## T191 — USAGE-U-APP-PROGUARD-DIAG-WRITER-055-001

Reviewer ask: "Inspect actual writer mapping and dispatch."

Evidence (this directory):
- `clipboardAuditMinified-writer-keep-mapping.txt`, `diagnosticRelease-writer-keep-mapping.txt` —
  identity mappings for `LocalCrashReportingLogWriter`, `LogDirectoryProvider`,
  `AndroidLogDirectoryProvider`, `MainActivityKt`, with `logDeniedStartupPermissions`
  retained under its original method name (mapping lines 1382096+).
- Keep rules responsible: `app/proguard-rules.pro` lines 20-32 (kermit `**`, writer contract,
  `logDeniedStartupPermissions` signature keep).
- Dex scan (recorded in run log): all writer descriptors + `logDeniedStartupPermissions` +
  `Lco/touchlab/kermit/` present in `classes2.dex` of BOTH `app-clipboardAuditMinified.apk`
  and `app-diagnosticRelease.apk`.
- Dispatch: the minified run `ConfiguredFidoDiagnosticPrivacyTest
  #configuredFileWriterRotationAndFallbackOmitSyntheticValuesAndFailures` executed 1/1 OK on
  the non-debuggable clipboardAuditMinified package (transcript:
  `../clipboard-runs/` and triage `variant-runs/instrument-clipboardAuditMinified.txt`),
  proving the kept writer is reachable and functional after R8 — not merely present.
