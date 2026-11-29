# Candidate 3b core-data event-sourcing owner review — 2026-11-23

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Usage rows scoped: `U-CORE-DATA-DI-VAULT-STORAGE-001`, `U-VAULT-AGGREGATE-OWNER-001`, `U-VAULT-EVENT-SERIALIZATION-001`, `U-VAULT-EVENT-STORE-001`, `U-VAULT-MUTABLE-JSON-CODEC-001`, `U-VAULT-SNAPSHOT-SERIALIZATION-001`.
- Exact candidate production source identities:

| Source path | SHA-256 |
|---|---|
| `core/data/src/main/kotlin/com/chimali/core/data/di/DataModule.kt` | `dc14d0d9faea350a06f9d7c38aac8f49f9ffb20f97a2f9f4f48a305b610840f6` |
| `core/data/src/main/kotlin/com/chimali/core/data/eventsourcing/VaultAggregateServiceImpl.kt` | `18d0a23726eb0792b1a951dc473db9411a1d16b55063605ecb359b28712b60ed` |
| `core/data/src/main/kotlin/com/chimali/core/data/eventsourcing/EventStoreRepositoryImpl.kt` | `4a4d9c673347782081ebe9d1450b181189b09e31e5747bdfb9073bd4e3863642` |
| `core/data/src/main/kotlin/com/chimali/core/data/eventsourcing/VaultMutableJsonCodec.kt` | `7e33b58245bf73f2916c4805b717c45254cc6a9cd3879e7ae906fa07d77870da` |
| `core/data/src/main/kotlin/com/chimali/core/data/eventsourcing/SnapshotRepositoryImpl.kt` | `3d6e6088b01dacc9a14d87c908605a32e118ea618e2a4ad01b2f762c305c00a8` |

## Candidate host evidence and scoped assertions

The exact candidate run `:core:data:testDebugUnitTest :core:database:testDebugUnitTest --console=plain --no-daemon --rerun-tasks` passed 62/62 tests across 11 XML reports. This review uses the directly relevant core-data suites below; it does not equate suite success with complete owner coverage.

| Suite | Passed | XML SHA-256 | Relevant scoped assertions |
|---|---:|---|---|
| `VaultAggregateServiceImplTest` | 16/16 | `9E3745555704D1CE0CC7F703ADD78889D0F7CE15D59E63304A605CB1EED095A7` | State replay, retry exhaustion, returned cause-free failure, and command/event owned mutable-buffer clearing on retry exhaustion and completion paths |
| `VaultAggregateSnapshotReplayOwnershipTest` | 7/7 | `1963D06680327261A094B1A36AAFC40FCBF311DAC9CDE6179D9F4F679E6106D8` | Snapshot/event ownership transfer, replay failure and cancellation cleanup, and no unintended append/snapshot writes |
| `VaultAggregateServiceImplIntegrationTest` | 1/1 | `76730E67F87A3A38EECCCE1EF007FA7714CDAB1CAD9A32ACECC9CC4F0E990F12` | Synthetic aggregate persistence/retrieval integration path |
| `EventStoreRepositoryImplTest` | 8/8 | `53C4A0E894D971EEA0726A3AD6A21FBA386FFB06EA2F1B9C806391ABE19E3045` | Append/read, parser/provider error detail removal, transaction rollback on encryption failure, key cleanup, and decrypted-event buffer cleanup |
| `EventStorePartialDecodeOwnershipTest` | 1/1 | `914FEEB4FC9509BDD096CCB436A1D66B85D2049A6E53735287B14DB1848E4B00` | Previously decoded event buffers are cleared when a later row fails to decode |
| `VaultMutableJsonCodecTest` | 4/4 | `9882AF1643FFD23B199ED0405F3F34D856AA6CAC5E92860ABBFAEFFF8D5F42C9` | Frozen JSON compatibility, mutable round-trip data, and malformed parser detail/input-marker suppression |
| `SnapshotRepositoryImplTest` | 6/6 | `2F5D97E9EF781ADE1B205C4C127F45168A6B503BA0A248E8B41AB9A57E8A08C3` | Snapshot save/load and retention count, synthetic serialization failures without causes or marker disclosure |

`DataModule` binds event, snapshot and aggregate services as qualified Koin singletons. The reviewed tests do not instantiate the production Koin graph or prove singleton shutdown/driver close.

## Remaining owner/outcome limits

The source clears its locally owned plaintext serialization buffers and keys in `finally` paths, clears decoded events on partial failure, and clears aggregate command/event/state buffers on documented non-transfer paths. Successful values are deliberately transferred to callers or repositories. The host fakes and synthetic database tests do not prove provider/native buffer erasure, Android heap/root lifetime, SQLite page/WAL/journal/backup behavior, process/device lifecycle, or safe cleanup after every unexpected failure/cancellation boundary. Not every test is a direct independent assertion for every source usage, and no physical heap claim is made. T121 remains open.