# EncryptedDriverFactory diagnostic source review — candidate 3b

- Date: 2026-11-24.
- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `core/database/src/main/java/com/chimali/core/database/EncryptedDriverFactory.kt`.
- Source SHA-256: `9fa562c3a46af21c4a382958024c3147c213d0e4f535e7d9f6448a2c38a7bf93`.
- Candidate comparison: source matches the frozen candidate path byte-for-byte. Inspected all three Kermit warning lines, integrity-check inputs, driver closure, and test evidence.
- Review type: implementer static source trace, not independent acceptance or runtime evidence.

## Source findings

`verifyIntegrity(name)` checks whether the named database file exists and, if present, opens a driver and executes fixed SQL `PRAGMA integrity_check`. Its `SQLiteException`, `IllegalStateException`, and `IllegalArgumentException` catches all emit the same fixed `Database integrity check failed` warning and return `false`. None passes the exception, class, message, SQL, database name/path, or integrity-check result into the logger. The `finally` block silently suppresses those same exception classes from `driver.close()`. Other exception classes are not caught here and may propagate without this logger; this review does not claim they become a fixed diagnostic.

The encrypted-driver construction path derives and clears owned key buffers, but failures outside the three `verifyIntegrity` catches are not covered by this diagnostic result. The warning itself does not serialize the key, seed, mnemonic, database name or path.

## Corroborating evidence and limits

- `evidence/t122-encrypted-driver-factory-host-candidate-3b349c-20261123.md` reports a 1/1 host injection test capturing the source Kermit output and checking that synthetic exception class/message details are absent.
- `evidence/t122-encrypted-driver-factory-physical-api29-api35-candidate-3b349c-20261123.md` reports the malformed-database warning through process-filtered Logcat on physical Mi A2/API 29 and ASUS/API 35, with synthetic mnemonic/seed/path/error markers absent. The unique temporary application ID was removed after the run; the normal package was not replaced.
- `evidence/t122-encrypted-driver-factory-configured-api35-candidate-3b349c-20261123.md` provides the API 35 configured output record.

The configured evidence covers the named malformed-database integrity branch and debug/test Logcat, not private-file, release/R8 production signing/mappings, rotation/fallback, other driver failures, provider/native retention or additional OEM behavior. No unsafe value was identified in these three logger expressions; T122 remains open.
