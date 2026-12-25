# DEX discrepancy investigation and execution blocker

## Exact inputs

Candidate `6bc58586fa92ef65ca798495268f2421deab24a5` / tree `eee83212ac76b1727cfa003a169216c8b679cfe0`. The sealed primary R8 ZIP SHA-256 is `ba75ca7335c8c13ae4b338a38fdcdfc84a18c0566eb8b9938628f0a37aab4c7a`; CRC and all 15 manifest entries pass. DEX hashes are recorded in `mapping-correction.md` and each row of `reported-direct-log-call-sites.csv`.

## Original scan semantics (static source inspection only)

The sealed `verify-r8-packet.ps1` invokes `dexdump -f` and `dexdump -d` separately for each DEX. For disassembly it redirects stderr to `$null` and applies PowerShell `Select-String -SimpleMatch 'Landroid/util/Log;->'`. It retains no raw stdout/stderr and does not inspect `$LASTEXITCODE`. The report only retains a human-readable zero summary.

AOSP's checked-in dexdump fixture uses `Landroid/util/Log;.d:` (dot after the owner descriptor), not `Landroid/util/Log;->`. The original literal search therefore has a concrete false-negative mechanism. Suppressed stderr and ignored native exit codes also leave failure/partial-output possibilities. The exact SDK 37.0.0 stdout/stderr and exit status from the historical run were not retained. Therefore the original all-DEX zero is unreliable evidence; this does not establish the replacement count.

## Supplemental report (not independently confirmed)

The retained offline parser report says it structurally parsed the three hashed inputs and found 26 decoded direct invoke instructions targeting `android.util.Log`:

| DEX | Method-ID references reported | Invoke instructions reported |
| --- | ---: | ---: |
| `classes.dex` | 2 | 3 |
| `classes2.dex` | 5 | 23 |
| `classes3.dex` | 0 | 0 |
| **Total** | **7** | **26** |

A method-ID reference is not itself an executed instruction; the parser reports both separately. The per-call target method, caller method, method ID, opcode, DEX input hash, and code-unit offset are transcribed from the sealed JSON into `reported-direct-log-call-sites.csv`. `hs->invoke` remains ambiguously mapped. The report's custom decoder and fixtures were not independently cross-checked by this session or by a second DEX implementation.

## Provider/service subset

The 17 keep-rule names equal the 17 descriptor names reported by the original summary and supplemental JSON; all are reported in `classes3.dex`. The reports both say zero direct Log calls in this subset. `provider-service-set-reconciliation.csv` performs only a text/JSON set comparison. Because the original `;->` filter is flawed and the custom parser is not independently validated, the subset count remains unverified. Class descriptor retention, a method reference, a decoded invoke instruction, indirect/reflected calls, runtime reachability, payload content, and provider operation are distinct claims.

## Why no independent DEX cross-check was run

The previous attempt was stopped by automatic approval review after an unexpected Visual Studio telemetry endpoint connection with unknown payload. The current reviewer instruction and user-provided continuation task explicitly prohibit running a DEX tool or substitute parser without applicable approval and demonstrated network denial, and prohibit indirect invocation to bypass review. No such approval or per-run network-denial proof is available in this session. Therefore no DEX binary was opened by a parser or disassembler and no cross-check was performed. This is the exact blocker; both counts remain disputed/unverified.

An approved future run should use the same three sealed DEX hashes, a pinned independently validated implementation, no shell startup profile, disposable isolated environment with outbound network denied and evidenced, no IDE/Gradle/coverage process, and capture tool/dependency hashes, exact arguments, stdout, stderr, process exit status, offsets, caller and target method IDs, and output hashes. Preserve the original reports unchanged and have the applicable reviewer/approval mechanism approve the method before execution.
