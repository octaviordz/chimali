# T121 MainActivity onStop foreground-owner cancellation probe — candidate 3b

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate source: `app/src/main/kotlin/com/chimali/MainActivity.kt`, SHA-256 `62059B98D1B86964D582004252C348FAE220F7E60DCA742E5296E8241A05AC9E`.
- Exact temporary instrumentation source SHA-256: `ACA2A91FB8A8D314DA4938B3568BB3DDF7CA4DADE93674110E62867B42D639CF`.
- Bundle: `evidence/candidate-3b-t121-mainactivity-onstop-api29-api35-20261125/`.

## Result

The temporary probe launched `MainActivity`, registered session-owner jobs for `FOREGROUND` and `AUTHENTICATOR` without initializing a seed, then moved the activity to `Lifecycle.State.CREATED` to exercise its `onStop` callback. It asserted that the foreground-owner job was cancelled and the authenticator-owner job remained active. Cleanup closed the activity, cleared the provider session, and cancelled/joined both jobs in `finally`.

The test passed 1/1 on a physical Xiaomi Mi A2 running Android 10/API 29 and 1/1 on an AOSP Android 15/API 35 emulator. Sanitized XML and build/device facts are retained in the bundle. The diagnosticDebug app APK SHA-256 is `6F66442BCC02759AA6C73FDE74513C44B7C53747D269D2B8FA2BACF089FDB752`; the instrumentation APK SHA-256 is `89BE83959DDE9296785D7795B5ACBD0362FD1154AD91708B7A1F86735A5ADFBB`.

Command:

```powershell
.\gradlew.bat :app:connectedDiagnosticDebugAndroidTest --no-configuration-cache --console=plain -PchimaliTestBuildType=diagnosticDebug -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.T121MainActivityForegroundOwnerProbeTest
```

The instrumentation-only manifest fixture in the bundle removes the LeakCanary file provider from the test APK to avoid its test-process startup failure. The product manifest and candidate product source were not changed. Bluetooth, location, and notification prompts were denied; no runtime permissions were granted. Gradle removed both isolated diagnostic APK package IDs afterward, and the existing production `com.chimali` package remained installed.

## Scope and remaining gaps

This is supplemental candidate-bound evidence for the specific `MainActivity.onStop` transition: the activity callback cancelled the foreground owner while leaving the authenticator owner active on these two cohorts. It is not a permanent committed regression test. It does not initialize or inspect mnemonic/seed material, prove byte-level erasure, exercise real foreground operations or borrowers, cover process death/restoration or every lifecycle/interruption path, or establish release/R8/production-signing behavior. Provider-owner cleanup in `finally` is test cleanup, not evidence of application cleanup on every terminal outcome.

The separate boundary-applicability rationale remains source-scoped and implementation-authored. Independent review is pending. T121 remains open for the 640-row outcome review and the other unresolved owner, borrower, persistence, retention, and terminal-event evidence.
