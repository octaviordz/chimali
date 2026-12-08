# T168 reviewer correction request — preferences protobuf row (d441834)

## Purpose

Request focused reassessment of `U-PREF-PROTO-SEED-001` from the d441834 independent review. This note does not change the reviewer’s disposition or assert storage/heap erasure.

## Candidate-bound implementation and tests

The review says the `.proto` file is unwired in Gradle and `matching_suite_count=0`, leaving `encryptedWalletSeed` unverified. The `.proto` file is indeed not compiled by a protoc Gradle plugin. It is a parallel schema declaration; the live DataStore model is Kotlin `UserPreferences`, annotated with `@ProtoNumber(1..10)`, and `UserPreferencesSerializer` uses `kotlinx.serialization.protobuf.ProtoBuf`. `core/common/build.gradle.kts` applies Kotlin serialization and includes the kotlinx protobuf runtime.

The exact d441834 capture `d2175280-e3fd-4a37-af7d-72d67084169b` includes:

- `UserPreferencesSerializerTest`: 8/8 passed, report SHA-256 `e81d7975118c131b09483481914cffd7e7050df7a7d53be7103030b95a722896`.
- `testSerializationAndDeserialization` round-trips `encryptedWalletSeed` and preference fields, including Bluetooth fields 9–10.
- `temporarySerializedBytesAreClearedAfterSuccessfulUse` and `temporarySerializedBytesAreClearedWhenUseThrows` assert zeroing of temporary serialization buffers.
- `WalletMasterSeedProviderTest`: 17/17 passed, report SHA-256 `8d75c312fa9728ee34cf3889fc7839f2de9e728dbdcd7b90b230c6c86caa6153`; it includes encryption failure cleanup, malformed ciphertext handling, mnemonic recovery cleanup, and owner/session lifecycle cases.

Candidate source identities: `UserPreferences.kt` SHA-256 `425a2e508e3e2bedd55c982e6dcef139a4e83ecb75c80fcb4577f01ddcef5c4c`; `UserPreferencesSerializer.kt` SHA-256 `b9746dec26dfb8033eb3dd9f97fca5d543a39a148af1fcb82b6526372606abb9`; `user_preferences.proto` SHA-256 `aaae014384d1ec9104793635963f0e0739ccd3a30b787aa00de8f855961849df`. All are from candidate `d44183459dc63d8c4cd18a3cccf344f592f0bcea`.

## Limits and requested correction

The stored `encryptedWalletSeed` is an immutable `String` containing encrypted data and is retained by DataStore for future use. These host tests show serialization-buffer clearing and selected provider paths; they do not prove Android DataStore file, backup, WAL, native/provider, heap, or physical-media erasure, nor do they make the standalone `.proto` file an active Gradle-generated source.

Please reassess `U-PREF-PROTO-SEED-001` against the actual Kotlin ProtoBuf model and the exact-candidate test reports. If it remains Unresolved because ciphertext-string lifetime or storage erasure is outside the asserted evidence, update the rationale to distinguish that limitation from the fact that the parallel `.proto` file is not compiled and its row's automated source/test crosswalk is zero. Keep the overall disposition Pending and T168 open.
