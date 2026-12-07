# T168 Candidate-Bound Synthetic Heap Lifecycle Evidence

**Candidate commit:** `f7c404d2823d54c2d300046e2707d1c52d7d87f6`
**Candidate tree:** `2be8a74e4a7dbdae4968900ff8869a16e7154842`
**Lineage:** includes user-supplied commit `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e` as an ancestor; the f7 candidate adds subsequent test-fixture isolation and cleanup changes.
**Capture date:** 2026-12-01

## Scope and build identity

Five synthetic lifecycle tests were built from the exact f7 commit in detached checkout `C:\TEMP\chimali-sec065-candidate-f7c404d-heap-20261201`. The checkout HEAD and tree matched the candidate above. Both the target and instrumentation APKs were installed from this build and preserved under the API 29 restricted evidence directory (`candidate-apks/`):

| Artifact | SHA-256 |
|---|---|
| `app-heapAudit.apk` | `11e12bc8acf756c73f02eed28f31d1ed8f2b4b155e0a45093cc11276d0e1dd95` |
| `app-heapAudit-androidTest.apk` | `8cb6a5028f22fc1b377adbbdeb988b43856e98a1122d8c7945f937144ad5cff8` |

The `heapAudit` target is an instrumentation/diagnostic build with synthetic data. It is not a production-signed release build and does not validate the ordinary production R8 path.

## Devices and instrumentation

| Device | API / type | Result |
|---|---|---|
| Xiaomi Mi A2 (`jasmine_sprout`) | API 29, physical | All five instrumented tests passed (`OK (1 test)` each); 20 HPROF checkpoints captured. |
| Android ATD x86_64 emulator | API 35, emulator | All five instrumented tests passed (`OK (1 test)` each); 20 HPROF checkpoints captured. |

The test cohorts wrote only synthetic marker values and a positive control. The test package and target package (`com.chimali.heapaudit.test`, `com.chimali.heapaudit`) were uninstalled from both devices after capture; `pm path` returned no installed package for either name on either device.

## Reference-aware Java heap results

The analyzer source is `tools/security/HeapMarkerInspector.java`, SHA-256 `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22`. It excludes `referent` only when declared by `java.lang.ref.Reference`, so weak/soft/phantom references do not count as strong root paths. The synthetic positive-control marker was strongly rooted in all 40 captures; all analyzer runs exited successfully with empty error output.

Counts below are target marker slots having at least one strongly reachable Java-heap match / all target marker slots. API 29 and API 35 produced the same counts:

| Synthetic cohort | Baseline | Derivation | Active | Disposed / deleted | Terminal |
|---|---:|---:|---:|---:|---:|
| Mnemonic / recovery (4 slots) | 0/4 | 0/4 | 3/4 | Disposed 0/4 | 0/4 |
| Passkey identity (5 slots) | 0/5 | — | 5/5 | — | 0/5 |
| Vault note (7 slots) | 0/7 | — | 7/7 | Disposed 0/7 | 0/7 |
| Vault password / card (21 slots) | 0/21 | — | 21/21 | Disposed 0/21 | 0/21 |
| Vault repository deletion (3 slots) | 0/3 | — | 3/3 | Deleted 0/3 | 0/3 |

This is evidence of strong Java-heap reachability at specific test checkpoints. Exact marker matches may remain in unrooted objects; their origin and lifetime are unknown. These captures do not prove zeroization, complete heap absence, native/provider/Keystore/database/page-cache behavior, physical erasure, or behavior with real credentials.

## Trusted tooling and restricted artifact integrity

The capture helper is `tools/security/run-heap-capture.ps1` from trusted harness commit `72d7c2a363a380a006cbf4a086602cdb9892bfe6`, tree `324b3a72d6701e425d8b827b458e393de64abfd4`; helper SHA-256 is `534e1a4f73c0555e63a548415fa5ab3f0ec6fb8c39445285fb1a81cf2515abc2`.

Raw HPROFs, marker dictionaries, capture summaries and full analyzer output remain outside Git:

- API 29: `C:\Users\octav\AppData\Local\Chimali\SEC065-heap\t168-f7c404d-api29-20261201\SHA256SUMS.txt` — 87 entries, zero mismatches; manifest SHA-256 `b226aa3a45311ce76a195e137be6568b522960bcdf2f605cdffae91ece9ef7cd`.
- API 35: `C:\Users\octav\AppData\Local\Chimali\SEC065-heap\t168-f7c404d-api35-20261201\SHA256SUMS.txt` — 85 entries, zero mismatches; manifest SHA-256 `bd0b329017a571c5b424ab9e09b520fa743cf3af772d7a0ebf9f2a87c59a05a0`.

Both directories have inheritance disabled. Recursive ACL audits covered 91 filesystem objects in the API 29 directory and 88 in the API 35 directory, with no allow ACEs beyond the current operator and SYSTEM. Raw artifacts are not checked into the repository; a reviewer who needs raw inspection requires controlled access to these directories.

## Candidate-bound FIDO and Vault behavior checks

The same full f7 coverage run retains focused host reports relevant to the reviewer’s carry-forward questions:

