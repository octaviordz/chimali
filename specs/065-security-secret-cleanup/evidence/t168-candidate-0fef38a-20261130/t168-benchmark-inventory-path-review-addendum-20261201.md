# T168 Candidate Benchmark Inventory Path Review — `0fef38a`

## Candidate identity

- Commit: `0fef38a219f01d17fe438899b45caf523c5b033f`
- Tree: `eef13cad10e47524ed318f00be5c1036ead71a09`
- Inventory usage: `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001`

This addendum assesses the stale source path in the canonical inventory against the exact candidate Git tree. It is a reviewer proposal; it does not modify the canonical inventory or the completed 347-row response.

## Path reconciliation

The inventory currently points to `feature/fido2/src/macrobenchmark/kotlin/com/chimali/fido2/performance/CredentialListScrollBenchmark.kt`. That path does not exist in candidate `0fef38a`. The replacement is `macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt`.

The replacement candidate blob is Git object `247d579d9a5f8051ca754678a564eb06253c3e31` with SHA-256 `30c53741a3e6277f60e75620a0f2a36681166cbcfe431c855017ff70ef8c5b03`. These identities were calculated from the candidate commit, not from the modified worktree.

## Candidate behavior and review concern

The benchmark module targets the app's `benchmark` build type. The app variant is release-derived, non-debuggable, and uses the isolated application ID suffix `.benchmark`; the instrumentation target package is `com.chimali.benchmark`. The benchmark creates twelve synthetic password entries with `Benchmark Credential` titles and `SyntheticOnly-` values, navigates the credential vault, reads visible text nodes matching the synthetic title prefix to verify list movement, and collects aggregate `FrameTimingMetric` measurements.

The candidate source also contains a `visibleText(device)` helper that reads every visible Android `TextView` and interpolates the values into several assertion-failure messages. This is unnecessary diagnostic exposure: if a benchmark assertion fails, visible UI text can enter test failure output. This finding remains present in the exact `0fef38a` candidate. A later, uncommitted worktree edit removes those interpolations and narrows the UI query to the synthetic title prefix; it is not part of this candidate and does not remediate its disposition.

## Proposed inventory correction

Please review or revise the following source-specific correction before any canonical inventory refresh:

- **File:** `macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt`
- **Symbol:** `CredentialListScrollBenchmark` synthetic vault fixture and list-render/scroll benchmark
- **Representation:** creates synthetic benchmark titles/password values; obtains UI Automator handles and reads visible synthetic title text for assertions; records aggregate frame timing.
- **Owner/borrowers:** benchmark owns fixture creation and UI Automator observations; the isolated benchmark app owns persisted synthetic entries; UI Automator observes visible rows; Macrobenchmark records aggregate frame metrics.
- **Transfer/terminal behavior:** fixture values are entered through the benchmark UI and retained in the benchmark package's app storage; this source does not clear the fixture entries. The isolated package prevents use of the ordinary app package, but does not itself prove cleanup or storage erasure.
- **Logging restriction:** metrics should contain aggregate timing only. Candidate assertion messages violate this restriction by embedding all visible TextView text on failure; reviewer should retain this as an open finding for `0fef38a`.
- **Evidence status:** source/build configuration only. No candidate-bound macrobenchmark execution or failure-report inspection is provided by this addendum; runtime, report-output, and persistence claims remain unverified.

Please disposition the affected inventory/review row using the exact candidate source and distinguish this path correction from the separate worktree remediation. Do not edit the historical inventory or original reviewer response in place. A canonical inventory digest should be refreshed only after reviewer disposition and the appropriate candidate-bound update.
