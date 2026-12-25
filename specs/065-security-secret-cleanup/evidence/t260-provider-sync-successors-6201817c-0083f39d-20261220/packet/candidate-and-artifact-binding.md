# Candidate and artifact binding

## App source candidates

| Candidate | Commit | Tree | Parent | Scope |
|---|---|---|---|---|
| Original | `6bc58586fa92ef65ca798495268f2421deab24a5` | `eee83212ac76b1727cfa003a169216c8b679cfe0` | `04afa4ca0975e0b218744989d800b4b2d386498a` | Previously reviewed R8 candidate; runtime attempt failed 3/4. |
| Intermediate | `6201817c2950f59df38e83a050bf1ce14d77731a` | `100ec722d5c52853fb9d61728f44b331892c9bcf` | `6bc58586fa92ef65ca798495268f2421deab24a5` | Provider registration synchronization; initial test harness error preserved. |
| Successor | `0083f39dbed8e97ce46216a518c3b9829a1fa10d` | `8c2c7f96c1785a25970fbe778199ecb56476cfd0` | `6201817c2950f59df38e83a050bf1ce14d77731a` | Release-configured test-signed app and focused instrumentation evidence. |

## Successor source blobs

The exact 0083 source blob for `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/crypto/BouncyCastleLoader.kt` is `e0fe4f8b165ebde5373ab5fbcbffa80da658fefa`. The exact blob for `app/src/androidTest/kotlin/com/chimali/ProductionProviderRegistrationTest.kt` is `b57a1c5aae1d7d17f17977686ee6feb4c1b11c77`. Byte snapshots and Git identity are in `source/`. The app source differs from 6bc by serializing provider registration; the successor test exercises concurrent calls and checks the synchronized singleton invocation under R8.

## Release-configured APKs, candidate 0083

- App package `com.chimali`; SHA-256 `EAEA1D88F1C50E33CE707D085DB7FDA6487B69779C635BC21A9DABDFFFA5F76F`; 62,875,984 bytes.
- Test package `com.chimali.test`; AndroidJUnitRunner target `com.chimali`; SHA-256 `53E54A0C8386B3BF632187F565FC2AC1A79D957DD390BE603E914556912E9463`; 3,199,172 bytes.
- Both were signed with the same temporary local test certificate, SHA-256 fingerprint `2920f63fc75149da9b70b4d94a97e558c66ec4e4be09354c4dc2f8e56dd08f3e`.
- Build tasks: `:app:assembleRelease :app:assembleReleaseAndroidTest`; R8 release minification was enabled for app and test APK.
- APK and installed readback hashes match exactly for both packages. Device paths and package IDs are retained in `runtime/`.

The packet contains no key or password. See the detailed apksigner output and identity evidence in `runtime/apk-identity-and-signatures-0083f39d.txt`.
