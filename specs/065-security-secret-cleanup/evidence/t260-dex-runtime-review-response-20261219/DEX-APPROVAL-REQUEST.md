# Proposed approval request — offline DEX cross-check

Status: prepared for submission; not approved and not executed.

## Purpose and scope

Request authorization for one read-only inspection of the three DEX files retained in the sealed R8 evidence for candidate `6bc58586fa92ef65ca798495268f2421deab24a5` / tree `eee83212ac76b1727cfa003a169216c8b679cfe0`. The inspection would independently reconcile the historical all-DEX count of zero against the supplemental reported count of 26, then separately inspect the named 17 provider/service classes. The inspection would not build or modify the candidate, access a device, or make a telemetry attribution claim.

## Inputs

Source archive: `t181-production-r8-evidence-6bc58586-r2-20261219.zip`, SHA-256 `ba75ca7335c8c13ae4b338a38fdcdfc84a18c0566eb8b9938628f0a37aab4c7a`. Its inner manifest contains:

| Archive path | Size | SHA-256 |
| --- | ---: | --- |
| `release-dex/classes.dex` | 21,152,320 | `61c8c64ffc6fbc359517cf7dda984b3faec1fa0328d40486cd0449c9c7650fe9` |
| `release-dex/classes2.dex` | 10,840,824 | `d106ddfd5b7933a23d6442b8b2466cbafa2d32f2c2bb9ae60f535b8a2872a3c0` |
| `release-dex/classes3.dex` | 1,341,192 | `0a5ce57a79e16ff668204cbe6252d174338575286e744c6480a58e53a9ee5b56` |

These hashes bind to the archived candidate DEX inputs, with the dirty-worktree provenance limitation already recorded in the R8 packet. No DEX contents were read by the preparation or verification performed for this request.

## Proposed tool and invocation for review

Proposed executable: Android SDK Build Tools `37.0.0` `dexdump.exe`, installed at `C:\Users\octav\AppData\Local\Android\Sdk\build-tools\37.0.0\dexdump.exe`; package revision read from its `source.properties` is `37.0.0`. Executable SHA-256: `f870af85191214f8f59d78e6a27748f00e724bbcce362115347014419969bcce` (verify this value and executable identity again immediately before any authorized run; do not proceed on mismatch). The executable has no embedded Windows file-version metadata.

Proposed arguments, to be approved as an exact set:

```text
dexdump.exe -d <read-only-copy-of-classes.dex>
dexdump.exe -d <read-only-copy-of-classes2.dex>
dexdump.exe -d <read-only-copy-of-classes3.dex>
```

The approved execution must retain the complete raw stdout and stderr for each invocation, exact command line, process exit code, tool and input hashes, UTC start/end times, and any generated analysis tables. A separately reviewed, deterministic report reader must recognize the actual dexdump method-reference syntax and fail closed on malformed output, nonzero exit, missing inputs, or incomplete class coverage. The reader's source and hash must be approved with the tool plan; it must not be substituted or invoked before approval. The result must enumerate each direct `android.util.Log` call site (caller, target method, DEX file, method ID and code-unit offset) and separately report every one of the 17 requested provider/service classes as inspected, absent, or uninspectable.

## Network-denial prerequisite

The prior DEX attempt was stopped by automatic approval review after an unexpected Visual Studio telemetry connection with unknown payload. The sender and payload are still Unverified. This request does not claim that `dexdump` caused the connection.

No approved network-denied runner or enforceable egress-denial receipt is currently available in this workspace. Request the approval authority/environment owner to provide a disposable execution environment with outbound network denied at the environment policy layer, and to approve a harmless controlled-endpoint connectivity probe whose denial can be recorded without changing this machine's firewall or other controls. Retain the environment identity, policy evidence, endpoint, attempt time, result, and enforcement logs. If the authority cannot supply that environment or approve the probe, do not run the inspection.

## Explicit decision requested

Approve or reject the exact executable/hash, three invocations, report-reader source/hash, output set, and network-denied environment/probe described above. Approval must be recorded with its scope and decision before execution. Approval of another tool or command does not apply. Silence, elapsed time, the project owner's instruction to continue, and prior review decisions are not approval.

Until approval and denial evidence are both present, the all-DEX zero and 26 counts remain disputed, the 17-class result remains report-only, and T260/T181/T207 stay open or Unresolved as separately recorded.
