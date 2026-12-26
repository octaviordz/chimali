# Runtime attempts and exact outcomes

## Original candidate 6bc58586

The preserved prior packet `prior-inputs/t260-runtime-review-packet-6bc58586-20261220.zip` is the authoritative full record. Its final v4 run on Nokia 5.4 / API 31 executed four tests: three passed, one failed because the provider object returned by the loader differed from the globally registered BC object. The ML-DSA operation was not reached. This is a failed exact-candidate runtime attempt, not a pass. Do not apply the successor result to 6bc.

## Intermediate candidate 6201817c

A release-test attempt found two of five tests failing because the test invoked an instance-synchronized, R8-mapped loader method with a null receiver. This exposed a test-harness defect in the intermediate attempt. It is retained under `attempts/intermediate-6201817c/`, not represented as product failure or successful runtime evidence.

## Successor candidate 0083f39d

### Toolchain and build

Gradle 9.6.0; AGP 9.5.1; Kotlin 2.3.21; launcher Microsoft JDK 25.0.5.1; Gradle daemon JetBrains Java 21 (project daemon JVM config); Android SDK Build Tools 36.1.0.

Exact command:

```text
:app:assembleRelease :app:assembleReleaseAndroidTest --offline --no-daemon --rerun-tasks --no-configuration-cache -PchimaliTestBuildType=release
```

Exit 0; 418 actionable tasks executed. A prior attempt with configuration cache enabled failed at signing-input validation serialization; the successful run disabled configuration cache. Full build log is retained.

### Device and execution

Nokia 5.4, HMD Global, API 31, serial `[device serial redacted]`, Android fingerprint `Nokia/DoctorDoom_00WW/DRD_sprout:12/SKQ1.220119.001/00WW_3_46F:user/release-keys`.

Android SDK Build Tools 36.1.0 `apksigner verify --print-certs` independently verified both signatures and their shared certificate fingerprint; `aapt dump badging` and `aapt dump xmltree` independently confirmed app package `com.chimali`, test package `com.chimali.test`, AndroidJUnitRunner, and instrumentation target `com.chimali` (captured in `runtime/apk-independent-inspection-20261220.txt`; reproducible script `runtime/verify_apk_identity.ps1`).

The package IDs were absent at preflight. App and test installation succeeded. Instrumentation package `com.chimali.test` targeted `com.chimali`. The focused class completed five tests with `OK (5 tests)` and command exit 0. Named tests included concurrent loader calls, replacement plus name-based synthetic ML-DSA sign/verify, incomplete snapshot no-mutation, restoration failure visibility, and unknown-snapshot cleanup/lock release. Full runner output is retained.

Installed app and test APKs were pulled back from the device; each readback SHA-256 equals the corresponding built APK SHA-256. Both packages were uninstalled and subsequent package-path checks were empty.

The log marker records `PRE_LOADER_BC_BRANCH=synthetic-sentinel:bc-absent`. Therefore this run exercises the synthetic sentinel branch; it does not establish platform-provider origin. Relevant marker, complete instrumentation output, install/pull/uninstall logs, device identity and APK hashes are retained in `runtime/`.

### Limits

This is a single-device, API 31, release-configured, locally test-signed result. No production or publisher signing is claimed. It does not reconcile DEX counts, establish telemetry sender/payload, prove platform-provider origin, or establish behavior on other APIs/OEMs. Keep T260, T181 and T207 decisions distinct.
