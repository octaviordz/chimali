# T260 provider-state revision-3 compile provenance correction

## Corrected evidence

A fresh offline focused compile has now succeeded from a clean temporary checkout of the exact reviewed candidate:

- Commit: `d882912acb6f17c1087a077d70295b99257259bc`.
- Tree: `f11f6c41f553c0c8b466cca0477d0a065eac9ad8`.
- Parent: `db78f38c470f980d2fb9a05aa513238a7538cb5b`.
- Test source blob: `854501bc6cd513473623a7c116e4781c689eeedd`.
- Gradle: 9.6.0.
- JVM: JetBrains JBR 21.0.10.
- Command: `.\gradlew.bat :app:compileShrunkDebugAndroidTestKotlin --no-daemon --offline --rerun-tasks`.
- Result: `BUILD SUCCESSFUL`; `156 actionable tasks: 156 executed`; exit code 0.
- Clean successful output: `compile-clean-exact-d882912a-success.txt`.
- Full troubleshooting transcript, including failed sandbox attempts before the successful clean run: `compile-clean-exact-d882912a.txt`.

The successful command was executed from a temporary local clone. Git status was clean before and after the build; the clone was checked out at the candidate commit and its tree/source blob were verified. After preserving the successful log and verification output, the temporary clone `D:\octav\source\repos\.worktrees\chimali\t260clean` and its temporary Gradle home `D:\octav\source\repos\.worktrees\chimali\t260clean-gradle-home` were removed; both paths were confirmed absent.

## Correction to the original revision-3 packet's compile evidence

The compile log originally included in `t260-provider-state-review-d882912a-20261219.zip` was generated in the implementation worktree while `feature/fido2/src/commonMain/kotlin/com/chimali/fido2/data/database/Fido2DatabaseCleanup.kt` was modified. The source file timestamp was 2026-12-17 15:39:37 -06:00; the compile log timestamp was 2026-12-19 06:39:56 -06:00. The worktree version had Git blob `6e7fea821740b9603b189d95a1ab44eb06cba108`, whereas candidate `d882912a` contains blob `be6c947bfd4456892e6868fe4c52f8af66a1c0dd`. The modification is a documentation-only comment change, but the original compile log shows `:feature:fido2:compileAndroidMain` executing, so that compile is not treated as a clean exact-candidate compile. The original sealed packet and reviewer response remain unchanged; the new clean-candidate compile supersedes that compile evidence.

## Limits

This is compile-only evidence for the Android instrumentation source. It did not execute the four tests, assemble or install a production-signed APK, observe the provider branch, or establish provider origin/classloader at runtime. It does not resolve the reviewer’s Unresolved disposition. Production-equivalent runtime still requires a configured authorized signing identity and reachable authorized Android device, followed by the four tests in an isolated controlled process. No DEX or telemetry work was performed.
