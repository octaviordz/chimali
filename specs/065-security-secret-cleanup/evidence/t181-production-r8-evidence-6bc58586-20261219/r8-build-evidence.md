# T181 production R8 inspection — 6bc58586

## Scope

This is supplementary static evidence for T181 `USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001` and a separate T207 evidence-mapping decision. It does not close either row.

## Identity and worktree state

- Candidate commit: `6bc58586fa92ef65ca798495268f2421deab24a5`
- Candidate tree: `eee83212ac76b1727cfa003a169216c8b679cfe0`
- Parent: `04afa4ca0975e0b218744989d800b4b2d386498a`
- Build ran from `D:\octav\source\repos\.worktrees\chimali\sec065-t176-c90dcff6` at the above HEAD. The worktree was dirty. Its production ProGuard and Gradle input files listed below had no tracked diff from HEAD; other present changes included documentation/evidence, tests, and a comment-only source edit. This is not a clean-checkout claim.
- No connected Android device was used.

## Build

Executed offline with Gradle 9.6.0 and JDK 21:

```text
gradle.bat -g D:\packages\gradle --offline --no-daemon --console=plain :app:minifyReleaseWithR8
```

Result: **BUILD SUCCESSFUL**, 1m46s, 209 actionable tasks (20 executed, 189 up-to-date). The task produced the release R8 mapping, usage/configuration reports and three DEX files.

The task stopped at minification. No signed APK was assembled, installed, or exercised. The release signing gate remains in effect.

## Observations

- The merged R8 configuration contains the FIDO consumer rules and `-assumenosideeffects class android.util.Log` block from the captured source inputs.
- R8 mapping keeps the configured Bouncy Castle reflective entry-point class names, including the EC, EdEC and ML-DSA `Mappings` classes and the selected EC, Ed25519 and ML-DSA service classes. The mapping excerpt and DEX class-descriptor observation are included.
- The production release DEX scan found 17 configured Bouncy Castle provider/service class descriptors, all in `classes3.dex`.
- `dexdump -d` scanning of all three generated release DEX files found zero `Landroid/util/Log;->` invocation references.
- The usage report shows unkept members/overloads removed by R8. The bounded finding is that the selected configured class names exist in the optimized DEX and direct Android `Log` calls were absent in these DEX outputs; this does not establish that every reflective provider operation succeeds.

## Input and output hashes

SHA-256 values for the four copied Gradle/ProGuard inputs and all consumed R8 outputs are in `artifact-hashes.txt`. The copied inputs are byte-identical to those at the stated HEAD. Full R8 outputs remain in the local Gradle build directory; selected mapping/configuration/usage excerpts are copied into this packet. The 236 MB full mapping and DEX binaries are not embedded.

## Limits / reviewer decision requested

Please independently assess whether this evidence supports a bounded T181 disposition for release R8 rule application and bytecode retention, or whether the row must remain unresolved pending signed production-equivalent runtime testing. Give a separate T207 decision on whether the evidence is correctly mapped to the row. Do not transfer either disposition to T188 or another candidate.

Not established: successful reflective crypto provider registration or signing at runtime, installed production artifact behavior, production signing, the complete release workflow, Android-device/OEM behavior, hosted integration, heap behavior, or release readiness. The candidate worktree was not clean. This is not authorization for publication, promotion, release or broader task closure.
