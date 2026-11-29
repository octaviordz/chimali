# Candidate 3b core-data and core-database host suites — 2026-11-23

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Clean detached candidate checkout; Windows; Gradle 9.6.0; JDK 25.
- Invocation: `.\gradlew.bat :core:data:testDebugUnitTest :core:database:testDebugUnitTest --console=plain --no-daemon --rerun-tasks`.
- BUILD SUCCESSFUL; 51 tasks executed.
- `:core:data:testDebugUnitTest`: 50 tests/9 reports; zero failures/errors/skips.
- `:core:database:testDebugUnitTest`: 12 tests/2 reports; zero failures/errors/skips.
- Aggregate: 62 tests across 11 reports; zero failures/errors/skips.

| Report | Tests | Failures | Errors | Skipped | SHA-256 |
|---|---:|---:|---:|---:|---|
| `core-data/TEST-com.chimali.core.data.eventsourcing.EventStorePartialDecodeOwnershipTest.xml` | 1 | 0 | 0 | 0 | `914FEEB4FC9509BDD096CCB436A1D66B85D2049A6E53735287B14DB1848E4B00` |
| `core-data/TEST-com.chimali.core.data.eventsourcing.EventStoreRepositoryImplTest.xml` | 8 | 0 | 0 | 0 | `53C4A0E894D971EEA0726A3AD6A21FBA386FFB06EA2F1B9C806391ABE19E3045` |
| `core-data/TEST-com.chimali.core.data.eventsourcing.SnapshotRepositoryImplTest.xml` | 6 | 0 | 0 | 0 | `2F5D97E9EF781ADE1B205C4C127F45168A6B503BA0A248E8B41AB9A57E8A08C3` |
| `core-data/TEST-com.chimali.core.data.eventsourcing.VaultAggregateServiceImplIntegrationTest.xml` | 1 | 0 | 0 | 0 | `76730E67F87A3A38EECCCE1EF007FA7714CDAB1CAD9A32ACECC9CC4F0E990F12` |
| `core-data/TEST-com.chimali.core.data.eventsourcing.VaultAggregateServiceImplTest.xml` | 16 | 0 | 0 | 0 | `9E3745555704D1CE0CC7F703ADD78889D0F7CE15D59E63304A605CB1EED095A7` |
| `core-data/TEST-com.chimali.core.data.eventsourcing.VaultAggregateSnapshotReplayOwnershipTest.xml` | 7 | 0 | 0 | 0 | `1963D06680327261A094B1A36AAFC40FCBF311DAC9CDE6179D9F4F679E6106D8` |
| `core-data/TEST-com.chimali.core.data.eventsourcing.VaultMetadataBufferOwnershipTest.xml` | 5 | 0 | 0 | 0 | `B4DCCD127690A09E416842491CBE739863DF65BAD43534CB3E3CD8DA32B57CB4` |
| `core-data/TEST-com.chimali.core.data.eventsourcing.VaultMetadataLegacyCompatibilityTest.xml` | 2 | 0 | 0 | 0 | `3093F86EC3B3DA39ECC5E084EDCE2375941428966105A7A5CEA96FB6C563A9BC` |
| `core-data/TEST-com.chimali.core.data.eventsourcing.VaultMutableJsonCodecTest.xml` | 4 | 0 | 0 | 0 | `9882AF1643FFD23B199ED0405F3F34D856AA6CAC5E92860ABBFAEFFF8D5F42C9` |
| `database/TEST-com.chimali.core.database.EncryptedDriverFactoryTest.xml` | 9 | 0 | 0 | 0 | `68FD5A3F73662E16CB43DA39C5F3706FA87C544D546EAA65AD3173DE62ABDE38` |
| `database/TEST-com.chimali.core.database.SQLiteMCDriverIntegrationTest.xml` | 3 | 0 | 0 | 0 | `9B35038034EFE78A6471E0F95C620B0571922B2D6E713DF30FAD577C662E581E` |

## Test-usage crosswalk

- Candidate inventory source-usage rows in these module test/helper roots: 16.
- Direct suite-name matches: 12; unmatched: 4.

