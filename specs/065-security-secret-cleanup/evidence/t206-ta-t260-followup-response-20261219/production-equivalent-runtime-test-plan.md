# T260 production-equivalent provider runtime test plan

## Scope

The outstanding T181/T207 evidence concerns Bouncy Castle classes retained by R8 for reflective/provider-based use. The required result is a candidate-bound runtime execution of the selected minified **release** APK, not another debug or diagnostic build and not class-presence evidence alone.

## Existing candidate-bound runtime test

Candidate `6bc58586fa92ef65ca798495268f2421deab24a5` / tree `eee83212ac76b1727cfa003a169216c8b679cfe0` already contains `app/src/androidTest/kotlin/com/chimali/CredentialCryptoProviderTest.kt`, blob `af3e22dc9400b93ddb2ab57d1cc79b951a9b8329`. It is unchanged between that candidate and current HEAD. The test:

- constructs `BouncyCastleProvider` and asserts its class loader is the target APK's class loader;
- confirms target provider `KeyFactory` services;
- resolves `KeyPairGenerator`, `KeyFactory` and `Signature` services for EC/P-256, Ed25519 and ML-DSA-65;
- generates synthetic key pairs, round-trips public keys, signs synthetic messages, verifies valid signatures and rejects a modified message.

This exercises provider mappings and reflective service selection through JCA on the target app class path. It does not assert the `Security` global registry contains the app provider or prove every overload in the 17-class keep set. A reviewer should decide whether that boundary is sufficient for the row; if not, add a separate assertion/test and create a new candidate before running it.

## Release variant route

`app/build.gradle.kts` permits `chimaliTestBuildType=release` and has a fail-closed `validateProductionReleaseSigning` task. The smallest candidate-bound execution to attempt after prerequisites are met is:

```powershell
./gradlew :app:connectedReleaseAndroidTest -PchimaliTestBuildType=release -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.CredentialCryptoProviderTest
```

Before execution, verify that the task resolves to the `release` target APK, the APK is minified with the candidate's production `proguard-rules.pro` and candidate R8 configuration, and its signing certificate matches the approved production signing identity. Never substitute the debug key or the `devRelease`/`diagnosticRelease` variants. Use a disposable, identified Android target with no personal Chimali data; do not install the production package onto an owner's physical handset without explicit device authorization.

## Required evidence

Record full commit/tree and clean-checkout status; Gradle/JDK/SDK/AGP versions; signing identity by certificate digest only (never passwords or key material); APK and DEX hashes; R8 mapping/configuration hashes; device/AVD identity, API and ABI; exact command/exit status; JUnit XML and logcat; and any warnings/skips. Confirm all three test methods execute, not merely that the class is discovered. Preserve synthetic-only inputs and remove test data through the existing test teardown.

## Current blockers and decision boundary

At this check, all four `CHIMALI_RELEASE_*` environment values are absent. The default ADB device query did not return before the session was interrupted, so no current device identity was established. Therefore no release packaging or runtime workload was executed. The existing `CredentialCryptoProviderTest` is a promising candidate-bound test, but retained older debug/diagnostic results do not satisfy this gate. A test-only source change or configuration change must be given its own commit/tree and must not be attributed to `6bc58586`.

Passing the focused release test would support only the exercised provider/runtime paths. It would not by itself establish release readiness, all provider operations, physical/OEM coverage, secret zeroization, publication, promotion, or overall T260/T181/T207 closure.

