# R14 follow-up: R8 mapping coverage and Gradle startup diagnostics

Date: 2026-12-20

This is an additive follow-up to the independently reviewed R14 source-equivalence record. The reviewed R14 note, reports, prior reviewer packets, and candidate dispositions are preserved unchanged.

## Fixed-label binding integrity

The existing `r14-fixed-label-source-binding.csv` SHA-256 is `595a144bb6491cf4e8a348314390f333a663958515738e6465e9836c39b8eea9`. An additive manifest in this folder records it and the diagnostic payload hashes; no prior manifest or reviewed file was changed.

## What the active 0083 R8 evidence demonstrates

The active candidate is `0083f39dbed8e97ce46216a518c3b9829a1fa10d` / tree `8c2c7f96c1785a25970fbe778199ecb56476cfd0`. Its Git blobs for the relevant configuration are:

| Path | 0083 Git blob |
|---|---|
| `app/build.gradle.kts` | `3439ce5c33b589e2bf507a8ea55721aecc56782c` |
| `app/proguard-rules.pro` | `a2165c082f9edf63def6cbc28ae5c2ad1af7ccc4` |
| `feature/fido2/build.gradle.kts` | `0fdcf52fcd380bcbe7033ee323ad4c60dbf168ab` |
| `feature/fido2/proguard-rules.pro` | `5c8fca0f619e49328e0a6021c931e0b7ed4a909c` |

`app/build.gradle.kts` enables minification/resource shrinking for release and includes the app release ProGuard file. `feature/fido2/build.gradle.kts` registers `feature/fido2/proguard-rules.pro` as consumer keep rules. That FIDO rule file has 17 explicit Bouncy Castle class keep entries plus a generated-serializer keep rule.

The packet's `runtime/release-r8-loader-mapping-excerpt.txt` is 19 lines (SHA-256 `d6d369ec0bd460108326a542ae898b8596a3a750b5dc4e14364a3d376241dd31`). It maps `BouncyCastleLoader.ensureRegistered`; it does not list the 17 configured Bouncy Castle entry classes or the serializer rule. The exact-0083 runtime test source verifies ML-DSA-65 service lookups, reflective invocation of its mapped key-generation/signing methods, and provider-name ML-DSA sign/verify behavior. It does not individually exercise all 17 configured entries or the generated serializers. Therefore, the available packaged 0083 mapping evidence does **not** cover all configured entries named by the broad T181 row. The narrow runtime pass remains accepted with limitations; T181 remains Unresolved.

A 236,559,689-byte `app/build/intermediates/mapping/release/minifyReleaseWithR8/mapping.txt` exists in the separate active worktree's local build outputs, SHA-256 `7473107b33980b51f98dba04219bdf364edb31850a1c35ad1eb0108151ffb193`, timestamp 2026-12-19 05:00:34 UTC. It is not included in the 0083 packet, the corresponding release APK is absent from that worktree's output directory, and this mapping predates the packet's final 0083 build log (2026-12-20 03:45 local). No retained provenance binds it to the final 0083 APK, so it is excluded from candidate evidence and must not be used to fill the mapping gap. No DEX file or DEX parser was inspected.

## Gradle startup diagnostic

After a clean checkout or complete source-input equivalence check, an exact-0083 host-test run could provide direct candidate-bound execution for the fixed-label test sources. It would not resolve T181's configured-entry coverage or DEX criterion. The active worktree is not clean, so a run from it alone would not qualify as exact-candidate evidence. A test task was not run. Startup-only `gradle --version --offline` diagnostics with stack traces were captured in this folder. They fail before Gradle can start because Java cannot open `native-platform.dll.lock` (`Access denied`) under both `D:\packages\gradle\native\...` and `C:\Users\octav\.gradle\native\...`. The earlier wrapper dry-run's access-denied output was observed in-session but not retained as a raw file; no claim is made that its exact failure cause was independently reproduced. No Java/Gradle process was present during the read-only process check. The C-user-home lock grants the Codex sandbox group read/execute only, which is consistent with the observed denial but does not identify the owner of a Windows handle. No lock, ACL, cache or Gradle installation was changed.

The diagnostic commands and raw startup outputs are recorded in:

- `r14-gradle-version-startup-diagnostic.txt`
- `r14-gradle-version-startup-stacktrace.txt`
- `r14-gradle-version-c-user-home-diagnostic.txt`
- `r14-gradle-version-c-user-home-stacktrace.txt`

The next permissible diagnostic step is for the execution-environment owner to provide an already-approved, writable Gradle native-cache location for this process or correct its access policy. Do not delete lock files or change ACLs in this workspace. Since this host test cannot discharge the current T181 ProGuard/DEX gate, it should not be pursued as a substitute for that evidence.

## State and boundaries

- T207 R13 mapping corrections remain Accepted with limitations; the underlying T207 row remains Unresolved.
- T181 remains Unresolved for both active 0083 and historical failed 6bc.
- 0083 remains the active candidate; 6bc's 3/4 provider identity failure remains historical.
- The DEX approval route and egress-denied runner remain unavailable; no DEX execution or substitute was attempted.
- Telemetry sender/payload and genuine platform-BC replacement remain Unverified.
- No task closure, production/release acceptance, hosted integration, publication or promotion is implied.
