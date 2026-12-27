# T260 provider-state isolation follow-up — reviewer dispatch R2

The updated supplemental packet adds a successful exact-candidate release Android-test-source compile while preserving the first packet and predecessor runtime evidence.

- Packet: `t260-provider-state-isolation-followup-47361726-20261219-r2.zip`
- ZIP SHA-256: `b2c7300eb8d279b897840e443168334f8a00719625d80d71eace1475863d7866`
- Internal manifest SHA-256: `e4f8fa415fae4eebca111aed59193e80d42e635d0949ebfd8dcf4e3e12d7b00e` (14 payload entries)
- Reviewer instructions: `reviewer-instructions.md` inside the packet.
- Candidate: `47361726af5c5f3a8b5e62345230e51420bfe098`, tree `57ba68760cbef5b95a8e397f9f53db5f11d2ff02`, parent `cdddfe926577fe0027f9d8242f6049f04d7947cb`.

The compile log is for `:app:compileReleaseAndroidTestKotlin`, Gradle 9.6.0/JBR 21.0.10, AGP 9.5.1/Kotlin 2.3.21, offline with `--rerun-tasks`; 156 tasks executed and exit code 0. This establishes compilation only. Candidate-bound instrumentation still cannot run because ADB fails to start on default port 5037. The earlier four-case Nokia result remains bound to parent `cdddfe92` and is included only as historical predecessor evidence.

Please review the source-isolation correction and compile provenance, then state whether the test synchronization is adequate and whether the unrelated-mutator limitation is acceptable. Keep provider runtime unresolved until the four cases execute on an authorized device with exact artifact provenance and a provider branch marker. Do not transfer decisions to DEX, telemetry, T181/T207, production/release, or overall T260 closure.
