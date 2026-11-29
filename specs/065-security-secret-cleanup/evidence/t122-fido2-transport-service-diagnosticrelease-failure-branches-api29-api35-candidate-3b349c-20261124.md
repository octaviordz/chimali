# FIDO2 transport service retry and disconnect failures in diagnosticRelease — candidate 3b

## Candidate and build identity

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production service source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/service/Fido2TransportService.kt`, candidate SHA-256 `49b53662bd1eb2af38236e1c6ce3ea68970e93172819bf4ebe4c6009a4481006`.
- Target variant: release-derived, non-debuggable, R8-minified and resource-shrunk `diagnosticRelease`. The same-DEX probe provider was test-only and changed branch reachability. Diagnostic package identity and development signing are not production APK identity/signing.
- Exact command, APK hashes, mapping, provider/test sources and test reports are pinned in `candidate-3b-t122-transport-service-failures-diagnosticrelease-api29-api35-20261124/build-facts.txt`.

## Procedures and results

| Scenario | Expected diagnostics | Mi A2/API 29 | AOSP/API 35 |
|---|---|---|---|
| Synthetic `ACTION_START` connect failure, then `ACTION_RETRY` cleanup and reconnect failures | `Transport connect failed`; `Transport cleanup before retry failed`; `Transport retry failed` | 1/1 passed | 1/1 passed |
| Synthetic successful connect, then `ACTION_STOP` disconnect failure | `Transport disconnect failed` | 1/1 passed | 1/1 passed |

The test awaited the corresponding synthetic transport calls and asserted that every expected fixed message appeared in the configured app-private writer. Each expected message appeared zero times in target-process Logcat. Unique synthetic exception marker and `password=` were absent from both destinations. The two XML reports show 2/2 tests passed per cohort, with zero failures, errors or skips.

## Limits

This covers named synthetic lifecycle-failure branches through the actual service and release-derived configured private writer. The test-only provider changes reachability; the package and development signing differ from production. It does not establish ordinary product APK reachability/signing, real Bluetooth, permission rejection, sticky restart, service termination/notification removal, writer rotation/fallback, other OEM behavior or iOS. T122 remains open.