- `feature/fido2/.../GetAssertionSignedAuthenticatorDataTest.xml` reports 3 tests, 0 failures, 0 errors and 0 skips (SHA-256 `bdbbf64f0995d0e2a5f7c5346f47cb9527b9e887acdbecddf37d787e94c9c9f6`). Its tests cover base-authenticator-data cleanup when extension encoding throws, signature coverage of returned authenticator data, and an unsupported `hmac-secret` request. The unsupported-extension case asserts no extension output, a valid signature over authenticator data plus client-data hash, and signature rejection after tampering. This does not implement or verify supported `hmac-secret` cryptography or live authenticator behavior.
- `feature/vault/.../VaultRepositoryImplIntegrationTest.xml` reports 11 tests, 0 failures and 0 errors (SHA-256 `3322cc7a623b99506b3f69fc82610f5ce4705df1858e8ced6880c528259b4507`). Tests include deletion success, SQL/JDBC deletion failures, cancellation and returned-state cleanup against an in-memory JDBC database. The report’s `system-err` contains a MockK/ByteBuddy warning that transformation of SQLDelight `QueryResult$AsyncValue` failed with `StackOverflowError`; it did not increment suite failures/errors, but the reviewer should assess whether the warning affects any mock-based assertion.
- The candidate-bound physical API 29 and emulator API 35 `vaultRepositoryDeleteClearsSyntheticReturnedStateOwners` instrumentation case passed 1/1 on each device. It used only a synthetic vault entry, checked the row’s removal, and captured baseline/active/deleted/terminal heaps. It does not establish production signing, live SQLCipher/storage-page erasure, or real-secret behavior.

The XML reports above are retained under `candidate-run/5630134f-5f2c-478c-801e-b3d4975b0433/reports/tests/` and covered by the packet manifest.
## Additional reviewer carry-forward test reports

The full f7 candidate run also contains the following focused reports. Each row is an implementation/test result for reviewer consideration, not an independent disposition:

| Concern | Candidate-bound result | Retained report (relative to `candidate-run/5630134f-5f2c-478c-801e-b3d4975b0433/reports/tests/`) | Scope limit |
|---|---|---|---|
| Clipboard cleanup logic | `AndroidClipboardManagerServiceTest`: 34/34 passed, 0 failures/errors/skips; XML SHA-256 `65d925234cf611defeee027cf6b07f07b8f8d9fe67257388214687ee5b905f0b`. | `core/common/build/test-results/testAndroidHostTest/TEST-com.chimali.core.clipboard.AndroidClipboardManagerServiceTest.xml` | Host test only; candidate f7 physical post-termination, locked-sleep and OEM cleanup remain Unverified. |
| Clipboard observer isolation | `ClipboardObserverIsolationTest`: 1/1 passed on API 35 ATD; XML SHA-256 `a360ac7c846a5ba0447d38c1e2b766135dd1b5324eac989e6b731fca210a3835`. | `app/build/outputs/androidTest-results/connected/shrunkDebug/TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml` | One emulator test; does not prove physical API 29 cleanup or target-app process-death behavior. |
| Bluetooth exception handling | `BluetoothHidDeviceWrapperPermissionFailureTest`: 4/4 passed, SHA-256 `55fdf0807f664a65ee5a779489cd77186eb19d3e5f6e6b7a438b21e00c705970`; `BluetoothHidCallbackCoordinatorTest`: 43/43 passed, SHA-256 `88ca888ac9b20398feabed0d261eed22ba1b51c6b15fe3b922db4ac666b0027a`. | `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapperPermissionFailureTest.xml`; `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.bluetooth.BluetoothHidCallbackCoordinatorTest.xml` | Host fakes only; no live Bluetooth HID ceremony or OEM Bluetooth behavior. |
| Test-report attribution | `AuditTimestampMappingTest`: 5/5 passed and all five XML testcase names are unique; SHA-256 `30c16060c8ebd991b4475fc0758633b4b7ad27939b7213fafb718e24b4d6f988`. | `feature/fido2/build/test-results/testAndroidHostTest/TEST-com.chimali.fido2.data.mapper.AuditTimestampMappingTest.xml` | Confirms this corrected class only; it is not a full independent audit of every report name/assertion. |
| Serializer cleanup | `UserPreferencesSerializerTest`: 8/8 passed; SHA-256 `6cae6e8d36978b98db296789b2a422d8ed2655e5df98f417918cf98b25cbb056`. | `core/common/build/test-results/testAndroidHostTest/TEST-com.chimali.core.common.datastore.UserPreferencesSerializerTest.xml` | Host test only; does not prove DataStore/library buffer, disk/page-cache or production behavior. |
| Android local-profile lifecycle | `LocalProfileLifecycleTest`: 7/7 passed on API 35 ATD; SHA-256 `557d407c51599fcc7815ff6af51fb04a213aa9dee81ce22a07fa96e983cc6bad`. | `feature/fido2/build/outputs/androidTest-results/connected/androidMain/TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml` | API 35 emulator only; not a physical API 29 lifecycle result or provider-erasure proof. |

The source inventory verifier independently passes at 731 files / 637 usages / zero errors, and the inventory records corrected current source paths/rationales. The reviewer must still assess each applicable row, and unresolved physical clipboard, live HID, production R8/signing, platform/provider/storage and erasure claims remain open.
## Review boundary

This evidence supplements the f7 candidate packet and can inform applicable rows among the 347 source-inventory outcomes. It does not disposition those rows, resolve behavioral concerns outside these five synthetic cohorts, establish production behavior, or replace independent candidate review. Preserve unsupported runtime, platform, provider, production-signing/R8 and real-secret claims as unresolved. The response template remains blank pending G.H.'s independent candidate-specific review; T168 remains open.
