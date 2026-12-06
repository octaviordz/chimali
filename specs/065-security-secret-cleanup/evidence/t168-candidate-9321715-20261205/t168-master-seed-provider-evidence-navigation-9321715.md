# T168 MasterSeedProvider evidence navigation — candidate 9321715

## Exact-candidate binding

- Candidate commit/tree: `93217150a2639b59cfc425922eb9e28996c28bf0` / `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`.
- Capture run: `1d32ed62-c8db-4f5b-a3f6-c4ebd9fe683d`.
- Interface source: `core/security/src/commonMain/kotlin/com/chimali/core/security/api/MasterSeedProvider.kt`, SHA-256 `c3b6ae058f7bc422820c3ac3208b41f95de79cb4a83d2b88c6349544830e96e7`.
- Production implementation: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProvider.kt`, SHA-256 `987ee0baa4ff9d2ade6285dd6e4152507bae1835ee55e0e3221fd72d4434f57e`.
- Host-test source: `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProviderTest.kt`, SHA-256 `362f28d3bd629dd6922e22a0535267ded504edb44986273f33c7626232e23c5a`.
- Exact-run JUnit report: `candidate-run/1d32ed62-c8db-4f5b-a3f6-c4ebd9fe683d/reports/tests/feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.crypto.WalletMasterSeedProviderTest.xml`, SHA-256 `e7f8c939567fc704db9d51357119702de3ee9affdacd87ec1ab55c35d69e9777`; 17 tests, 0 failures, 0 errors, 0 skips.
- Exact-candidate API 29 mnemonic heap cohort: `heap-api29-20261205/932-api29-mnemonic-20261205_*` and `heap-api29-20261205/heap-evidence-row-map.csv`. The map includes `U-SEC-MASTER-SEED-PROVIDER-API-001` and marks it partial implementation evidence only.
- API 35 mnemonic disposal has no passing result; attempts are incomplete in `heap-api35-20261205/README.md`. Do not transfer API 35 results or prior-candidate heap evidence.

## Test navigation by interface operation

The `WalletMasterSeedProviderTest` report exercises the production implementation's public API methods through its test fixture:

- `withSessionOwner`, `cancelSessionOwners`, `sessionGeneration`, `isSessionGenerationCurrent`, and `clearSession`: overlapping owners, foreground cancellation, generation fencing, session clearing, cancellation during bootstrap, and wallet replacement cases.
- `getMasterSeed` and `getDeviceKeyPair`: independent caller-owned copies, cache bounds, lazy reconstruction, and no partial cache publication.
- `getMnemonic`: encrypted recovery, caller-owned mutable output, cleanup after decoding, and malformed/empty/invalid UTF-8 rejection.
- `importMnemonic`: successful import/replacement and input cleanup when encryption fails.

The report includes cases named `overlapping owners keep one cache until the last owner releases then reconstruct lazily`, `session clearing fences an in-flight bootstrap and next request reconstructs lazily`, `foreground loss cancels foreground owner while admitted authenticator owner continues`, `clean bootstrap stores encrypted mnemonic and returns owned root and parent copies`, `mnemonic recovery erases decrypted plaintext and ciphertext copies after successful decoding`, and `failed mnemonic encryption erases caller phrase and derived validation seed without persisting`.

## Review limits

This is author-prepared navigation, not a reviewer disposition. The test fixture constructs `WalletMasterSeedProvider` directly with mocked generator, encrypted metadata/token services, encryption wrapper, and in-memory datastore. The host tests exercise one production implementation; they are not API 29/35 execution of every interface operation, tests of all consumers, or evidence about native/keystore/provider/OS copies. The API 29 mnemonic heap cohort is synthetic and one-device; the API 35 mnemonic cohort is incomplete. The inventory row's `matching_suite_count=0` is unchanged. The reviewer should decide whether the concrete implementation tests and partial API 29 heap cohort support a narrow disposition or whether the row remains `Unresolved`.
