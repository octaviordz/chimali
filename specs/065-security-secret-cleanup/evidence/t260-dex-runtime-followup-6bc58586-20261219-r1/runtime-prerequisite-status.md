# Production-equivalent runtime prerequisite status

Candidate under review: `6bc58586fa92ef65ca798495268f2421deab24a5` / tree `eee83212ac76b1727cfa003a169216c8b679cfe0`.

## Source/test scope already present

`CredentialCryptoProviderTest.kt` (candidate blob `3d081bcffc2985f4e6b220f14b908a3dc4768f6a`) contains three synthetic tests: ES256, Ed25519, and ML-DSA-65 key/signature round trips. Each constructs `BouncyCastleProvider()` directly, verifies its classloader is the target APK's classloader, and calls named provider services. It does not use the production provider-registration loader, mutate/check global `Security` provider identity or priority, or test restoration. No execution report is attached for this candidate. Consequently, even a future pass of these three tests alone would not establish the production registration lifecycle requirements.

## Current local prerequisites

- `app/build.gradle.kts` requires four `CHIMALI_RELEASE_*` environment values: store file, store password, key alias, and key password. It fails on partial configuration, leaves `release` unsigned if absent, and `validateProductionReleaseSigning` rejects a missing keystore or the public Android debug keystore.
- At inspection, all four environment variables were absent. Values were not read or logged. No production signing identity was created or substituted.
- `adb -P 5038 devices -l` did not return before the command was interrupted; earlier default-port enumeration also did not return. No current device identity, API, authorization, or connectivity was established.
- `git worktree list` had no clean registered checkout at candidate `6bc58586`; the commit/tree/source objects resolve in the repository. The existing provider-state runtime worktree is candidate `d882912a` or its later `47361726` evidence; neither is transferable to `6bc58586`.
- No candidate `6bc58586` release APK/test APK was assembled, signed, installed, or read back during this pass. No runtime, logcat, provider-origin, global priority, reflective lookup, or state-restoration result was produced.

## Minimum authorized future run

First obtain the actual production signing identity through the project's approved secret-management path; do not generate/use a substitute key and do not expose passwords or keystore contents. Confirm an authorized target and exact device/API identity. Create a clean checkout at the actual tested candidate. Build the R8-minified release target and matching test APK using the production signing gate, record certificate SHA-256 (not secret material), effective R8 config and artifact hashes, install/read back hashes, then execute production loader registration, provider identity/priority, name-based and reflective service lookups, EC/Ed25519/ML-DSA operations, and restoration assertions in an isolated process. If source changes, bind every artifact to the successor commit/tree and review it separately. Preserve commands, exit statuses, JUnit, relevant logs, provider branch/classloader, cleanup, and limitations.

Current result: production-equivalent runtime is **not available**. Exact blocker: production signing inputs are absent and ADB on the nominated port did not return a usable device identity. No runtime claim is made.
