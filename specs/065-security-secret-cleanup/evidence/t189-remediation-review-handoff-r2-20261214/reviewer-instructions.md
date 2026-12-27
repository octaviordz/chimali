# T189 remediation review handoff (revision 2)

This supersedes the source snapshots in `t189-remediation-review-handoff-20261214`. Review the exact current snapshots in `source-snapshot/`. This is still a patch review, not a refreshed candidate or release approval.

Baseline: commit `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`, tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`.

The patch addresses T188 findings `USAGE-U-FIDO-LEGACY-REPOSITORY-IMPL-OWNER-001` and `USAGE-U-FIDO-USER-CONSENT-REPOSITORY-IMPL-001`. It wires consent operations to SQLDelight, ensures service success follows successful persistence, cleans temporary RP buffers, and fails the legacy registration method instead of returning a fabricated credential ID. Three host tests and two adjusted tests are included in the snapshots.

Please assess whether the patch fixes the two findings without weakening the complete MakeCredential flow; whether RP storage/query conversion and buffer ownership are sound; whether cancellation and limit handling are correct; and whether the legacy API should fail closed or be deprecated/removed. Report any residual defect or evidence gap. Do not provide final candidate acceptance until an exact refreshed candidate is built and tested.

## Validation blocker
The project pins JetBrains JDK 21 in `gradle/gradle-daemon-jvm.properties`; only JBR 25 is installed. A task-local Gradle home plus the existing read-only dependency cache allowed Gradle 9.6 to configure further, but configuration then failed saying existing, writable `feature/authenticator` was not a valid project directory. No compile or tests passed. The daemon-JDK properties were restored byte-for-byte. The source patch remains unvalidated.

Return a provisional source-review response only. After build/test validation and a refreshed candidate capture, reassess both affected T188 rows using all six reviewer fields and a response manifest. Keep T188 decisions separate from R4. No release or production acceptance is granted.
