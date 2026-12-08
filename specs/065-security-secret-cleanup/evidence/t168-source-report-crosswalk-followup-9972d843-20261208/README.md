# T168 candidate 9972d843 source/report crosswalk follow-up

This supplement attributes passing reports in the sealed canonical capture `e61b16ac-2fe0-45f9-8a40-47d6dd4c3166` to ten owner rows that the prior d441834 response recorded with `matching_suite_count=0`. It binds each candidate owner source, test source, exact report digest, counters, and relevant test cases to candidate `9972d843a02d1f924519e8c8f5875feb67ea22d6` / tree `e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b`.

Rows covered: `U-APP-STARTUP-PERMISSION-LOG-001`, `U-CONSENT-USECASE-001`, `U-FIDO-DB-SCHEMA-001`, `U-FIDO-LOG-WRITER-001`, `U-FIDO-PAIRED-ALIAS-REPOSITORY-CONTRACT-001`, `U-FIDO-PERF-DIRECT-LOG-OWNER-001`, `U-FIDO-PERF-DIRECT-LOG-PROFILER-001`, `U-FIDO-RP-REPOSITORY-INTERFACE-OWNER-CONTRACT-001`, `U-FIDO-WARMUP-LOG-001`, and `U-SEC065-VAULT-009-CUSTOM-FIELD`.

The crosswalk is attribution evidence only. It does not assign a reviewer disposition or change any response CSV. The reviewer must decide whether each test's assertions support the row's security claim. JVM-host reports do not establish Android runtime, heap/native/provider/OS retention, WAL/media erasure, production R8/signing, or real-secret behavior. The MainActivity permission diagnostic test is from `shrunkDebug` and does not establish production R8 behavior.

Run `python verify-crosswalk.py` from this directory. The verifier checks candidate/tree/source blobs, prior-row status, each mapped test case and report digest, report membership in the sealed packet manifest, and this supplement's SHA-256 manifest.
