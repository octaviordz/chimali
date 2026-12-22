# T187 — supplemental cross-check notes (2026-12-13)

Implementation-agent cross-checks requested by Phase 33, parallel to the
independent R2/R3 review (T186). All findings are recorded; nothing here
changes a tracking disposition. Candidate `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`
/ tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`.

## 1. Variant APK digest cross-check

Recomputed SHA-256 of all eight APKs under `app/build/outputs/apk/`
(4 variants × app + androidTest) against
`t181-unresolved-review-triage-20261213/variant-runs/apk-sha256.txt`:
**8/8 match** — the retained build outputs are byte-identical to the
digests recorded at evidence time.

fido2 device-test APK `feature/fido2/build/outputs/apk/androidTest/fido2-androidTest.apk`
SHA-256 `119250db0de2f46cf1a3f24d60e3b4b5d5cfbe3908e5431d66153023d4c7dde4`
(self-instrumenting `com.chimali.fido2.test`, targetSdk 37) — recorded in
`device-runs/perf-emulator-api35/PROVENANCE.md`.

**Gap (documented):** installed-package digests were not retained. `adb
install`/Gradle managed-device output records success only, and all test
packages were uninstalled after runs. Installed identity is therefore bound
by package name + instrumentation target + build-time APK digest, not by an
on-device hash. No remediation possible retroactively.

## 2. VaultCommand test-only provenance

`core/domain/src/commonTest/kotlin/com/chimali/core/domain/eventsourcing/vault/VaultCommandOwnershipTest.kt`
is an **uncommitted, test-only** addition (not part of candidate c90dcff6).
Source copy + SHA-256 `9d52492ba056213afc3cfb78046b14dec513fd7de736b95ba91ffb247092003c`
+ run provenance in `t181-unresolved-review-triage-20261213/host-runs/`
(`VaultCommandOwnershipTest.kt`, `PROVENANCE.md`, result XML 3/3). Production
code exercised is c90-identical; the test asserts
`VaultCommand.clearSensitiveMemory()` for Create/Update/Delete.

## 3. UV cache mapping correction (supplemental)

Row `U-FIDO-UV-SERVICE-CACHE-001` (`UserVerificationServiceImpl.kt`):

- **Corrected evidence mapping:** the direct cache assertion is the **host**
  test `UserVerificationServiceCacheTest.availability cache expires on
  elapsed time when wall clock moves backwards` — present in the sealed c90
  packet at
  `t179-c90-fido-macrobenchmark-map-20261213/c90-packet/fido2-host/TEST-com.chimali.fido2.domain.service.impl.UserVerificationServiceCacheTest.xml`
  (**1/1 pass**). It verifies the 10 s `CACHE_TTL_MS` fast path using
  elapsed-realtime (wall-clock regression cannot extend the cache) and
  `verify(exactly = 2) canAuthenticate(BIOMETRIC_STRONG)`.
- The R3 device test (`UserVerificationServiceDeviceTest`) exercises the
  service contract on-device but does **not** deterministically cover the
  TTL cache; it remains supporting, not primary, evidence for this row.
- **Cache expiry:** covered (above).
- **Cache invalidation:** `invalidateAvailabilityCache()` exists
  (`UserVerificationServiceImpl.kt:134`) but has **zero call sites** in
  `feature/`, `core/`, `app/` and **no dedicated test** — recorded as
  missing coverage, not as a defect finding.
- **Cancellation:** not applicable — the cache is a plain `@Volatile`
  field pair, not coroutine-scoped; there is no cancellation path to test.

## 4. Trace sink/context calls vs test bodies

Verified against source, supporting the R3 crosswalk rows
`U-FIDO-LOOKUP-TRACE-{DEVICE-TEST,CONTEXT,SECTION,SINK}-001`:

- `PerformanceTrace.section` calls `AndroidLookupTraceEventSink.mapping(...)`
  and installs `CoroutineTraceLifecycle` (a `ThreadContextElement`) into the
  operation context (`PerformanceTrace.kt:37-38`).
- `CoroutineTraceLifecycle.updateThreadContext`/`restoreThreadContext` invoke
  `eventSink.resumed`/`suspended` on every dispatcher/thread switch; the
  passing tests use `withContext(operation)` + `withContext(Dispatchers.IO)`,
  so resume/suspend/terminal sink calls are exercised, not just `mapping`.
- `PerformanceTraceDeviceTest` asserts `correlation.hasLookupMapping()` and
  `isComplete()` — direct assertion of the sink-driven correlation.

## 5. Paired-event handling vs test body — limitation found

Row `U-FIDO-BT-TRANSPORT-PAIRED-EVENT-001`: the passing
`BluetoothHidTransportDisconnectDeviceTest` constructs a **real**
`PairedDeviceEventCoordinator` and asserts disconnect → pending-auth
cancellation + production-wallet-owner erase + ceremony-lock release.
However, the paired-event **publication/observation** path —
`BluetoothHidTransportImpl.publishSuccessEvent()` →
`Fido2Event.InteractionSuccessful` on the `Fido2EventBus` — is **not**
exercised: the synthetic transport never reaches the HID response path that
calls `publishSuccessEvent`. Limitation recorded; the row stays pending
reviewer disposition (evidence supplied ≠ claim proven).

## 6. Fixture disposal vs test body

`SimulatedAssessmentFixture.dispose()` (zeroes `storedPublicKeyEncoding`,
`eraseSensitiveText()`, zeroes `credentialId`/`generatedKeyBytes`, destroys
the private key) is invoked in a `finally` block by
`AndroidSimulatedLatencyAssessmentTest` — disposal is exercised by the
passing run. Supports `U-FIDO-RESET-PERF-FIXTURE-001` /
`U-FIDO-SIMULATED-ASSESSMENT-CREDENTIAL-OWNER-001` with the caveat that the
fixture is test-only (no production path).

## 7. Advertiser exception — investigated, not assumed

`FidoBleAdvertiserDiscoveryDeviceTest` fails at
`requireNotNull(adapter.bluetoothLeScanner) { "Bluetooth LE scanner is
unavailable" }`. Direct investigation on `emulator-5554` (2026-12-13):
`dumpsys bluetooth_manager` reports `state: OFF`, `enabled: false`;
`svc bluetooth enable` and `cmd bluetooth_manager enable` both print
`enable: Success` yet state remains OFF and `dumpsys` itself segfaults —
the AVD (`sdk_slim_x86_64` userdebug) has **no functional Bluetooth
stack**. The three BLE failures (`AdvertiserDiscovery`,
`NordicBleLegacyAdvertising`, `FidoBleSecurityDeviceTest` GATT-server case)
are therefore confirmed emulator environment limitations, distinct from
the earlier assumption. They remain recorded failures — not passes, not
confirmed product defects.

## 8. Preserved observations (unchanged)

- API 29 `LowerOverheadControlExplorationDeviceTest` failure
  (`IllegalStateException` instead of skip) — preserved in
  `device-runs/TEST-Mi-A2-10-fido2-device-tests-c90-20261213.xml`; harness
  `check()`-vs-`assumeTrue()` inconsistency noted separately.
- Three API 35 BLE failures — preserved verbatim in
  `device-runs/ble-emulator-api35/TEST-ble-classes-c90-api35.xml`.
- Physical BLE/HID peer evidence remains **open** — the emulator disconnect
  pass does not establish physical-peer interoperability.
