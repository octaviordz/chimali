# Independent security review: five ownership API rows

Review these five currently Unresolved rows against the exact candidate `96ca29ef41305266b89f5d30eca7ce49aba21216` / tree `a28534d2786e05182d130a8e4c65bd189265c52a`, capture `273476c8-9b41-4fe1-bbd2-4c7230c772af`:

- `U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001`: interface-typed `AggregateService` test suite, 16/16; relevant report includes state transfer/cleanup, retry and cancellation cases for one implementation.
- `U-CORE-DOMAIN-SNAPSHOT-REPOSITORY-CONTRACT-001`: interface-typed `SnapshotRepository` case; suite 7/7; checks borrowed save buffers and separate caller-owned reads.
- `U-CRYPTO-AES-GCM-API-001`: `EncryptedMetadataService` case in `SecurityApiOwnershipContractTest`, 1 relevant case; the full suite passed 3/3.
- `U-CRYPTO-HMAC-API-001`: `MetadataLookupTokenService` case in the same suite; 1 relevant case.
- `U-SEC-MASTER-SEED-GENERATOR-API-001`: `MasterSeedGenerator` case in the same suite; 1 relevant case.

For each row, assess the assertions, runtime/heap applicability and disposition. The tests use host/JVM execution and synthetic inputs; they cover one current implementation per API and do not establish every implementation, provider/native erasure, device heap behavior, WAL/media erasure, production R8/signing or hosted integration. The canonical comparison passed floors, compatibility and regression against the published AGP 9.5.1 transformed-target baseline; it remains comparison-only and promotion-ineligible.

Complete the five reviewer fields for each row, identify reviewer/role and date, state narrow accepted scope and limitations, and return a SHA-256 manifest. Do not carry forward prior candidate dispositions for these rows without reassessment. The separately prepared two-row packet is retained unchanged; this five-row packet consolidates those rows with the crypto API rows for reviewer convenience. T168 remains open.
