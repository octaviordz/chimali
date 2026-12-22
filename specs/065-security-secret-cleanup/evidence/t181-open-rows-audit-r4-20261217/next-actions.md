# Work ordering for the remaining T181 rows

| Gap category | Rows | Next action |
|---|---:|---|
| `row_specific_runtime_path_unproven` | 29 | For each row, compare its mapped assertion and retained candidate-bound report against the claim; use source-only review only where the claim is structural. If evidence is not sufficient, identify the smallest exact-candidate host/device/heap run that exercises the required path. Do not count suite totals as row evidence. |
| `external_gate_ios` | 2 | Requires an iOS-capable build/runtime and corresponding tests. Keep Unresolved until that environment and evidence are available. |
| `requires_row_specific_devicetest_run` | 2 | Run the named device test with all required Perfetto/physical-peer preconditions. Do not turn skips into passes. |
| `platform_limit_provider_os_ime` | 1 | Requires a separately scoped provider/OS/IME assessment; host tests cannot establish the external behavior. |
| `requires_clipboardaudit_variant_run` | 1 | Complete the minified clipboard variant build/run and independent observation, with safe synthetic-marker cleanup. Prior ADB and Gradle failures mean no current run is claimed. |
| `external_gate_physical_peer` | 1 | Requires a physical BLE peer; emulator or source review cannot substitute. |

The 18-row T188 packet and one-row T181 source-equivalence packet are separate reviewer requests. Use their responses only for their specified register, row and candidate.
