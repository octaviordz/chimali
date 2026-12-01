# T168 UserPreferences Serializer Buffer Cleanup — Modified Worktree

## Change

Extracted the serializer temporary byte-array cleanup into withClearedBytes. UserPreferencesSerializer.readFrom uses it around protobuf decoding, and writeTo uses it around the sink write. The serializer-owned array is cleared after normal return or an exception. Added common tests for successful use and a throwing operation.

Source SHA-256 at validation time:

- UserPreferencesSerializer.kt: b9746dec26dfb8033eb3dd9f97fca5d543a39a148af1fcb82b6526372606abb9
- UserPreferencesSerializerTest.kt: 71dcf64e7b16049a95a00cbbf05d7a39377ddb3769f9ce560eb65d2a90d1f219
- LocalProfileLifecycleTest.kt: cd1d41899bf83e34283c9b4238e4ee69b1cb89cac0bf5b3dcece38d8e0533b28

## Validation

- Worktree base commit: cc47ffebca82b082fb5a71511a72de6e22ce0c52
- Base commit tree: f3c59769b4a0892d8715ebdda6964f403516b935
- Common host test: :core:common:testAndroidHostTest --tests com.chimali.core.common.datastore.UserPreferencesSerializerTest --no-configuration-cache; passed, 8 tests, 0 failures/errors/skips.
- Style check: :core:common:ktlintCheck --no-configuration-cache; passed.
- Physical Android integration: :feature:fido2:connectedAndroidDeviceTest filtered to com.chimali.fido2.data.crypto.LocalProfileLifecycleTest; Xiaomi Mi A2, Android 10/API 29; passed, 7 tests, 0 failures/errors/skips.
- Device instrumentation XML: TEST-LocalProfileLifecycleTest-Mi-A2-API29.xml.
- Instrumentation APK SHA-256: f78331e43fb104904001ef7ec85cfb5f346952d599a3e30c690037b8f5cb6f2f.
- Common host-test XML: TEST-UserPreferencesSerializerTest.xml.

## Limits

This is uncommitted worktree evidence, not candidate-bound evidence. The device test exercises a synthetic recovery-store lifecycle and a debug/device-test build; it does not establish erasure of Okio, ProtoBuf, DataStore, immutable UserPreferences values, heap, filesystem, database pages, provider/native copies, or media. The test does not remove the shared Keystore alias because its pre-run state is unknown. The independent reviewer left U-PREF-SERIALIZER-001 unresolved; this evidence does not change that disposition or T168 status. A refreshed candidate and candidate-bound independent review are required after the owner commits the implementation.

## Second Android runtime cohort

The same LocalProfileLifecycleTest class passed 7/7 on the API 35 x86_64 ATD emulator (emulator-5554), with 0 failures, 0 errors and 0 skips. Its XML report is TEST-LocalProfileLifecycleTest-API35-ATD.xml. This remains a synthetic debug/device-test run and does not verify production R8/signing or prove cleanup of internal/platform copies.