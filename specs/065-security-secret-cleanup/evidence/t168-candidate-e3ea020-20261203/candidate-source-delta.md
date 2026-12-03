# Candidate source delta — 9ff951cd to e3ea020

Comparison:

- Prior candidate: `9ff951cd194e9883a97ab763e7f89abd9a3bc3e9` / tree `f22c9ac3bc5a7dded22b2fc1c13273d9eaf77a1c`
- Refreshed candidate: `e3ea020ad9e2610af0a0d21e9754615f0ec18751` / tree `53b4aa7e157181780fe75cd285e9dd16c8838448`

The application/build source comparison (`app/src`, `core`, `feature`, `macrobenchmark`, `tools`, `gradle`, settings and root build scripts) has one changed path: `app/proguard-rules-diagnostic-vault.pro`. No application Kotlin source, test source, coverage collector, or trusted coverage harness code changed between these commits. The changed ProGuard file is loaded only by `diagnosticRelease`; ordinary `release` retains its prior configuration.

The e3 candidate source inventory adds this file as a candidate-only review row and refreshes the complete 347-row template. The refreshed 348-row template has 345 unchanged source paths, two removed historical paths, and the new diagnostic configuration row. The exact removed paths are in `crosswalk-summary.json`.

The candidate coverage capture and canonical comparison have now been rerun on exact e3 and are documented in `coverage-comparison.md`. The new `heap-api29-api35-20261203/` supplement also contains ten exact-e3 synthetic heap runs and 40 sanitized checkpoint analyses. Runtime captures remain bound to 9ff951cd; those prior results are not transferred. The independent reviewer must decide, row by row, whether each prior runtime artifact or candidate-bound heap result applies to e3.
