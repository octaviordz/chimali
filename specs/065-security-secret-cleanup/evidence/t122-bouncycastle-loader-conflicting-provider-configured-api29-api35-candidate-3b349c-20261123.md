# T122 BouncyCastleLoader conflicting-provider replacement — 2026-11-23

- Candidate product revision: `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/crypto/BouncyCastleLoader.kt`, SHA-256 `fc24d454dc6132fbf62900b5c90880826d2005ad0dec736de41730edca8a17f8`; unchanged from frozen candidate.
- Probe source: `candidate-3b-t122-bouncycastle-conflict-api29-api35-20261123/probe-source.kt`, SHA-256 `51799B70FF77424FD76EAF7D9332619812404E3139A6FF0D23FCB4C90E836A76`; temporary instrumentation only.
- Test identity: unique isolated application ID `com.chimali.t122bcconflict20261123`.
- Procedure: initialize FIDO2 and await successful bundled-provider warm-up; save the registered BC provider; insert a synthetic competing provider named BC with a synthetic description; call the production `BouncyCastleLoader.ensureRegistered()`; verify the returned bundled provider replaced the conflict; restore the original provider in `finally`.
- Results: 1/1 passed on physical Xiaomi Mi A2 / Android 10 / API 29 and AOSP Android Test Device emulator / Android 15 / API 35. Exactly one fixed “Registering bundled BouncyCastle provider (replacing existing: true)” diagnostic reached the configured private writer and process-filtered Logcat on each cohort; the synthetic provider description was absent.
- Cleanup: the exact original provider was restored before assertions completed. Gradle removed the unique instrumentation target after each run. No product source changed.
- Limits: replacement of a conflicting registered provider only; other initialization errors, release/rotation/fallback, production signing, and additional OEM behavior remain UnVerified. T122 remains open.
- Android device-test APK SHA-256: `43C48EB8348E287F076C9D118CA98318F494565255D5A2719B0E8397864B966A`.

See retained JUnit XML, probe source, summaries and device facts in `evidence/candidate-3b-t122-bouncycastle-conflict-api29-api35-20261123/`.
