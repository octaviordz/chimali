# T168 exact-candidate API 29 local-profile device supplement

Date: 2026-12-08

## Candidate and device binding

- Candidate source commit/tree: `d44183459dc63d8c4cd18a3cccf344f592f0bcea` / `0b677241f27a84057192422cd27ea73495840807`
- Canonical candidate capture reference: `d2175280-e3fd-4a37-af7d-72d67084169b`
- Candidate source row: `U-FIDO-LOCAL-PROFILE-DB-TEST-001`
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProvider.kt`, SHA-256 `987ee0baa4ff9d2ade6285dd6e4152507bae1835ee55e0e3221fd72d4434f57e`
- Test source: `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/LocalProfileLifecycleTest.kt`, SHA-256 `ac1f24a30d948f914323f8675dfa7e77ad14f9b249ec7cfcfa6e96f6f0e10e8b`
- Device: physical Xiaomi Mi A2 (`jasmine_sprout`), Android 10 / API 29, `arm64-v8a`; fingerprint and patch level are recorded in `device.txt`.

## Result

Ran only `com.chimali.fido2.data.crypto.LocalProfileLifecycleTest` via `:feature:fido2:connectedAndroidDeviceTest`, pinned to the Mi A2 serial. The instrumentation report records **7 tests, 0 failures, 0 errors, 0 skips**. All seven named cases appear in `TEST-Mi-A2-10.xml`.

This suite uses synthetic credentials and UUID-scoped temporary recovery files and encrypted databases. It exercises real Android Keystore, encrypted SQLite/SQLDelight wiring, session-owner fencing, wallet reconstruction and projection rollback. `LocalProfileLifecycleTest` deletes its per-test database and recovery directory in `finally`; its `@After` cleanup deletes each isolated Keystore alias and asserts it is absent. Those are test-code cleanup assertions, not a device-wide forensic erasure claim.

## Limits

This is supplemental physical API 29 evidence outside canonical capture `d2175280`. It is one Xiaomi device and a synthetic test workload; it does not establish other OEM behavior, production signing/R8, real wallet material handling, WAL/native/physical-media zeroization, or hosted integration. The reviewer response still marks `U-FIDO-LOCAL-PROFILE-DB-TEST-001` unresolved with `matching_suite_count=0`; only the independent reviewer may reassess that row. T168 remains open.

`verify-local-profile.py` checks candidate/tree/capture identity, reviewer-row state, candidate source hashes, device identity, the exact JUnit suite and all seven passing method names, and the successful Gradle invocation.
