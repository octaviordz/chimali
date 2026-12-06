# T168 API owner report crosswalk — candidate 2456a225

This separate reviewer aid links two common security API declarations to concrete implementation tests and JUnit XML reports in the exact candidate capture. It is bound to candidate 2456a2254ef597ccd63e5e34af9626a04c869720 / tree a546944d4dbb5a92c428271ab05e4ab98bbc108f and capture 24f1564c-3386-4f33-9bc8-99ab3c2b8b2c.

The original candidate packet and blank reviewer template are unchanged. Both rows still have zero candidate-owned suite mappings and blank reviewer fields in that template. This crosswalk supplies source/report locations for independent assessment; it makes no coverage or security disposition and does not change a reviewer response.

| Usage row | Candidate implementation test | Exact-candidate report | Result |
| --- | --- | --- | --- |
| U-SEC-MASTER-SEED-GENERATOR-API-001 | Bip39MasterSeedGeneratorTest exercises the concrete Bip39MasterSeedGenerator, which implements MasterSeedGenerator. | candidate-run/reports/tests/core/security/build/test-results/testAndroidHostTest/TEST-com.chimali.core.security.impl.Bip39MasterSeedGeneratorTest.xml | 14 tests, 0 failures, 0 errors, 0 skipped |
| U-SEC-MASTER-SEED-PROVIDER-API-001 | WalletMasterSeedProviderTest exercises the concrete WalletMasterSeedProvider, which implements MasterSeedProvider. | candidate-run/reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.WalletMasterSeedProviderTest.xml | 17 tests, 0 failures, 0 errors, 0 skipped |

The suites instantiate concrete implementations; they do not establish every interface-typed consumer path or every common/platform implementation. The reports are Android Host tests and do not provide device runtime, production R8/signing, heap/provider/native-copy, persistence, or cross-platform evidence. Exact case names and SHA-256/Git blob bindings are in candidate-api-owner-crosswalk.json.

Run python verify-api-owner-crosswalk.py from this directory to verify candidate/tree/run identity, source blobs and hashes, report hashes and XML counts against the capture manifest, exact test case lists, and unchanged blank reviewer rows.
