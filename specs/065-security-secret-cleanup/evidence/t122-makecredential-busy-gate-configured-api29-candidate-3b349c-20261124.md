# MakeCredential busy-gate diagnostic on physical API 29 — 2026-11-24

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2MakeCredentialHandler.kt`, SHA-256 `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`.
- Test-only source: `candidate-3b-t122-makecredential-busy-api29-20261124/MakeCredentialBusyGateT122DeviceTest.kt`. It pre-acquired the shared `CeremonyLock`, supplied a synthetic marker-bearing request that the busy gate must reject before decode, and checked the returned status, retained lock ownership, configured Logcat, and private writer.
- Device: physical Xiaomi Mi A2 / Android 10 / API 29; isolated package `com.chimali.t122mcapi29`. Exact command, APK hash, XML, source, device facts and sanitized output are retained in the evidence bundle.
- Result: 1/1 passed. The handler returned `CHANNEL_BUSY` (`0x06`), emitted the fixed busy diagnostic to process Logcat and the private crash writer, omitted the synthetic request marker from both, and left the pre-existing ceremony lock held until the test owner released it.
- Scope: synthetic lock contention only; no actual second authenticator ceremony, release/R8 behavior, other cohort, rotation/fallback or Bluetooth. T122 remains open.
