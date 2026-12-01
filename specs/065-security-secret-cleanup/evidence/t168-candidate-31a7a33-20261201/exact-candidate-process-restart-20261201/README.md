# T168 exact-candidate FIDO process-restart validation

Date: 2026-12-01

## Candidate and build identity

- Candidate commit: `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e`
- Candidate tree: `b0318380cb0466f59bf8ece7be91c73a81570a03`
- Build checkout: clean detached worktree `C:\temp\chimali-sec065-exact-31a7a33-20261201`; `git status --short` was empty before and after execution.
- Build command: `gradlew :app:assembleShrunkDebug :app:assembleShrunkDebugAndroidTest --console=plain`, invoked by `tools/run-hdk-app-process-restart-test.ps1`.
- Build result: `BUILD SUCCESSFUL`; 269 tasks executed on the first build.

## Device results

The dedicated runner installed and used only `com.chimali.shrunk` and `com.chimali.shrunk.test`. On each device it registered a synthetic ES256 P-256 credential in the app process, force-stopped that process, then started a fresh app process to recover the credential and sign an assertion. Both signatures were checked using a non-BC platform provider, and the assertion phase checked the credential sign counter.

| Device | Registration phase | Fresh-process recovery and assertion phase | Overall |
| --- | --- | --- | --- |
| Physical Xiaomi Mi A2, Android 10 / API 29, serial `2ac6876` | `OK (1 test)` | `OK (1 test)` | Passed |
| API 35 ATD emulator, serial `emulator-5554` | `OK (1 test)` | `OK (1 test)` | Passed |

Both transcripts contain the runner's final message: `Production app-process recovery passed with a synthetic P-256 credential.` They are retained in this directory. After each run, the runner's cleanup force-stopped and uninstalled only the two disposable packages. Follow-up `pm path` checks returned no installed paths for either package on either device. No user app package was cleared, uninstalled, or inspected.

## Source and APK digests

| Artifact | SHA-256 |
| --- | --- |
| `app/build/outputs/apk/shrunkDebug/app-shrunkDebug.apk` | `138C3B0BC1DDC667680FB387AAB502C0A01D9750E5CD74743F7CE263EA5B969E` |
| `app/build/outputs/apk/androidTest/shrunkDebug/app-shrunkDebug-androidTest.apk` | `35BB35DDBA44A7141940AAE512BABE3BC015E9041AAB8D8E7DE6F749389B489C` |
| `app/src/androidTest/kotlin/com/chimali/ProductionAppProcessRestartTest.kt` | `9C6E9FE72187E1D16D3388C00713E167200347B67EBBDF4DCBF6CCDCB420AA72` |
| `tools/run-hdk-app-process-restart-test.ps1` | `5BCB0CBE6F4537183404A2A0CF6DC0236074560EDEA7E5709C1869506C0F9A01` |
| `Mi-A2-API29-transcript.txt` | `C95FE3711BA35D709903AA6859576BEC45795499F2FA518CE88F201584B0019A` |
| `API35-ATD-transcript.txt` | `4088E9F3EBB9276A707DCA7E216DDFB22952DA8A89892BC04093BA0BF9AABD3B` |

## Limits

- This run is built from the exact committed candidate tree, but `shrunkDebug` is a debuggable diagnostic variant. The build reports that Android disables code optimization and obfuscation for debuggable builds; this does not validate production R8 or production signing.
- It demonstrates only synthetic P-256 registration, encrypted-repository recovery, and assertion signing across app-process death. It does not exercise `hmac-secret`, real relying-party traffic, biometric/user-presence policy, live Bluetooth HID, clipboard lifecycle, or the other 347 review rows.
- No heap capture or provider/native/database-page/media/physical-erasure claim is made.
- This is implementation-author runtime evidence. It is not an independent security review, candidate-wide approval, coverage capture, target refresh, or release acceptance. T168 remains open.
