# T179 — c90-bound FIDO2 and macrobenchmark evidence map

Candidate binding: commit `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`,
tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2` (see
`c90-packet/candidate-binding.json` and `c90-packet/assessment/decision.md`).

This artifact reconciles the Feature 065 FIDO2 and macrobenchmark owner rows
against c90-bound evidence. It **does not change any disposition**:
`t179_disposition_effect` is `preserved:<effective_disposition>` for every row.

## Contents

- `t179-c90-fido-macrobenchmark-row-map.csv` — 61 rows: 57 historical FIDO2
  rows + 1 historical macrobenchmark row (prior `Unresolved`), 2 c90-affected
  rows (`U-FIDO-CREDENTIAL-SELECTION-DIALOG-001` still removed → pending
  reassessment; `U-FIDO-HMAC-PROCESSOR-OWNER-001` unchanged accepted), and 1
  related-evidence row (`U-FIDO-AUTHENTICATOR-SELECTION-OWNER-001`,
  `decision_required=false`).
- `generate-row-map.py` — regenerates the CSV from the T177 worklist, the T173
  ownership partition, and the c90 canonical reports. Run from this directory:
  `python generate-row-map.py`.
- `c90-packet/fido2-host/` — all 183 canonical c90 `testAndroidHostTest`
  reports for `feature/fido2` (fido2 host suite 90/90 groups; every report
  shows failures=0/errors=0).
- `c90-packet/fido2-connected/` — canonical c90 `androidMain` connected report:
  27 instrumented suites, all passing on API 35 ATD.
- `c90-packet/` — binding, assessment, `successful-run/summary.md`, and the
  c90 copies of `t168-fido-ownership.md/.csv` and
  `t168-diagnostic-boundaries.md`.
- `prior-8183/` — `t168-fido-ownership.csv`/`.md` (the T173 five-group
  partition: Credential/CTAP/UV 14, Persistence/migration/reset 10,
  Consent/UI 11, Bluetooth/pairing 8, Diagnostics/test infra 18), the T173
  host-test evidence directory, and the T174 diagnostic/benchmark subset
  (perfetto traces intentionally not copied — ~11 MB; they remain in the
  external evidence dir and are hashed in `SHA256SUMS.txt`).

## Method

Each row's `related_test_targets` from `t168-fido-ownership.csv` (or the manual
entries for the three rows outside that partition) was resolved to exact c90
report files by class name; matched suites are listed with
`tests/failures/errors/skipped` counts, and up to 12 keyword-matched testcase
names (cancel/fail/delete/dispose/erase/privacy/redact/ownership/clear/
terminal/replace/stale/late/abandon/custodian/orphan/leak/migration/reset/
consent/deny) are recorded in `c90_key_testcases`. All 60 decision rows bound
at least one c90 report except the macrobenchmark row, which has no c90
benchmark run (recorded as a gap, not a failure).

## Explicitly recorded gaps and limits

- `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001`: no c90
  macrobenchmark execution exists; only prior-candidate T174 evidence
  (API 29 pass with five traces; API 35 ATD `FrameTimingQuery` failure with no
  preserved trace). Disposition stays `Unresolved`.
- `U-FIDO-CREDENTIAL-SELECTION-DIALOG-001`: still removed in c90; proven by
  absence plus green build/tests, pending independent reassessment.
- Diagnostics/test-infrastructure rows share group-level targets; the
  descriptor "CapturedDiagnostics harness users" is recorded as a non-suite
  descriptor, not an unmatched test.
- Rows named `*-DEVICE-TEST` / `*-LOOKUP-TRACE-*` carry an explicit limit:
  their row-specific `androidDeviceTest` class is not enumerated in the
  canonical connected report; bound evidence is the diagnostics host suites
  plus matched instrumented suites.
- No physical BLE/HID peer run, release/R8 build, provider/OS/IME behavior, or
  iOS execution exists in the c90 packet; production owners are separated from
  tests/schemas/removed paths via the `fido_group`/`priority` columns.

## Verification

- `python generate-row-map.py` regenerates the CSV deterministically.
- Evidence paths are relative to this directory; `../t169-c90dcff6-20261212/`
  holds the T177 worklist/reconciliation inputs.
