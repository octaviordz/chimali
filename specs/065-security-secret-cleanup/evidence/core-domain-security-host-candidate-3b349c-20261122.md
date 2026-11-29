# Candidate 3b core-domain and core-security host suites — 2026-11-22

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Clean detached candidate checkout; Windows; Gradle 9.6.0; JDK 25.
- Invocation: `.\gradlew.bat :core:domain:testAndroidHostTest :core:security:testAndroidHostTest --console=plain --no-daemon --rerun-tasks`.
- BUILD SUCCESSFUL; 27 tasks executed.
- `:core:domain:testAndroidHostTest`: 103 tests/23 reports; zero failures/errors/skips.
- `:core:security:testAndroidHostTest`: 73 tests/13 reports; zero failures/errors/skips.
- Aggregate: 176 tests across 36 reports; zero failures/errors/skips.

| Report | Tests | Failures | Errors | Skipped | SHA-256 |
|---|---:|---:|---:|---:|---|
| `domain/TEST-com.chimali.core.domain.eventsourcing.OptimisticConcurrencyExceptionPrivacyTest.xml` | 1 | 0 | 0 | 0 | `FBCFC898E59D6080D78CE12674BC85738B944AFB9C41F480C6A8AE1864A528B7` |
| `domain/TEST-com.chimali.core.domain.eventsourcing.passkey.PasskeyDeciderTest.xml` | 17 | 0 | 0 | 0 | `5E45319BD09EAB91734B8223218354A2C82F1C663544D82EB05D25B7E9C2E814` |
| `domain/TEST-com.chimali.core.domain.eventsourcing.passkey.PasskeyEventPrivacyTest.xml` | 1 | 0 | 0 | 0 | `2C4035F434A1155B685EED1F6EDEFCD1F18CB21FF16CEEA24C23549553B3270C` |
| `domain/TEST-com.chimali.core.domain.eventsourcing.SnapshotPrivacyTest.xml` | 1 | 0 | 0 | 0 | `7A0DD0AA6EF91A3FC2E5B7053339E503260E376E18E9A1D0553E2F484B4F25DC` |
| `domain/TEST-com.chimali.core.domain.eventsourcing.TraceEntryPrivacyTest.xml` | 1 | 0 | 0 | 0 | `E0A787A983EE01C124E36347D71B960268688111894F89B6A320FF9974BF9D63` |
| `domain/TEST-com.chimali.core.domain.eventsourcing.vault.VaultDeciderTest.xml` | 6 | 0 | 0 | 0 | `08AFAC849527BDFD6C0479C09787414CB78D7037EEC57A153C90FB4CED509503` |
| `domain/TEST-com.chimali.core.domain.eventsourcing.vault.VaultEventPrivacyTest.xml` | 1 | 0 | 0 | 0 | `CC0D0026436B38A35C7FFB1E13A0C736BC5C45330CD543EEB30F458148E4A049` |
| `domain/TEST-com.chimali.core.domain.exception.DomainExceptionPrivacyTest.xml` | 1 | 0 | 0 | 0 | `C18DF4544B6BACA39888D4154AC5058641E7B3AB25C8B08A331DDE71E0896384` |
| `domain/TEST-com.chimali.core.domain.model.ConsentSummaryOwnershipTest.xml` | 2 | 0 | 0 | 0 | `CB4FA561030ADC18C52EB8491E9945E4DB8963C91A54BDF0D6A3784B3A6D3734` |
| `domain/TEST-com.chimali.core.domain.model.CredentialDiagnosticPrivacyTest.xml` | 1 | 0 | 0 | 0 | `7103FEDE7F40EF5731DE8824252C2130E0FDA6345491C36D083EC8F2C96405BA` |
| `domain/TEST-com.chimali.core.domain.model.CredentialKeyDescriptorTest.xml` | 3 | 0 | 0 | 0 | `1A062A0238790A3ECF1D69278A5085DC7F0AF21F9241CCE1FCA67A1740F01AE0` |
| `domain/TEST-com.chimali.core.domain.model.CredentialProtectionPolicyTest.xml` | 4 | 0 | 0 | 0 | `AF5148DBABB1400CF43E2B7F4B3D6F49093B2BC21C9D811B2C4DCA5D3705114B` |
| `domain/TEST-com.chimali.core.domain.model.CredentialSummaryApiPrivacyTest.xml` | 4 | 0 | 0 | 0 | `7D544CCCC31BF8DDEFE3F7B454AF5578ED6188048820CEEA67D3332F83427DCD` |
| `domain/TEST-com.chimali.core.domain.model.PasskeyTest.xml` | 3 | 0 | 0 | 0 | `8B1AE4AFB3002678DCBF60734CD3156D7CC25D7BB24914D8AC9F372ED47F62B0` |
| `domain/TEST-com.chimali.core.domain.model.RelyingPartyOwnershipTest.xml` | 4 | 0 | 0 | 0 | `5F630F28D6A18B30B290F1152E8842007C330468095A2D60DCFA6B2B2CD16E45` |
| `domain/TEST-com.chimali.core.domain.model.RelyingPartyTest.xml` | 11 | 0 | 0 | 0 | `6E052B36D8C74AA05833F5D9B155238EB9D8304C2D958B493CB1D8CE8C8ACF4D` |
| `domain/TEST-com.chimali.core.domain.model.SensitiveTextTest.xml` | 11 | 0 | 0 | 0 | `11B8FB89588B8B94E64D3F3155FC577E6F62017E7E97AC9BF180A33A183D9E30` |
| `domain/TEST-com.chimali.core.domain.model.UserConsentRecordBehaviorTest.xml` | 14 | 0 | 0 | 0 | `56AA7420B0CB3D1EFFC3123EB06793393100C2BA1140EBDC2D87241B1500DF04` |
| `domain/TEST-com.chimali.core.domain.repository.CredentialRepositoryTest.xml` | 3 | 0 | 0 | 0 | `4FE84FFFB45446B7066C9F1B6B6FA5D950E92F3BC38098AF55FF0F8B78ED121E` |
| `domain/TEST-com.chimali.core.domain.valueobject.CredentialIdTest.xml` | 9 | 0 | 0 | 0 | `275DE148326A7AD41A8B3A1754DBC70AA6A42D1272013D094A2B05CA136592C6` |
| `domain/TEST-com.chimali.core.domain.valueobject.RpIdPrivacyTest.xml` | 1 | 0 | 0 | 0 | `00EE108B9E27CEC09E56D62743BB58427C43E48AAD31A56ED14C92C9953EC639` |
| `domain/TEST-com.chimali.core.domain.valueobject.SecureRandomStatusTest.xml` | 3 | 0 | 0 | 0 | `53CE8B7995332ABE77D326940DC84ED6F8A2B0EA6BC6DB16C4ED1489DA91B527` |
| `domain/TEST-com.chimali.core.domain.valueobject.UserIdPrivacyTest.xml` | 1 | 0 | 0 | 0 | `10A8191B8FB50D1842E0AFF9AEA9FABDE511DBEF1C095FB1D5473560F05AACA9` |
| `security/TEST-com.chimali.core.security.biometrics.UnusedPlatformUserVerificationApiTest.xml` | 1 | 0 | 0 | 0 | `72560AF2057B12EDAF142DDB788E8F8B14C6EBD040EF9419847CA98558CA0F23` |
| `security/TEST-com.chimali.core.security.di.SecurityModuleTest.xml` | 2 | 0 | 0 | 0 | `B4B1907081A5CB34AF67816612BBA556366790CB7BE026309A03E2ACDCABBB31` |
| `security/TEST-com.chimali.core.security.hdkeys.HdkP256Test.xml` | 6 | 0 | 0 | 0 | `7B1C5A547CB1FBB146298458C1FD368ECBF597C2EBE9DEC5444D6EFD462C4762` |
| `security/TEST-com.chimali.core.security.hdkeys.HkdfSha256Test.xml` | 9 | 0 | 0 | 0 | `CF1A98856C239AC3B5BBCF2E1F3C2BA0A447EB9A90C88D17533C5CAD18A6910F` |
| `security/TEST-com.chimali.core.security.hdkeys.P256GroupTest.xml` | 9 | 0 | 0 | 0 | `DC46202B7862941CCF663D2ACBCB5E22D6B9F189C4DCF070A86407C10A1CC7C3` |
| `security/TEST-com.chimali.core.security.hdkeys.P256ParentKeyDerivationTest.xml` | 3 | 0 | 0 | 0 | `EB765B485966AEA2978DD57C48AF5A1CBE5E54B1B920A92BF792C5C5751C8AFD` |
| `security/TEST-com.chimali.core.security.impl.AesEncryptionManagerTest.xml` | 4 | 0 | 0 | 0 | `B1064C399C2E38B714A5D705788C90A599D6A1D7A019621E8C3AAEFF9A8152AA` |
| `security/TEST-com.chimali.core.security.impl.AesGcmEncryptedMetadataServiceTest.xml` | 15 | 0 | 0 | 0 | `4C0A1F3340FE820E799A65950FBFD512C650EE0396B060DDDAE61049D77F0F9D` |
| `security/TEST-com.chimali.core.security.impl.Bip39MasterSeedGeneratorTest.xml` | 13 | 0 | 0 | 0 | `6EE571A7B9A6C3C1682770C997701093C65E2715C049A273E7A6B874509F53B2` |
| `security/TEST-com.chimali.core.security.impl.EventStoreKeyProviderImplTest.xml` | 3 | 0 | 0 | 0 | `70A951ADEE93FF04DFA4CBC46BDC6151C576D66EDA13A887086BA444909AB4A4` |
| `security/TEST-com.chimali.core.security.impl.HmacMetadataLookupTokenServiceTest.xml` | 5 | 0 | 0 | 0 | `E0BB6A5DB927FBAC2F40C2BCECFF57B1AD06EA00A06D17CB73DD6BD103EDD47E` |
| `security/TEST-com.chimali.core.security.memory.ErasableCharBufferTest.xml` | 2 | 0 | 0 | 0 | `08BAAAA233FD81E257AEE63C951232C238A46DA68E09CA1C17C91D39F67B340F` |
| `security/TEST-com.chimali.core.security.platform.ResourceLoaderTest.xml` | 1 | 0 | 0 | 0 | `FAC6DC3A8E96D785F6EED3DC67DEB9E2EE08BB9CE3D975CDBA8A2EB37932EAE1` |

These runs demonstrate only the executed host assertions. They do not close all-owner outcome mapping, platform/provider/native retention, device behavior or heap-root findings; T121 remains open.
