# T181 — unresolved T180 review triage (c90dcff6, 2026-12-13)

Triage of the **83 `Unresolved`** rows in the received T180 independent
review (`../t180-independent-review-response-c90dcff6-20261213/`). The
reviewer returned **0 confirmed defects**; every Unresolved row is
missing/insufficient evidence for a row-specific claim, not a demonstrated
behavior defect. This artifact maps each row to its gap category and the
applicable owner/inventory decision, records what evidence now exists,
and lists what still requires new runs or external gates.

## Files

- `t181-unresolved-triage.csv` — 83 rows: review_item_id, usage_id,
  source_path, source status, flags, prior/effective disposition,
  `gap_category`, reviewer-stated gap and limitation text, and
  `triage_status=open_pending_reassessment_or_new_evidence`.
- `no-references-c90dcff6.md` — candidate-bound grep artifact proving
  **zero qualified references** at `c90dcff6` for all 7 removed
  Passkey/dialog symbols (source scope only; docs/specs/evidence excluded).

## Gap categories (83 rows)

| Rows | Category | What is needed |
|---|---|---|
| 48 | `row_specific_runtime_path_unproven` | Row-specific runtime/device path evidence beyond group suite results, or explicit accepted limitation |
| 9 | `requires_row_specific_devicetest_run` | The named `androidDeviceTest` class is not enumerated in the canonical connected report — needs a c90-bound device run |
| 5 | `requires_clipboardaudit_variant_run` | c90 `clipboardAudit`/minified-audit variant build+run (manifest merger, audit Application) |
| 4 | `requires_diagnostic_variant_run` | c90 `diagnosticDebug`/`diagnosticRelease` execution |
| 4 | `removal_no_references_artifact_now_available` | **Evidence now supplied** by `no-references-c90dcff6.md`; needs reviewer reassessment |
| 2 | `requires_release_or_minified_run` | c90 shrunk/diagnostic-minified artifact verification |
| 2 | `changed_source_device_rendering_gap` | `U-APP-NAV-PREFERENCES-001`, `U-APP-ROUTING-PROJECTION-001` — host tests bound; device rendering not separately run |
| 2 | `external_gate_ios` | No iOS toolchain exists in any packet — permanent external gate |
| 1 | `requires_c90_benchmark_run` | Macrobenchmark row — c90 benchmark run or continued prior-candidate limitation |
| 1 | `external_gate_physical_peer` | `U-FIDO-HMAC-PROCESSOR-OWNER-001` — hardware authenticator HMAC path |
| 1 | `platform_limit_provider_os_ime` | Static proguard row; provider/OS/IME scope limit |
| 1 | `host_scope_limitation_api_lifecycle` | `U-SEC-HDK-MANAGER-API-001` — API lifecycle/error mapping beyond type-ownership tests |
| 1 | `row_specific_unit_assertion_gap` | `U-VAULT-COMMAND-OWNER-001` — direct VaultCommand unit assertions not enumerated |
| 1 | `requires_device_clipboard_observation` | `U-VAULT-PASSWORD-DETAIL-COPY-001` — on-device clipboard contents not dumped |
| 1 | `requires_device_rendering_screenshot` | `U-VAULT-SAVE-ERROR-TEXT-001` — rendered string not screenshot-proven |

## What was done now

- Every Unresolved row mapped to its owner/inventory decision context
  (usage vs inventory, source status, prior/effective disposition preserved).
- Confirmed defects: **none** — no remediation required.
- Supplied the missing "no dedicated no-references artifact" evidence for
  the 4 removal rows flagged by the reviewer (`U-CORE-PASSKEY-REPOSITORY-API-001`,
  `U-CORE-PASSKEY-SERVICE-API-001`, `U-CORE-PASSKEY-USECASE-API-001`,
  `U-FIDO-CREDENTIAL-SELECTION-DIALOG-001`) plus the other removed
  Passkey model/valueobject/test symbols — all show zero qualified
  candidate-source references at c90.
- Unavailable evidence (device runs, variant builds, iOS, physical peers,
  heap) and external release gates remain **explicitly open** — nothing is
  represented as passing.

## What remains for T181 completion

1. Independent reassessment of the 4 removal rows against
   `no-references-c90dcff6.md`.
2. Optional new c90-bound runs for the variant/device/benchmark gaps
   (diagnosticDebug/Release, clipboardAudit(+minified), 9 enumerated
   androidDeviceTest classes, macrobenchmark, vault device observations).
3. External gates (iOS, physical BLE/HID, release/R8, provider/OS/IME,
   heap coverage) stay open regardless.

T181 remains open pending reassessment and/or the bounded runs above.
