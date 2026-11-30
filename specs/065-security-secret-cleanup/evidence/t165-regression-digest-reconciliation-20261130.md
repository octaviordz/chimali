# T165 regression evidence digest reconciliation

**Date:** 2026-11-30  
**Disposition:** Historical evidence preserved; current document separately identified. No historical status or security outcome is upgraded by this reconciliation.

## Pin and current document

The existing T123 evidence-index entry pinned `evidence/regression.md` to SHA-256 `d755243241355d53d6a15e23eeecb5fef7da6a9998ea8a852e31b00e9aaf999f`. That digest exactly matches the bytes of `evidence/regression.md` at candidate commit `00dfb94b8cbf41214b93302b99f5924e2cc34a38`. Those bytes are retained at [`historical/regression-pre-t163-00dfb94-20261130.md`](historical/regression-pre-t163-00dfb94-20261130.md), and the copied file was hash-verified against the original pin.

After that historical version, T163 added the final T162 pinned-harness comparison subsection to `evidence/regression.md`; T164 added its durable-retention/read-back bullet. These are additive reporting changes. The current `evidence/regression.md` SHA-256 is `54462e14d4176df31522384279dd38246ff506b2e3067956c81346d9ffabdcfe`. Its comparison remains comparison-only and non-promotable, with hosted integration Unverified; the underlying historical claims and outcomes are unchanged.

The evidence index now points the historical T123 claim to the byte-identical archived snapshot with the original `d755243241355d53d6a15e23eeecb5fef7da6a9998ea8a852e31b00e9aaf999f` pin. A separate T165 entry identifies the current `evidence/regression.md` digest and this disposition. The old evidence-validation hash manifest and prior T037 report remain untouched as historical records.

## Revalidation record

The evidence-index validator was rerun after the index reconciliation. Its full output is retained at [`evidence-validation-t165-regression-digest-reconciliation-20261130.md`](evidence-validation-t165-regression-digest-reconciliation-20261130.md). It is a current diagnostic/remediation report, not a T037 pass and not a release acceptance. Any unrelated stale references remain findings; no historical result was silently upgraded.