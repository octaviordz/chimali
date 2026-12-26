# T260 provider-state runtime evidence — cdddfe92

## Scope and disposition requested

This additive evidence packet records the exact-candidate release-variant instrumentation and host regression results for the T260 provider-state follow-up. Please independently assess whether this run satisfies the reviewed request for an authorized production-equivalent release target, and whether the provider-state assertions and observed branch support the bounded claim. No task closure, production deployment, release readiness, hosted integration, publication, or promotion is requested or implied.

## Exact identity

- Candidate commit: `cdddfe926577fe0027f9d8242f6049f04d7947cb`
- Candidate tree: `76686a20bda3eb7b5bf9c4fd191da9f29c9085bf`
- Parent: `d882912acb6f17c1087a077d70295b99257259bc`
- Branch: `codex/t260-provider-state-release-runtime`
- Candidate checkout: `D:\octav\source\repos\.worktrees\chimali\t260-run-d882`
- The final instrumentation invocation was run after the candidate commit in its isolated worktree. Session notes record the tracked tree as clean before the final run, and the post-run status captured for this packet is empty. However, the original run did not retain the required timestamped pre-build Git status/submodule receipt. `post-run-checkout-provenance.txt` records the current exact candidate and explicitly documents this provenance gap; do not treat it as a pre-run receipt. The Gradle command and output are preserved in `reports/api31-gradle-run.log`. A later attempt to restore default ADB on this host failed to start the local ADB server, so a fresh physical rerun is currently unavailable; `rerun-prerequisite.md` preserves the exact observed error. This does not establish whether the Nokia was unplugged or otherwise unavailable.

## Device and execution

- Device: Nokia 5.4, serial `[device serial redacted]`
- Android: API 31 (Android 12), ABI `arm64-v8a`
- Build fingerprint: `Nokia/DoctorDoom_00WW/DRD_sprout:12/SKQ1.220119.001/00WW_3_46F:user/release-keys`
- Exact instrumentation suite: `com.chimali.ProductionProviderRegistrationTest`
- Captured JUnit XML timestamp: `2026-12-19T16:12:51Z` (XML clock; device logcat uses local time)
- Result: **4 tests, 0 failures, 0 errors, 0 skipped**. Tests cover production-loader replacement and name-based ML-DSA, incomplete snapshot/no registry mutation/lock release, visible restoration failure/lock release, and unknown-snapshot cleanup/no registry mutation/lock release.
- Exact command:

```powershell
.\gradlew.bat --offline --no-daemon --no-configuration-cache --console=plain -PchimaliTestBuildType=release -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.ProductionProviderRegistrationTest :app:connectedReleaseAndroidTest
```

- Release and Android-test release variants were built with R8 minification/resource shrinking enabled. Both installed APKs were signed with the same local certificate; `apksigner verify --print-certs` reported V2 signer SHA-256 `aacf23dab14cfcb36511e086a154a58945374a126837d8a997e969ba0436457f` for both.
- APK SHA-256 at evidence preparation time:
  - App release APK: `A420DEC4A83A24F903E18CF4282399D895BF54BD1DA08397F2AE8D478D7055B2` (62,876,240 bytes)
  - Release Android-test APK: `0F7B8D3DD89AEC6FBC9CE861A39F953277E0E301BEBDCF65E0A192D6731AA5C6` (3,197,120 bytes)
- APKs remain in the candidate worktree build output to avoid duplicating large binaries. Paths are `app/build/outputs/apk/release/app-release.apk` and `app/build/outputs/apk/androidTest/release/app-release-androidTest.apk`. Their hashes are recorded above; rerun the hash and signature checks if files are moved or rebuilt. Installed-byte pullback hashes were not retained before Gradle removed its temporary packages. The reviewer should request a fresh run with installed-byte capture if needed.
- The app package was absent before execution. Gradle removed its temporary test packages after the run; no pre-existing user app or user data was used. Inputs were synthetic test fixtures.

## Provider branch observed

The filtered per-test logcat records:

`T260_PROVIDER_STATE PRE_LOADER_BC_BRANCH=synthetic-sentinel:bc-absent PRE_LOADER_BC_CLASS=com.chimali.ProductionProviderRegistrationTest$RegistrationTestProvider`

This run exercised the synthetic sentinel branch because BC was absent before loader invocation. It does **not** demonstrate replacement of the actual platform BC provider. The marker is retained beside the passing named test result. The other tests pass as listed in JUnit XML.

## Signing setup and its limits

The owner authorized creating a local release-signing identity because no release signing setup existed. The local PKCS#12 private key and DPAPI-protected password are stored outside the repository under `C:\Users\octav\AppData\Local\Chimali\release-signing`; neither is included in this packet or committed. Only the public certificate is included.

This is a locally controlled self-signed test identity, **not** a pre-existing Play App Signing key, an organization-managed publisher key, or proof of the identity used for a distributed production app. It allowed Android to install and execute the minified `release` app/test APKs with a consistent signer. The reviewer must decide whether that build/signing setup meets the specific “production-equivalent release target” criterion. If the criterion requires the real publisher identity or its managed signing pipeline, that gate remains open.

## Host checks

- Focused host regression: `BouncyCastleLoaderDiagnosticsTest`, **4/4 passed**, including concurrent registration.
- KtLint checks for the edited Android main, Android host-test and app Android-test source sets passed. Logs and JUnit XML are in `reports/`.
- These checks supplement the device result; they do not broaden it to all T260 gates.

## Prior failed run preserved

The initial release run on predecessor `d882912acb6f17c1087a077d70295b99257259bc` failed its positive test at the Android-test/app APK boundary when R8 removed the Kotlin singleton ABI (`NoSuchFieldError: No field INSTANCE`); 3 of 4 tests passed. The preserved failure packet is:

`D:\octav\source\repos\.worktrees\chimali\sec065-t176-c90dcff6\specs\065-security-secret-cleanup\evidence\t260-provider-state-release-run-d882-failure-20261219\`

That failure prompted a narrowly scoped R8 keep rule and release-test invocation changes. It is predecessor evidence and is not attributed to cdddfe92. The final post-commit run for cdddfe92 is the passing XML included here.

## Changes under review

The patch from `d882912a` to `cdddfe92` is included at `source/d882-to-cdddfe92.patch`. It changes the shared provider-registration lock, validates successful insertion and registry identity, uses provider-name JCA operations from the instrumentation APK, adds the narrow R8 keep rule, and adds a concurrent host regression.

## Remaining limitations and separate gates

- Single Nokia 5.4 / API 31 device; no API 35 or other OEM runtime result in this packet.
- The observed branch used a synthetic sentinel, not a platform-provider replacement branch.
- Local self-signed signing does not establish official publisher signing, Play signing or the production distribution pipeline.
- Isolated instrumentation filters this class but cannot prevent unrelated app startup/background code or other actors outside the shared lock from mutating the process-global provider list.
- Synthetic data only. No claim about native/provider-owned memory, platform buffers, general application behavior or physical erasure.
- DEX count reconciliation and its approval/network-denial gate, telemetry sender/payload attribution, production-equivalent runtime approval, T181/T207 dispositions, hosted integration, release/publication/promotion and overall T260 closure remain separate and open.

## Integrity

`SHA256SUMS.txt` covers every file in this evidence directory except itself. `.sha256` sidecar records the manifest digest. Verify the manifest before relying on the packet.


