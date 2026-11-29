# Fido2CryptoService provider failure diagnostic on physical devices — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/Fido2CryptoService.kt`, candidate SHA-256 `7a014fd1f8a72f44082ceb0fe518e2db8a28d4334fc11a2db8c91996e3019edf`.
- Exact temporary probe source: `candidate-3b-t122-fido2-crypto-service-physical-api29-api35-20261123/Fido2CryptoServiceConfiguredT122ProbeTest.kt`, SHA-256 `ee94e6bd8facc43ccb1955c7e9ad0d99654119205e8ae494ab35b856e92032f6`. A synthetic HdkManager provider exception during public-key derivation asserted a sanitized `Outcome.Error`, the fixed operation label in process Logcat, and absence of provider exception text.
- Mi A2, Android 10/API 29: 1/1 passed; XML SHA-256 `7de21f774cff92fa5c11f03809d0a9b8c2b217cd7e973444c331e41abef90138`.
- ASUS AI2302, Android 15/API 35: 1/1 passed; XML SHA-256 `ac9f563060a01dbff979aaf8e6bf6132f7a47b459fee11a94f854d40ca431aa2`.
- This covers key-generation provider failure through debug/test Kermit Logcat only. Signing/provider variants, release and private/rotated/fallback destinations remain UnVerified; the broader T122 matrix remains open.
