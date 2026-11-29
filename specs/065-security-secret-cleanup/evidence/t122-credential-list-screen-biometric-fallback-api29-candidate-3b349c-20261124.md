# CredentialListScreen biometric-fallback diagnostic — candidate 3b, API 29

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialListScreen.kt`, SHA-256 `2d495c79c04ca5dead70afcbced0178b8c93cc2d8fc03d187419c1514695475b`.
- A temporary instrumentation test initialized `Fido2Initializer`, rendered a synthetic credential, opened its delete prompt, and tapped “Use PIN instead”. It asserted the fixed `CredentialList: Biometric prompt fallback/dismissed` message was new to the process-filtered Logcat and that fixture username `testuser` and RP ID `example.com` were absent.
- Result: 1/1 passed on physical Xiaomi Mi A2, Android 10/API 29. Exact command, test source, APK identity, device build facts, XML and sanitized Logcat line are in `candidate-3b-t122-credential-list-screen-api29-mia2-20261124/`.
- Scope remains one debug/test configured Logcat route on API 29. It does not establish private-file, diagnosticRelease/production signing, other UI branches or other OEM output.
- The temporary test source was restored; product sources remain equal to the frozen candidate. T122 remains open.
