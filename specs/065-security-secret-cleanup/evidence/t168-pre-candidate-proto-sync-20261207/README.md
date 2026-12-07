# Pre-candidate UserPreferences proto synchronization

This records the user-authorized schema edit after reviewed candidate `237200aa3f4e05c346e8cb3f4be27aaff600b07a` / tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6`. The active Kotlin `UserPreferences` already uses `ProtoNumber(9)` for `bluetoothTransport` and `ProtoNumber(10)` for `bluetoothTransportSelectedAtEpochMillis`, as specified by Feature 064. The checked-in `.proto` now declares matching `string` and `int64` fields. All ten proto field names, numbers, and wire types match the Kotlin model.

Validation: `:core:common:testAndroidHostTest --no-daemon` passed 57 tests across 10 XML reports, including 8/8 `UserPreferencesSerializerTest` cases. Those serializer tests cover round-trip behavior for fields 9 and 10. The validator also compares the proto field map with Kotlin annotations and the Feature 064 field-number specification.

No `protoc`/`buf` compiler is installed, and the current Gradle build has no proto generation wiring. This evidence does not claim generated-schema compilation or rule out external consumers. The change resolves schema drift only; the reviewer’s separate `encryptedWalletSeed` String erasure/storage concern remains unresolved.

This is **pre-candidate working-tree evidence**. It is not bound to a new commit/capture, does not alter the reviewed candidate 237 packet/response, and must be refreshed after the proto change is committed and a new exact candidate is captured.
