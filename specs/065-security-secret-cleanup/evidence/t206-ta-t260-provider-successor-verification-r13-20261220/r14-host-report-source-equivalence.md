# R14 source-equivalent host reports for active candidate 0083

Date: 2026-12-20

## Finding

Four retained c90 `testAndroidHostTest` XML reports exercise test source blobs that are byte-identical to the corresponding sources in active candidate `0083f39dbed8e97ce46216a518c3b9829a1fa10d` / tree `8c2c7f96c1785a25970fbe778199ecb56476cfd0`. The reports record 72 tests total, zero failures, zero errors and zero skips. Their exact report hashes, c90 run identity and Git blob bindings are recorded in `r14-host-report-source-equivalence.csv`.

This supports a source-equivalent host-test claim for those exact test files and assertions. It is not an execution of candidate 0083, does not bind the c90 compiled binaries to 0083, and does not establish release/R8 runtime behavior, DEX contents or counts, logging destinations, device behavior, or T181/T207 closure. The reports remain tied to c90 run `2f69a7b6-cbea-4474-8517-26c08c0059a8` and candidate `c90dcff66996510ae0f74a2b2fbf94654fe0fc55` / tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`.

`FidoBleLifecycleTest.xml` is explicitly excluded: its c90 source blob `cdf54db8e1876cbba09bc76dcda66f419f47684e` differs from active 0083 blob `5630f67930835729ada4464e9353aeffa87dac8f`, so the 17/17 c90 result is not transferable.

## Integrity and provenance limits

- The c90 packet binding identifies run `2f69a7b6-cbea-4474-8517-26c08c0059a8` and states that its `fido2-host` directory contains all 183 canonical host reports.
- Report SHA-256 values were recomputed from the retained c90 XML files and recorded in the CSV.
- Active-candidate and c90 test-source Git blob IDs were independently resolved from the repository object database.
- The 0083 worktree is not a clean checkout and exact-source 0083 test execution was attempted but did not start: Gradle wrapper dry-run hit an access-denied distribution lock; invoking the installed Gradle directly then failed to load `native-platform.dll`. No tests ran in either attempt. Those attempts are environmental failures, not product test results.
- No DEX tool, DEX-invoking verifier, substitute parser, or indirect equivalent was run.

## Remaining decisions

The evidence does not change candidate-specific T181 or T207 dispositions. T181's `USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001` remains Unresolved for 0083 because the full security-release evidence, including DEX reconciliation, is incomplete. T207's R13 mapping correction remains Accepted with limitations, while the underlying row remains Unresolved. No new independent review is requested for this source-equivalence note because it does not change either row's acceptance state; seek a focused disposition only after new evidence addresses an actual open criterion.

## DEX approval route blocker

The prepared DEX approval request has no approval-only intake endpoint exposed in the current workspace or available tools. The only recorded route was the prior automatic approval review, which stopped execution; it is not a route to obtain approval without executing the blocked command. No suitable isolated runner or receipt demonstrating outbound-network denial is available. The responsible approval/policy owner and execution-environment owner are not identified in the project records inspected for this note. Do not retry or work around the rejection. Keep the all-DEX zero and 26 observations and the 17-class report-only result disputed/unverified; keep telemetry sender and payload Unverified.

## Gate state

- Active candidate: `0083f39dbed8e97ce46216a518c3b9829a1fa10d` / `8c2c7f96c1785a25970fbe778199ecb56476cfd0`.
- Historical candidate: `6bc58586fa92ef65ca798495268f2421deab24a5` / `eee83212ac76b1727cfa003a169216c8b679cfe0`; its 3/4 provider identity failure remains historical.
- T260 remains open; 0083 runtime acceptance remains limited to the release-configured, locally test-signed synthetic-sentinel scenario.
- T181 and the underlying T207 row remain Unresolved.
- Genuine platform-BC replacement, telemetry attribution, production signing/release acceptance, hosted integration, publication and promotion are not established.
