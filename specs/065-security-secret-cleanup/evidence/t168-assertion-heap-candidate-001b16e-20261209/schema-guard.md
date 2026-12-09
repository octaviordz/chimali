# Preference schema consistency guard

Candidate `001b16ede1bf031ec7cca9582d42c99a6b5498c8`, tree `50a6aeec2ba16c0267a7da4f311e927dceae4782`, adds `verifyUserPreferencesProtoSchema` to `core/common/build.gradle.kts` and makes `:core:common:check` depend on it.

The guard parses scalar field number, proto name and supported scalar type from `core/common/src/main/proto/user_preferences.proto`, then compares them with the `@ProtoNumber` properties and Kotlin types in `UserPreferences.kt`. It fails closed for duplicate field numbers/names, unsupported schema types and mismatched/missing fields. The `.proto` file is a language-neutral schema contract here; it is not generated into, or used as, the multiplatform serialization runtime.

Validation recorded for this candidate:

- `:core:common:check` passed with the valid schema/model pair.
- Controlled mismatched-type, duplicate-number, duplicate-name and unsupported-type variants were each rejected by the guard.
- The proto was restored and the final `:core:common:check` passed.

This is a structural consistency safeguard. It does not prove datastore migration correctness, ciphertext safety, serializer compatibility across all historical data, or independent acceptance of `U-PREF-PROTO-SEED-001`.

Exact candidate file SHA-256 values are in `capture-manifest.json`.
