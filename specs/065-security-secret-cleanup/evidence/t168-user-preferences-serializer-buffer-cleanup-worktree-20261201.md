# T168 User Preferences Serializer Buffer Cleanup — Modified Worktree

**Date:** 2026-12-01  
**Base candidate:** `0fef38a219f01d17fe438899b45caf523c5b033f` / tree `eef13cad10e47524ed318f00be5c1036ead71a09`  
**Evidence scope:** Modified, uncommitted worktree only; not candidate-bound.

## Change

`UserPreferencesSerializer.readFrom` now clears the temporary serialized `ByteArray` in a `finally` block after decoding, including empty input and decode failures. `writeTo` clears the encoded byte array after the sink write, including write failures. Parse and I/O failures retain only the fixed `Cannot read proto.` message; the underlying exception is not retained as a cause.

The regression test feeds malformed protobuf input and verifies the resulting `CorruptionException` has the fixed message and no cause. Existing round-trip and unknown-field behavior remains covered by the serializer suite.

## Validation

- Command: `.\gradlew.bat :core:common:allTests :core:common:ktlintCheck --no-configuration-cache`
- Result: passed.
- Android host reports: 9; tests: 53; failures/errors/skips: 0.
- `UserPreferencesSerializerTest`: 6 tests; failures/errors/skips: 0.
- `git diff --check` for both changed Kotlin files: passed.
- Source SHA-256: `aa0299d90a255fb015c55ae60b7ed9fb839ca772a3fd39e27f7e0f610c930449`
- Test source SHA-256: `03f334dc79c86245241acce8388fcc168a9afe1a0ee1466d8564e78bb5bdbe98`
- Test XML SHA-256: `d9523faffea6daec210386c8d214c4093ff3483c594e2651e8b9c1d333694846`

## Limits

This change wipes serializer-owned temporary byte arrays and removes parse/I/O causes from the corruption error. It does **not** constrain `UserPreferences.encryptedWalletSeed` to ciphertext, prove that every writer encrypts before persistence, clear immutable strings or Okio/DataStore-owned buffers, or establish file, backup, Android, iOS, provider, or heap erasure. Those outcomes remain unresolved. The source and test changes require a refreshed candidate and candidate-bound review before they can affect T168 disposition.
