# MainActivity foreground-owner lifecycle test — candidate b8859f87

Date: 2026-12-02

## Identity and scope

- Candidate commit: `b8859f87c101eb07edc8a6412166fadab1ec0e35`
- Candidate tree: `21a4afea277fba8833bb51625c66d135eed7beea`
- Production source under test: `app/src/main/kotlin/com/chimali/MainActivity.kt`, SHA-256 `62059b98d1b86964d582004252c348fae220f7e60dca742e5296e8241a05ac9e` (matches candidate)
- Test is an added, uncommitted test overlay; its SHA-256 is recorded in `SHA256SUMS.txt`. It was not part of the frozen candidate commit.
- Build variant: `shrunkDebug`, debuggable; AGP disables code optimization and obfuscation for debuggable builds. This is not a production R8/signing result.
- Target APK SHA-256: `ea409f3d04704fa9f9cfb669aa55b1141a9851d1aa2d3f5f56653fd8db634ed0`.
- Android-test APK SHA-256: `a72ed417ac802c5aa606687e6e9e56c8725ea741e377460860ec21fccf14a8a9`.
- The test creates only suspended synthetic provider owners with `initialize=false`; it does not provision a wallet, read secrets, or mutate persistent data.

## Assertion and results

The test starts one `FOREGROUND` owner and one `AUTHENTICATOR` owner through the production `MasterSeedProvider`, launches the real `MainActivity`, and transitions it to `CREATED`, which delivers `onStop`. It asserts that the foreground owner has been cancelled and the admitted authenticator owner remains active. Both owners are cancelled and joined during test cleanup.

- Physical Xiaomi Mi A2, Android 10 / API 29: **1 test passed, 0 failures, 0 errors, 0 skipped**; 46.951 seconds.
- Android API 35 ATD emulator: **1 test passed, 0 failures, 0 errors, 0 skipped**; 47.236 seconds.
- `:app:ktlintAndroidTestSourceSetCheck`: passed after the final source formatting.
- `:app:connectedShrunkDebugAndroidTest` with class filter `com.chimali.MainActivityForegroundOwnerLifecycleTest`: succeeded on both connected devices.

The instrumented test exercises actual Android activity lifecycle delivery and the production owner registry, narrowing the former lifecycle-evidence gap for this product source. It does not prove complete borrower cleanup, memory zeroization, heap/provider/native erasure, production R8 behavior, or every Activity/lifecycle transition. Because the new test is an overlay over a frozen candidate, it remains implementation-author evidence and requires inclusion in a refreshed candidate plus independent review before changing candidate dispositions.

## Artifacts

`api29-mi-a2.xml` and `api35-atd.xml` are the focused connected-test reports. The test source and reports are SHA-256 pinned in `SHA256SUMS.txt`. Build identities and run results above are recorded to prevent this result from being described as part of the original frozen candidate test inventory.
