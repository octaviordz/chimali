# MakeCredential handler timeout diagnostics — candidate 3b, API 29

## Scope

This probe exercises the handler's own 120-second timeout using the frozen candidate `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`. It is distinct from caller cancellation. No product source was modified; the instrumentation APK used an isolated diagnostic test target.

## Result

`MakeCredentialTimeoutT122DeviceTest#handlerTimeoutEmitsFixedDurationAndReturnsTimeoutStatus` passed 1/1 on a physical Xiaomi Mi A2 running Android 10/API 29. The test lasted 120.359 seconds and observed the handler return CTAP status `0x2F`; the registration deferred was cancelled, event cleanup completed, and the ceremony lock was released. The configured private crash writer and PID-filtered process Logcat both contained the fixed message `MakeCredential timed out after 120000ms`. Synthetic RP, user, display-name and credential markers were absent from both outputs. The registration failure/cancellation label was absent from the scoped Logcat. The test checks the private writer output and Logcat assertions directly; the retained sanitized excerpt contains only the fixed timeout records.

## Boundaries

This establishes only the default 120-second handler timeout through the Fido2Initializer-configured diagnosticDebug/test writer on this API 29 device. It does not establish the configurable 30-second minimum, release/R8 routing, process death, rotation/fallback, other Android versions/OEMs, or real authenticator/Bluetooth behavior. The request is synthetic. T122 remains open.

## Reproduction and retained artifacts

Command:

```powershell
$env:ANDROID_SERIAL='2ac6876'
.\gradlew.bat :feature:fido2:connectedAndroidTest '-Pf062OverheadExplore07TestApplicationId=com.chimali.t122mcapi29' '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.ctap2.MakeCredentialTimeoutT122DeviceTest' --console=plain --no-daemon
```

The test source, JUnit XML, sanitized observations and device/build facts are retained in `evidence/candidate-3b-t122-makecredential-timeout-api29-20261124/`; artifact hashes are indexed in `evidence/index.md`. Test APK SHA-256: `7bd423b77948d60d90d0d46ebfdc9ab790e7aa7bf0ed03b07f0b27593b534ebc`. Handler source SHA-256: `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`.
