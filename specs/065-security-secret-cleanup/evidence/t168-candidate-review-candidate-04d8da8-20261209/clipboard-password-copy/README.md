# T168 exact-candidate password clipboard cleanup supplement

- Candidate commit/tree: `04d8da83f8b0fe5854ea9eb9bf93cceea9ff84bf` / `352ced6849e82b23fd249aeead9c57118f5032c5`.
- Candidate capture: `33ff796a-e459-4e19-a067-7d12e19cf93f`.
- Review row: `U-VAULT-PASSWORD-DETAIL-COPY-001`.
- Instrumented test: `VaultListScreenTest.passwordDetailMarksAndAttemptsForegroundCleanupAfterThirtySeconds`.
- Exact candidate source: `feature/vault/src/androidTest/java/com/chimali/feature/vault/ui/VaultListScreenTest.kt`; Git blob `808d8a08dae79af25f074f73734dabd77e21f642`; SHA-256 `f3135ac9ed354c610ce32e0be4ecc501ca01d988ef4365d3e9ae55281a9eb04d`.
- Test APK SHA-256 (not included): `14b487894e2e4593d5fe13394b7a056f6094c489a7fe7a803fe27a79be8983d2`.

| Device | Test class result | Focused method time | Failures / errors / skips |
|---|---:|---:|---:|
| Physical Xiaomi Mi A2, Android 10 / API 29 | 5 tests passed | 32.034 s | 0 / 0 / 0 |
| Android Test ATD x86_64, Android 15 / API 35 | 5 tests passed | 49.629 s | 0 / 0 / 0 |

Both XML reports show the five-test `VaultListScreenTest` class passed without failures, errors, or skips. The focused method uses a randomized synthetic password, verifies sensitive clipboard metadata and user feedback, waits for `CleanupOutcome.ClearRequestSubmitted` after the 30-second schedule, and asserts the exact synthetic clip is absent. Its `finally` block clears only that exact synthetic marker if it remains.

This evidence covers foreground cleanup while the test process remains alive, on one physical API 29 device and one API 35 ATD. It does not establish cleanup after ordinary process termination or force-stop, OS clipboard history/sync behavior, production signing/R8, heap/native/provider erasure, or broader OEM behavior. It does not change any reviewer disposition.

Invocation used `:feature:vault:connectedDebugAndroidTest` with only the named test class selected and `ANDROID_SERIAL` set to one device per run. The exact test method is named in each XML report; the runner executed all five methods in the class.
