# Fido2CryptoService diagnosticRelease probe — candidate 3b — 2026-11-24

## Scope

The frozen product source is `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/Fido2CryptoService.kt` (candidate SHA-256 `7a014fd1f8a72f44082ceb0fe518e2db8a28d4334fc11a2db8c91996e3019edf`) from commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.

This probe exercises one synthetic failure path: child-private-key derivation throws a marker-bearing `GeneralSecurityException` during `Fido2CryptoService.sign`. It verifies the fixed `Credential signing failed` outcome and app-private crash-file entry, checks that exception and input markers are absent, and asserts operation-owned seed and parent-key buffers are zeroed. PID-scoped Logcat is bracketed around the service call; only the two sanitized boundary records are retained per device. The instrumentation test passed 1/1 on the physical Xiaomi Mi A2 (Android 10/API 29) and 1/1 on the Android 15/API 35 AOSP emulator. Both test assertions confirm that no service diagnostic or synthetic marker appeared between the boundaries.

## Build and inference limits

The target and instrumentation APKs were built from the frozen candidate's product source. Temporary test-only ProGuard keep rules made the private service and fixture seam reachable, and the APKs use diagnostic/development signing. This is a bounded diagnosticRelease-derived probe; it does not establish behavior under the ordinary production R8 mapping, production signing, target-app initialization, or other signing algorithms/providers. It covers the selected child-key derivation failure only, not JCA `Signature.sign` failures (recorded separately), key-generation errors, EdDSA/ML-DSA, genuine hardware-backed providers, or rotation/fallback destinations. The temporary test and keep rules are preserved as evidence copies and were removed/restored from the working source after capture.

## Results and retained artifacts

| Cohort | Result | Test XML SHA-256 | Device facts SHA-256 | Sanitized Logcat SHA-256 |
|---|---:|---|---|---|
| Xiaomi Mi A2, API 29 | 1/1 passed | `EDF39CD0828E94E997FFE042FD495425FB7C319BCB88048899AFE261ED15DCCE` | `DEE1AFBF37E77602D2FC5340F336F6C88CC668C3AC4FB8DDD4B3739732745082` | `51152975A0AED0BBB151A9C5956CAFF9873627616CACA9B4E9BB0A11E097E788` |
| AOSP emulator, API 35 | 1/1 passed | `8DFB9BA3706C37986EDCCF2DC2E0BBCB18BB7782432964C4E26DC628695308FA` | `B8B179228029673EEAD9FE09B5BF40B922080EB072D897A768FEC12B8DC7966D` | `1FD153027CBDBE8DF8606B451977BA000C8091409C5F9DE4C002381E953175FA` |

Additional retained artifact hashes:

- Test source: `7DCDF7E5490ABC3C0064268BF0A7C2FFFF18D2DE3DF78D5282B9E2301B9191F0`.
- Test-only ProGuard seam: `9EEEF27602AB9FA2846A31052D795C648F1FB4DBA2BFBB90B7DD6E80C6BB65EE`.
- Diagnostic-release target APK: `461CA08D3FF3D0674AB0E4749422DC8880FA08BA10768149B1651610CAB58B8B`.
- Diagnostic-release instrumentation APK: `95E7043352DA2148D97E85A32555315116C4AC07897AE4C31849466860C85480`.
- Temporary-seam R8 mapping: `D672ED8BD11C0CB5B8DE458B1A482756F90D0C8E5866BE8FD2BC6B3588E23DEC`.
- Build identities: `FEABB23355177DA848495516AE227AF5A6156B4B4D69B26AFC1DD9786B49F52B`.

The target package was absent after each run. No normal application package was replaced or cleared. These results support only this synthetic branch and destination; overall T122 and release privacy acceptance remain Unverified.