| Usage ID | Source path | Source set | Suite result or gap |
|---|---|---|---|
| `U-ENCRYPTED-DRIVER-TEST-001` | `core/database/src/test/java/com/chimali/core/database/EncryptedDriverFactoryTest.kt` | `test` | com.chimali.core.database.EncryptedDriverFactoryTest (9 tests; TEST-com.chimali.core.database.EncryptedDriverFactoryTest.xml) |
| `U-SQLITEMC-TEST-KEY-CLEANUP-001` | `core/database/src/test/java/com/chimali/core/database/SQLiteMCDriverIntegrationTest.kt` | `test` | com.chimali.core.database.SQLiteMCDriverIntegrationTest (3 tests; TEST-com.chimali.core.database.SQLiteMCDriverIntegrationTest.xml) |
| `U-VAULT-AGGREGATE-INTEGRATION-TEST-OWNER-001` | `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultAggregateServiceImplIntegrationTest.kt` | `test` | com.chimali.core.data.eventsourcing.VaultAggregateServiceImplIntegrationTest (1 tests; TEST-com.chimali.core.data.eventsourcing.VaultAggregateServiceImplIntegrationTest.xml) |
| `U-VAULT-AGGREGATE-OWNER-TEST-001` | `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultAggregateSnapshotReplayOwnershipTest.kt` | `test` | com.chimali.core.data.eventsourcing.VaultAggregateSnapshotReplayOwnershipTest (7 tests; TEST-com.chimali.core.data.eventsourcing.VaultAggregateSnapshotReplayOwnershipTest.xml) |
| `U-VAULT-AGGREGATE-REPLAY-TEST-OWNER-001` | `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultAggregateSnapshotReplayOwnershipTest.kt` | `test` | com.chimali.core.data.eventsourcing.VaultAggregateSnapshotReplayOwnershipTest (7 tests; TEST-com.chimali.core.data.eventsourcing.VaultAggregateSnapshotReplayOwnershipTest.xml) |
| `U-VAULT-AGGREGATE-TEST-OWNER-001` | `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultAggregateServiceImplTest.kt` | `test` | com.chimali.core.data.eventsourcing.VaultAggregateServiceImplTest (16 tests; TEST-com.chimali.core.data.eventsourcing.VaultAggregateServiceImplTest.xml) |
| `U-VAULT-EVENT-STORE-TEST-001` | `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/EventStorePartialDecodeOwnershipTest.kt` | `test` | com.chimali.core.data.eventsourcing.EventStorePartialDecodeOwnershipTest (1 tests; TEST-com.chimali.core.data.eventsourcing.EventStorePartialDecodeOwnershipTest.xml) |
| `U-VAULT-EVENT-STORE-TEST-OWNER-001` | `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/EventStoreRepositoryImplTest.kt` | `test` | com.chimali.core.data.eventsourcing.EventStoreRepositoryImplTest (8 tests; TEST-com.chimali.core.data.eventsourcing.EventStoreRepositoryImplTest.xml) |
| `U-VAULT-FIXTURE-CREATED-001` | `core/data/src/test/resources/vault-legacy-metadata-v1/created.json` | `test` | No direct suite report; helper/fixture applicability remains open |
| `U-VAULT-FIXTURE-SNAPSHOT-001` | `core/data/src/test/resources/vault-legacy-metadata-v1/snapshot.json` | `test` | No direct suite report; helper/fixture applicability remains open |
| `U-VAULT-FIXTURE-UPDATED-001` | `core/data/src/test/resources/vault-legacy-metadata-v1/updated.json` | `test` | No direct suite report; helper/fixture applicability remains open |
| `U-VAULT-FIXTURE-UPDATED-NULL-001` | `core/data/src/test/resources/vault-legacy-metadata-v1/updated-null.json` | `test` | No direct suite report; helper/fixture applicability remains open |
| `U-VAULT-LEGACY-METADATA-COMPAT-TEST-001` | `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultMetadataLegacyCompatibilityTest.kt` | `test` | com.chimali.core.data.eventsourcing.VaultMetadataLegacyCompatibilityTest (2 tests; TEST-com.chimali.core.data.eventsourcing.VaultMetadataLegacyCompatibilityTest.xml) |
| `U-VAULT-METADATA-BUFFER-TEST-001` | `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultMetadataBufferOwnershipTest.kt` | `test` | com.chimali.core.data.eventsourcing.VaultMetadataBufferOwnershipTest (5 tests; TEST-com.chimali.core.data.eventsourcing.VaultMetadataBufferOwnershipTest.xml) |
| `U-VAULT-MUTABLE-JSON-TEST-001` | `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultMutableJsonCodecTest.kt` | `test` | com.chimali.core.data.eventsourcing.VaultMutableJsonCodecTest (4 tests; TEST-com.chimali.core.data.eventsourcing.VaultMutableJsonCodecTest.xml) |
| `U-VAULT-SNAPSHOT-REPOSITORY-TEST-OWNER-001` | `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/SnapshotRepositoryImplTest.kt` | `test` | com.chimali.core.data.eventsourcing.SnapshotRepositoryImplTest (6 tests; TEST-com.chimali.core.data.eventsourcing.SnapshotRepositoryImplTest.xml) |

These runs and crosswalk prove test execution mapping only. They do not prove every production owner terminal outcome, database/WAL/native retention, provider copies or heap-root behavior; T121 remains open.
