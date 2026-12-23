# T207 candidate-specific evidence mapping overlay

This additive overlay applies only to `USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001` at candidate `6bc58586fa92ef65ca798495268f2421deab24a5` / tree `eee83212ac76b1727cfa003a169216c8b679cfe0`. It supplements the preserved baseline ledger and does not change historical candidate rows.

| Evidence category | Candidate-bound record | Evidentiary status |
| --- | --- | --- |
| Keep rules and retained R8 excerpts | `feature/fido2/proguard-rules.pro`; R8 configuration, mapping and usage excerpts in the sealed R8 packet (`ba75ca7335c8c13ae4b338a38fdcdfc84a18c0566eb8b9938628f0a37aab4c7a`) | Static evidence only. The producing worktree was dirty; only the enumerated build inputs are asserted to match the candidate. No production release APK was assembled, signed or installed. |
| Original all-DEX result | Original R8 report and script, preserved in the R8 packet | Reported `0`, but disputed and unreliable: its text filter searches for `Landroid/util/Log;->`, while the cited dexdump fixture uses `Landroid/util/Log;.`, stderr is suppressed, and native exit status is unchecked. This identifies a plausible false-negative mechanism; it does not prove the original invocation's exact output or sole failure cause. |
| Supplemental all-DEX result | Offline parser supplement and 26-row reported call-site table preserved in the packet inputs | Reported `26` (3/23/0 by DEX), not independently verified. The table reproduces the supplemental report and is not a binary-level cross-check. Do not accept either `0` or `26` as the reconciled count. |
| Provider/service class subset | Report comparison covering 17 named descriptors in the R8 summary and supplemental JSON | The sets match and both reports say zero direct calls; this is report agreement only. It does not independently establish the DEX instructions contain no calls in those classes. |
| Test-source presence | `CredentialCryptoProviderTest.kt`, candidate Git blob `3d081bcffc2985f4e6b220f14b908a3dc4768f6a` | Source exists and contains three synthetic provider-service tests (ES256, Ed25519 and ML-DSA-65). It constructs a `BouncyCastleProvider` directly and does not prove production global provider registration, priority or restoration. Source presence is not execution. |
| Candidate-bound release runtime | No signed/installed production-equivalent release artifact or executed reflective crypto test is included for this candidate | Not performed. The later `47361726` local-key runtime belongs to a different candidate and cannot fill this evidence row. |

## Candidate-specific disposition

T207 reviewer disposition: **Unresolved**. The mapping language now distinguishes the six evidence categories above, but the evidence mapping is not complete until the DEX count and provider subset receive an approved independent cross-check and the exact-candidate release-runtime evidence is available. The DEX count, telemetry attribution, and T181 technical disposition remain separate decisions.

The reviewer response that supports this overlay is preserved at `review-response.csv` and `TA-t260-dex-runtime-review-20261219.zip`. See `T206-VERIFICATION.md` and `CURRENT-PREREQUISITES.md` for verification and remaining gates.
