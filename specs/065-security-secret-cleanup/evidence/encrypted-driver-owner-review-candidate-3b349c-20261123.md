# Candidate 3b encrypted database driver owner/outcome review — 2026-11-23

- Candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production usage: `U-ENCRYPTED-DRIVER-FACTORY-001`, `EncryptedDriverFactory.kt`; exact candidate source SHA-256 `9FA562C3A46AF21C4A382958024C3147C213D0E4F535E7D9F6448A2C38A7BF93`.
- Test usage: `U-ENCRYPTED-DRIVER-TEST-001`; exact candidate test-source SHA-256 `34609D781D5C6837F813491AE42AAD7D07DA177C38638E552B351C5C4DF9757C`.
- Execution evidence: `EncryptedDriverFactoryTest` passed 9/9 in candidate host run. XML SHA-256 `68FD5A3F73662E16CB43DA39C5F3706FA87C544D546EAA65AD3173DE62ABDE38`.

## Source and assertion scope

The candidate source clears the local encoded-password and PBKDF2 block buffers in `finally`, clears the prior and final HMAC work buffers during PBKDF2, clears an incomplete derived output on exceptional exit, and returns the completed derived key to its caller. Driver construction clears the derived key in `finally` and the provider-returned seed copy in an outer `finally`. It passes the key to `Key.raw(..., fillKey = true)` and then to the SQLiteMC factory; the native/provider copies are outside the Java-level erasure proof. Integrity failures log only the fixed message `Database integrity check failed`; the created driver is closed in `finally`, with selected close exceptions suppressed.

The nine passing tests assert: deterministic 256-bit derivation while preserving the borrowed input; rejection of an empty seed; null master seed failure; successful create/reopen and database integrity; erasure of the owned root copy after driver-creation failure; preservation of database marker and sidecar contents plus root-copy erasure after open failure; false for an absent database; fail-closed behavior for an unopenable database; and omission of a runtime exception class name from the captured diagnostic.

## Remaining outcome gaps

The scoped tests do not prove provider/native key-copy erasure, all cryptographic-provider exceptions during PBKDF2, all schema/driver-construction failure points, close failure behavior beyond source inspection, or database/WAL/SHM/journal/backup retention and deletion behavior on Android/OEM filesystems. They also do not provide heap/native memory evidence. No boundary IDs are assigned in the inventory row; applicability still needs a source-based rationale. Test execution and this scoped review therefore do not close the complete owner terminal-outcome matrix; T121 remains open.