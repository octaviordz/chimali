# T122 Fido2HomeScreen source-to-output trace — candidate 3b

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/Fido2HomeScreen.kt`.
- Candidate source SHA-256: `A04885C00E2158B839FEDD7D0C477088BBAE08040D5CEA4FE6593CA95089F915`.
- Inventory disposition: `U-FIDO-CONNECTED-HOST-SCREEN-001`, `U-SEC065-FIDO-015-HOME-REQUEST-OBSERVER`; finding IDs `SEC065-FIDO-012`, `SEC065-FIDO-013`, `SEC065-FIDO-015`.

## Source path and emitted fields

A frozen-source scan finds one active Logger call in this file, at the `logDiscoverabilityLaunchFailure` helper. `launchDiscoverability` builds an intent for `BluetoothAdapter.ACTION_REQUEST_DISCOVERABLE`, calls `ActivityResultLauncher.launch`, and catches `SecurityException`. The catch invokes this helper before `onError()`.

The helper's only diagnostic is the fixed literal `Fido2HomeScreen: SecurityException launching discoverability`. Its `_failure` parameter is unused; no exception class or message, Bluetooth device value, user/account value, or intent field is interpolated. The literal contains no request-specific data.

## Runtime evidence and exact limits

The linked diagnosticDebug test invokes the exact candidate helper with a synthetic marker-bearing `SecurityException`; on physical Mi A2/API 29 and AOSP API 35 emulator, it observes the fixed line in configured process Logcat and the configured private debug file, while the marker is absent. A release-derived diagnosticRelease probe also invokes that exact helper and confirms the fixed line in private storage, with no marker in private storage or process Logcat on the same cohorts. That R8/resource-shrunk build uses a temporary test keep seam, so it does not prove unmodified production R8 mapping or signing. A further diagnosticRelease probe invokes the exact `launchDiscoverability` function with a synthetic `ActivityResultLauncher` that throws `SecurityException`; the production catch callback and sanitized diagnostic were observed on API 29/API 35. This does not launch Androids system discoverability activity or reproduce an OS-generated failure; writer rotation/fallback and additional OEM behavior remain unverified.

No additional active logging sink call site appears in this source scan. That is a source-level count, not proof that every user journey or destination is covered. The implementation-authored trace does not provide an independent disposition or close T122.

Supporting runtime report: `t122-fido2-home-discoverability-failure-configured-api29-api35-candidate-3b349c-20261123.md`.


