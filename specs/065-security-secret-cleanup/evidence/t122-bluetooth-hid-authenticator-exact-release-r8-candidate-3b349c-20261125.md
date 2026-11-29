# T122 Bluetooth HID authenticator exact release R8 mapping — 2026-11-25

## Candidate and build

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Command: `./gradlew.bat :app:assembleRelease --no-daemon --console=plain`.
- Result: `BUILD SUCCESSFUL`; 424 actionable tasks (55 executed, 369 up-to-date).
- This was the candidate's actual `release` variant, with its ordinary `proguard-rules.pro`; no test-only or diagnostic keep rule was added. The APK was not installed.
- `app/build.gradle.kts` assigns release to `devRelease`, which uses the local Android debug keystore. This does not establish production signing.
- Output identities and sizes are in `candidate-3b-t122-authenticator-release-r8-20261125/build-identity.txt`. The 237 MB full R8 mapping and 62.9 MB APK remain in the frozen candidate worktree's ignored build outputs; only the narrow mapping and removal excerpts are retained in this evidence bundle.

## R8 observation

The mapping retains `BluetoothHidAuthenticatorImpl` as obfuscated class `et`. Its constructor's `initializeProfileProxy()` path is inlined into the constructor; source lines 90–92, including the fixed permission-denial diagnostic at line 92, remain mapped. `onServiceConnected()` and `onServiceDisconnected()` also remain.

R8's `usage.txt` lists `startAdvertising()`, `sendConfirmation()`, their lambda methods, and `BluetoothHidAuthenticatorImpl$startAdvertising$1` as removed. Therefore the source's `registerApp()` permission ERROR at line 169 and both DEBUG messages at lines 144 and 198 are absent from this release artifact. Their existing API 29/API 35 debug/test output probes remain valid for those builds, but do not describe release behavior. For this class, the constructor permission diagnostic is the only one of the four source Logger call sites present in the mapped release output.

The retained excerpts are `mapping-excerpt.txt` and `removed-code-excerpt.txt`; their hashes and the full output hashes are recorded in `build-identity.txt`.

Candidate-source reference search found the Koin binding and its module installation, but no production source call that resolves `BluetoothHidAuthenticator` or invokes `startAdvertising()`/`sendConfirmation()`. The only direct method invocations found outside the implementation and binding were in `BluetoothHidAuthenticatorImplTest`. The exact commands and interpretation limits are in `reachability-search.txt`. This is consistent with the R8 removals, but does not rule out consumers outside the searched Kotlin source or establish whether the missing advertising path is intentional.

## Limits

This verifies R8 reachability for one exact frozen-candidate release build; it does not execute the APK, observe a destination, exercise Bluetooth, verify the production signing key, or prove production runtime behavior. The missing production call sites and removed methods warrant a product-owner reachability decision; this evidence does not change product code or assert that their removal is acceptable. T122 remains open for independent semantic review, live HID evidence, production signing/runtime output and remaining emitter/destination coverage.
