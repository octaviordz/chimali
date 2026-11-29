# Candidate 3b core-domain diagnostic/value-object owner slice — 2026-11-23

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Scope: 12 usage rows covering UserConsentRecord, Passkey/PasskeyId, UserId, CredentialKeyDescriptor, CredentialSummary, DomainException, RelyingParty, SensitiveText, CredentialId and RpId. The source inventory retains the complete usage-to-source links.
- Candidate host suite context: `:core:domain:testAndroidHostTest` retained 103 tests across 23 XML reports with zero failures/errors/skips. The ten directly relevant reports below contain 51 passing test cases. No tests were run in this review turn; evidence is from the retained exact-candidate run.
- These assertions establish only their stated host behaviors. They do not establish serializer or external API reachability beyond the reviewed sources, UI/accessibility copies, database/provider/native copies, process or heap erasure, immutable String lifetime, or persistence/page/WAL/backup cleanup. No boundary ID is assigned on these 12 rows; this scoped diagnostic/value-object pass does not close the canonical boundary reconciliation.

## Candidate source hashes

| Source | SHA-256 |
|---|---|
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/UserConsentRecord.kt` | `373C094B1C13134687BB9FC26D15EC7C05185137F4136B9B4279AA65A40E7F8A` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/Passkey.kt` | `8BB40A3EE95FA4072B446A5B763568DCE00FB927C0ED105B34881E78F30C5A81` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/valueobject/PasskeyId.kt` | `B9EDA9A1DD74F85FAA09A6C3A92C896B4167D322DAD6CDB945AA4EF1C735FBBC` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/valueobject/UserId.kt` | `23DA78B17D72089684DF8933EE1E42CBB91F2796157D4B51B1901E28F22A58BE` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/CredentialKeyDescriptor.kt` | `45159797B5063D31E3B4B7E99D6E529C7BD6653CA94AB74367AB1053145A6BF4` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/CredentialSummary.kt` | `A972AC4299F60E7480AC1AB6442B0AEAAAD15E174EB5D8AAEB9CEC99083F9A28` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/exception/DomainException.kt` | `A7FFAD679FA6E52871F739FB08D904B320F57E9298BFB76A872CEA803A718724` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/RelyingParty.kt` | `DF1494B85ACAB0862B6485911880CD8BCAEC16FB622F0D41CAB0AD219CF9CB76` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/SensitiveText.kt` | `1866FC402119E6CDCEEC600CB35AB3906F04EFA733DB69C43F3F7D95B8B8739F` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/valueobject/CredentialId.kt` | `28104C28CEC6419127ABC9757AFD54AF9105B9ADB502D1C68CE9FF37B5966108` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/valueobject/RpId.kt` | `CAA48F45E38EEDA28CBB91ADDA6A9D5E72836EC6BC85A2C12FF5DDD6815512AB` |

## Retained directly relevant candidate host reports

| JUnit XML | Tests | Failures | Errors | SHA-256 |
|---|---:|---:|---:|---|
| `TEST-com.chimali.core.domain.model.UserConsentRecordBehaviorTest.xml` | 14 | 0 | 0 | `56AA7420B0CB3D1EFFC3123EB06793393100C2BA1140EBDC2D87241B1500DF04` |
| `TEST-com.chimali.core.domain.model.PasskeyTest.xml` | 3 | 0 | 0 | `8B1AE4AFB3002678DCBF60734CD3156D7CC25D7BB24914D8AC9F372ED47F62B0` |
| `TEST-com.chimali.core.domain.valueobject.UserIdPrivacyTest.xml` | 1 | 0 | 0 | `10A8191B8FB50D1842E0AFF9AEA9FABDE511DBEF1C095FB1D5473560F05AACA9` |
| `TEST-com.chimali.core.domain.model.CredentialKeyDescriptorTest.xml` | 3 | 0 | 0 | `1A062A0238790A3ECF1D69278A5085DC7F0AF21F9241CCE1FCA67A1740F01AE0` |
| `TEST-com.chimali.core.domain.model.CredentialSummaryApiPrivacyTest.xml` | 4 | 0 | 0 | `7D544CCCC31BF8DDEFE3F7B454AF5578ED6188048820CEEA67D3332F83427DCD` |
| `TEST-com.chimali.core.domain.exception.DomainExceptionPrivacyTest.xml` | 1 | 0 | 0 | `C18DF4544B6BACA39888D4154AC5058641E7B3AB25C8B08A331DDE71E0896384` |
| `TEST-com.chimali.core.domain.model.RelyingPartyOwnershipTest.xml` | 4 | 0 | 0 | `5F630F28D6A18B30B290F1152E8842007C330468095A2D60DCFA6B2B2CD16E45` |
| `TEST-com.chimali.core.domain.model.SensitiveTextTest.xml` | 11 | 0 | 0 | `11B8FB89588B8B94E64D3F3155FC577E6F62017E7E97AC9BF180A33A183D9E30` |
| `TEST-com.chimali.core.domain.valueobject.CredentialIdTest.xml` | 9 | 0 | 0 | `275DE148326A7AD41A8B3A1754DBC70AA6A42D1272013D094A2B05CA136592C6` |
| `TEST-com.chimali.core.domain.valueobject.RpIdPrivacyTest.xml` | 1 | 0 | 0 | `00EE108B9E27CEC09E56D62743BB58427C43E48AAD31A56ED14C92C9953EC639` |

## Assertion mapping and limits

| Usage IDs | Retained assertion scope | Still open |
|---|---|---|
| `U-CONSENT-MODEL-001` | Synthetic consent metadata is absent from `UserConsentRecord.toString()`; the exact host report also exercises record model behavior. | Optional immutable compatibility fields, SQLDelight/page/WAL/backup/provider copies and database deletion/retention remain open. |
| `U-CORE-PASSKEY-DIAGNOSTIC-OWNER-001`, `U-CORE-PASSKEY-ID-DIAGNOSTIC-OWNER-001` | `PasskeyTest` checks fixed redacted generic representations for a passkey and its ID. | Typed field access, caller lifetime and serializer/provider/native copies remain open. |
| `U-CORE-USERID-DIAGNOSTIC-001` | `UserIdPrivacyTest` checks a synthetic marker is absent and the fixed redacted representation is used. | The immutable String and downstream consumers remain GC-managed and unverified. |
| `U-CREDENTIAL-KEY-DESCRIPTOR-OWNER-001` | `CredentialKeyDescriptorTest` verifies unsupported algorithm text is not reflected in the public error message. | Immutable identifiers, profile transfer and provider/persistence ownership remain open. |
| `U-DOMAIN-CREDENTIAL-SUMMARY-OWNER-001` | `CredentialSummaryApiPrivacyTest` retains the API/serialization privacy regression for the summary model. | UI/Compose borrowers, provider/DAO copies and heap lifetime remain open. |
| `U-DOMAIN-EXCEPTION-TOSTRING-001` | `DomainExceptionPrivacyTest` checks synthetic validation/repository details do not appear in generic exception representations. | Direct properties, explicit cause graphs and downstream consumers remain open. |
| `U-DOMAIN-RELYING-PARTY-OWNER-001` | `RelyingPartyOwnershipTest` exercises independent owner/copy behavior and redacted generic diagnostics. | External serializer/DAO/provider and explicit display conversions remain open. |
| `U-DOMAIN-SENSITIVE-TEXT-COPY-001` | `SensitiveTextTest` covers mutable text copy/ownership and redacted diagnostics. | Allocation-failure injection, downstream immutable conversions, and platform/heap retention remain open. |
| `U-FIDO-CREDENTIAL-ID-DECODE-ERROR-001`, `U-FIDO-CREDENTIAL-ID-DIAGNOSTIC-001` | `CredentialIdTest` covers malformed Base64URL input with cause-free validation behavior and redacted generic ID formatting. | Immutable encoded value lifetime and downstream consumers remain open. |
| `U-RPID-VALUE-PRIVACY-001` | `RpIdPrivacyTest` checks marker omission from generic representation. | Explicit value access, immutable String lifetime and UI/provider consumers remain open. |

All 12 rows remain scoped assessments rather than complete terminal-outcome proofs. T121 remains open.
