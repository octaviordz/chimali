# Candidate 3b event-sourcing owner slice — 2026-11-23

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Scope: nine candidate usage rows with directly applicable assertions for passkey command/event/state buffer ownership, snapshot/trace/exception/event diagnostic redaction and selected failure cleanup. Aggregate-service contract, generic domain-event contract, Vault command/decider/state cleanup and the legacy char-array serializer remain residual because the retained reports do not independently assert their owner cleanup/serialization contracts.
- The exact candidate `:core:domain:testAndroidHostTest` suite retained 103 passing tests across 23 XML reports. The six directly relevant XML reports below contain 22 passing tests with zero failures/errors. No tests were run in this review turn; this review used retained exact-candidate source/test hashes and XML.
- Host assertions do not establish iOS/native behavior, external callers, serializer output beyond any direct assertion, process/heap absence, immutable String lifetime, or database/provider/platform retention.

## Candidate source hashes

| Source | SHA-256 |
|---|---|
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/passkey/PasskeyCommand.kt` | `1DA4605472EFCB8421110FEBFE1045A9C72B89EF34A3C26D6E252894C3E1B41B` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/passkey/PasskeyDecider.kt` | `5C0041CE4169CDEC940BA96D36E5F3917984902AF539AF3FA53709484B69F475` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/passkey/PasskeyEvent.kt` | `38FC517506C802A0844C7B6D35BFFD9779A050208921B8C6C7A65C523D945324` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/passkey/PasskeyState.kt` | `20B5D7855601747970F8341FB8EBBF0006F6BC95A9D33E9322E5A7F8A5A54B6F` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/OptimisticConcurrencyException.kt` | `94AA97B41A3D9AA45665DE59FEF1A36EB949D6869DA4A85F8CAB13623A66FE65` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/Snapshot.kt` | `B4E310C65A41F0A38C639AAC1A1EA2E347F6BDCCC83FE78087B90267F650E211` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/TraceEntry.kt` | `F293B78C66B6608720F6EC7758B3B07B61351F23F02DA163D5A467856B7A21A9` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/vault/VaultEvent.kt` | `8206205F7B1B9EBB9C1187D4D280D3BC5E94D942FA2E27E431926D5066E97FA9` |

## Candidate test-source hashes

| Test source | SHA-256 |
|---|---|
| `core/domain/src/commonTest/kotlin/com/chimali/core/domain/eventsourcing/passkey/PasskeyDeciderTest.kt` | `ED05DE0F9DECD01C76B61331877BDBB78C4CD8B92EAA3AC907862B52CC8D6604` |
| `core/domain/src/commonTest/kotlin/com/chimali/core/domain/eventsourcing/passkey/PasskeyEventPrivacyTest.kt` | `4047BD77E592F728B3858DEEA176A8EF30F265731C4EBB69F0248F682AABBBDE` |
| `core/domain/src/commonTest/kotlin/com/chimali/core/domain/eventsourcing/vault/VaultEventPrivacyTest.kt` | `D2F5C0EC5F7CEB589EFA045E3E872D7358494CE7FBD39E1A2609B23FF7C71A40` |
| `core/domain/src/commonTest/kotlin/com/chimali/core/domain/eventsourcing/SnapshotPrivacyTest.kt` | `070B546D46D9DF98016E0C36B8B47DAE765DCA305CFEA6B930DFB11FE67684F4` |
| `core/domain/src/commonTest/kotlin/com/chimali/core/domain/eventsourcing/TraceEntryPrivacyTest.kt` | `0D5BA1CB2878C1C6369830A4A5640BB3CE799C70A17EF1F51ECFEDA57862F26F` |
| `core/domain/src/commonTest/kotlin/com/chimali/core/domain/eventsourcing/OptimisticConcurrencyExceptionPrivacyTest.kt` | `5252A071632D7CD987F1D45912283FB3A38C3E81D58E3BC086C43CD6BC035195` |

## Retained directly relevant candidate host reports

