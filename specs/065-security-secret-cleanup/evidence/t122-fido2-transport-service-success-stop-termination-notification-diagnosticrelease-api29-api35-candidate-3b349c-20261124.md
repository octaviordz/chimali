# FIDO2 transport ACTION_STOP service and notification lifecycle — candidate 3b

## Candidate and build identity

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production service source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/service/Fido2TransportService.kt`, SHA-256 `49b53662bd1eb2af38236e1c6ce3ea68970e93172819bf4ebe4c6009a4481006`.
- Target: non-debuggable R8-minified/resource-shrunk `diagnosticRelease`, isolated diagnostic package and development signing. Test-only same-DEX provider supplies a synthetic successful transport.
- Exact APK, mapping, provider/test sources, XML reports and sanitized excerpts: `candidate-3b-t122-transport-success-stop-termination-diagnosticrelease-api29-api35-20261124/`.

## Procedure and result

The test started the actual service through `ACTION_START`, waited for the synthetic connect and confirmed foreground notification ID 1001 was active. It then sent `ACTION_STOP`, awaited the synthetic disconnect, and polled Android's own-app service listing and active notifications.

Both physical Mi A2/API 29 and API 35 AOSP Android ATD passed 1/1. On each, the service no longer appeared in `ActivityManager.getRunningServices` for the target app and notification ID 1001 was absent after stop. The fixed active-service INFO message appeared in the configured app-private writer and zero times in target-process Logcat; `password=` was absent.

## Limits

The transport is synthetic; no Bluetooth adapter or peer was accessed. Service presence is checked through the deprecated `getRunningServices` API, which still reports services belonging to the caller's own app; notification absence is checked by the production service's foreground notification ID. This establishes behavior only for these diagnostic packages and two cohorts, not ordinary product APK reachability/signing, other OEMs, restart behavior, or unrelated FIDO2 diagnostics. T122 remains open.
