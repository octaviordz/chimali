# Independent security review — six interface ownership rows

Please assess six rows previously Unresolved in the 9972d843 review for exact candidate `96ca29ef41305266b89f5d30eca7ce49aba21216` / tree `a28534d2786e05182d130a8e4c65bd189265c52a`, capture `273476c8-9b41-4fe1-bbd2-4c7230c772af`:

- `U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001`: AggregateService interface-typed suite, 16/16; tests state ownership/cleanup, retries and cancellation for one implementation.
- `U-CORE-DOMAIN-SNAPSHOT-REPOSITORY-CONTRACT-001`: SnapshotRepository interface-typed ownership case, within 7/7 suite.
- `U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001`: EventStoreRepository interface-typed ownership case, within 9/9 suite.
- `U-CRYPTO-AES-GCM-API-001`: `EncryptedMetadataService` ownership case.
- `U-CRYPTO-HMAC-API-001`: `MetadataLookupTokenService` ownership case.
- `U-SEC-MASTER-SEED-GENERATOR-API-001`: `MasterSeedGenerator` ownership case. The security API suite passed 3/3.

For every row, assess assertions, runtime and heap applicability, and disposition. These are host/JVM tests of one current implementation per API with synthetic values; they do not establish cross-implementation behavior, provider/native/OS erasure, device heap behavior, SQLite/WAL/media erasure, production R8/signing, or hosted integration. The trusted comparison against the published AGP 9.5.1 transformed target passed floors, compatibility and regression. It remains transformed-target-only and promotion-ineligible.

Complete all five reviewer columns per row and return reviewer identity/role, date, rationale, accepted limits and a SHA-256 manifest. Do not carry forward earlier dispositions for these rows without reassessment. This six-row packet consolidates the earlier two- and five-row packets; those packets remain unchanged. T168 remains open.