| JUnit XML | Tests | Failures | Errors | SHA-256 |
|---|---:|---:|---:|---|
| `TEST-com.chimali.core.domain.eventsourcing.passkey.PasskeyDeciderTest.xml` | 17 | 0 | 0 | `5E45319BD09EAB91734B8223218354A2C82F1C663544D82EB05D25B7E9C2E814` |
| `TEST-com.chimali.core.domain.eventsourcing.passkey.PasskeyEventPrivacyTest.xml` | 1 | 0 | 0 | `2C4035F434A1155B685EED1F6EDEFCD1F18CB21FF16CEEA24C23549553B3270C` |
| `TEST-com.chimali.core.domain.eventsourcing.vault.VaultEventPrivacyTest.xml` | 1 | 0 | 0 | `CC0D0026436B38A35C7FFB1E13A0C736BC5C45330CD543EEB30F458148E4A049` |
| `TEST-com.chimali.core.domain.eventsourcing.SnapshotPrivacyTest.xml` | 1 | 0 | 0 | `7A0DD0AA6EF91A3FC2E5B7053339E503260E376E18E9A1D0553E2F484B4F25DC` |
| `TEST-com.chimali.core.domain.eventsourcing.TraceEntryPrivacyTest.xml` | 1 | 0 | 0 | `E0A787A983EE01C124E36347D71B960268688111894F89B6A320FF9974BF9D63` |
| `TEST-com.chimali.core.domain.eventsourcing.OptimisticConcurrencyExceptionPrivacyTest.xml` | 1 | 0 | 0 | `FBCFC898E59D6080D78CE12674BC85738B944AFB9C41F480C6A8AE1864A528B7` |

## Assertion map and limits

| Usage ID | Retained assertion scope | Still open |
|---|---|---|
| `U-FIDO-PASSKEY-COMMAND-ID-OWNER-001` | `PasskeyDeciderTest` checks independent command/event credential-ID arrays, source preservation and explicit erasure of transferred owners. | Other metadata field lifetimes, terminal failure classes beyond injected copy/build failures and caller/heap lifetime remain open. |
| `U-FIDO-PASSKEY-DECIDER-ID-COPY-001` | `PasskeyDeciderTest` injects partial-copy and construction failures, asserts staged mutable arrays are zeroed, and checks state evolution copies remain independent. | External borrowers, platform/provider copies and process/heap absence remain open. |
| `U-FIDO-PASSKEY-EVENT-ID-OWNER-001` | The same host suite verifies event ID ownership and explicit event buffer erasure; `PasskeyEventPrivacyTest` also checks generic aggregate-ID redaction. | Event persistence/serializer/DAO copies and caller lifetime remain open. |
| `U-FIDO-PASSKEY-STATE-ID-OWNER-001` | The host suite verifies evolved state owns an independent mutable ID buffer, state diagnostic redaction and explicit erasure. | Downstream database/provider/native copies and heap lifetime remain open. |
| `U-OPTIMISTIC-CONCURRENCY-MESSAGE-001` | The exception privacy test checks the fixed message while confirming the synthetic aggregate ID remains available only through the explicit field. | Other exception consumers and cause/lifetime behavior remain open. |
| `U-SEC065-CORE-034-SNAPSHOT` | The snapshot privacy test checks generic formatting omits aggregate and materialized state markers while fields remain accessible. | Serializer/storage/UI/heap retention remain open. |
| `U-SEC065-CORE-034-TRACE` | The trace privacy test checks description and metadata markers are absent from generic formatting while explicit fields remain accessible. | Trace destination/output matrix and consumer/heap lifetime remain open. |
| `U-SEC065-CORE-035-PASSKEY-EVENT` | The event privacy test checks aggregate-ID markers are absent from generic formatting for registered/authenticated/deleted events. | Other event payload fields, serializer/storage copies and lifecycle cleanup remain open. |
| `U-SEC065-CORE-035-VAULT-EVENT` | The event privacy test checks aggregate ID/title/identity markers are absent from generic formatting for created/updated/deleted events. | Payload serializer behavior, explicit event erasure lifecycle and storage/provider copies remain open. |

This is a scoped source/test reassessment, not a complete event-sourcing retention audit. T121 remains open.
