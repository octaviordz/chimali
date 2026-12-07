# UserPreferences proto versus active serializer — d16d1526

Candidate `d16d1526bbbabce5454528f84f1b8f0891486e53` / tree `da06f9a54bc4324f91f1e1b666e79377bb2d4c39`; capture `3d40a43e-33b4-43fd-9bf4-a2c959488763`. This author-generated navigation aid is for `U-PREF-PROTO-SEED-001`. It does not supply a reviewer disposition or change the row's canonical suite count.

## What the candidate sources show

- The tracked schema `core/common/src/main/proto/user_preferences.proto` is in the candidate source inventory and declares `encrypted_wallet_seed` at protobuf field 3.
- No Google protobuf Gradle plugin, `protoc`, or `src/main/proto` source-set wiring was found in the candidate's tracked Gradle/TOML/property files. The only protobuf build references are the `protobuf-plugin = "0.9.4"` version-catalog entry and `implementation(libs.kotlinx.serialization.protobuf)`. See `gradle-search.txt`. This establishes only that the checked-in Gradle build does not wire the `.proto` file; it does not exclude external consumers.
- The active `UserPreferences` data class uses `kotlinx.serialization.protobuf.ProtoNumber`. Fields 1–8 correspond in number and type to the `.proto`; Kotlin fields 9 (`bluetoothTransport`) and 10 (`bluetoothTransportSelectedAtEpochMillis`) are absent from the schema. Treat this as schema drift if the `.proto` is intended to describe the active serialized message. Do not infer which side is authoritative.
- `createUserPreferencesDataStore` selects `UserPreferencesSerializer`, which encodes/decodes the Kotlin model via Kotlinx `ProtoBuf`. Capture reports show `UserPreferencesSerializerTest` 8/8 and `UserPreferencesDataStoreTest` 1/1, no failures/errors/skips. The serializer tests cover round trips, sanitized malformed-input handling, and clearing its temporary encoded byte-array buffer on normal and exceptional exits.

The exact-candidate source snapshots are included in `candidate-sources/`; captured reports are at the manifest-bound paths. Additional seed-provider context includes the 17-case host `WalletMasterSeedProviderTest` (mock encryption only) and the 7/7 API 29 Mi A2 plus 7/7 API 35 ATD `LocalProfileLifecycleTest` reports. The latter uses an Android Keystore-backed wrapper and synthetic files, and checks the persisted value is nonempty and contains no spaces; that is limited evidence, not a complete plaintext scan or secure-deletion claim. The provider host test uses a mocked wrapper and cannot establish production cryptographic behavior.

## Security scope and limits

Tests use synthetic strings. These reports establish in-repository serialization/data-store behavior only. They do not show that this `.proto` generates production code, nor prove encryption, erasure of the `encryptedWalletSeed` Kotlin `String`, heap cleanup, provider/native copies, or database/WAL/physical-media erasure. The serializer's `finally` clears only the temporary encoded `ByteArray` passed to `withClearedBytes`; do not broaden that into a claim about all in-memory or persisted copies.

The canonical CSV row remains `matching_suite_count=0`; its five reviewer fields remain blank. A reviewer may use this map to reassess inventory relevance, the active persistence path, schema drift, and remaining security evidence gaps.

Run `python verify-evidence.py` from this directory to verify candidate binding, source hashes, field-number mapping, build search, and report hashes.
