# Bluetooth HID transport source-to-destination trace — candidate 3b

## Scope

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, SHA-256 `ca80fd7ed6499831a90c44a4c9f50209766db7746fe533bdcfe77784a445e488`.
- Routing configuration sources in the same candidate: `ChimaliApplication.kt` `be99800640df71415b346bed5b7972551e2a9839b37001188542b3df2349f7c5`; `Fido2Initializer.kt` `8b352b6aaff0f3682e53336e8513b1b45de9e2810b6771a05335619c94e8c5db`; Android `BuildVariant.kt` `1fce595afb70d1c765f916db5a296d3c3c79624304a0c2de952777f2bfdb0371`; `PrivacyScrubbingLogWriter.kt` `a85df698762a984a2eaf5d76f25b4312dc7535b79c79e8f3c91d38e6839e8518`; `PrivacyLogScrubber.kt` `b5105885eca0fcde0109fe8cfdc44f118837a25a888ca2f6720a5ef6059f7e48`; `LocalCrashReportingLogWriter.kt` `ac8bb158f7ade974f93937006a50b839830be530e11a0ef8b547af3e43c32036`; `AndroidLogDirectoryProvider.kt` `5b1fd37ad9892f21f0e5fca5ce330f721fd14bc39ad99301a678da4db9400d1a`.
- Static destination mapping for all 28 active Logger call lines; not independent review or proof of runtime success.

## Configured destinations

All 28 calls use Kermit directly from the transport source. `Fido2Initializer.init`, invoked from normal application startup, always adds `LocalCrashReportingLogWriter` and adds the privacy-scrubbed Kermit Logcat writer only for a debuggable app. The private writer filters below INFO and scrubs before file output.

| Severity | Calls | Debuggable target | Non-debuggable release-derived target |
|---|---:|---|---|
| DEBUG | 9 | Privacy-scrubbed Logcat | No configured Logcat route; private writer filters below INFO |
| INFO | 6 | Privacy-scrubbed Logcat and private-file attempt | Private-file attempt only |
| WARN | 5 | Privacy-scrubbed Logcat and private-file attempt | Private-file attempt only |
| ERROR | 8 | Privacy-scrubbed Logcat and private-file attempt | Private-file attempt only |

The transport source does not call Android Logcat, `System.err`, or a file directly. The private writer uses its fixed stderr fallback if file output fails; this identifies the configured route, not successful delivery of each transport call.

## Message content

The 28 call sites use fixed operation/state labels plus three bounded protocol/size values: a CTAPHID command byte, a CTAP2 command byte, and completed-report payload length. They do not interpolate report bytes, RP/account identifiers, host address/name, user data, or exception messages/objects. The command selectors can reveal operation activity and should be judged under the diagnostic-data policy. Host name/class lookup failures log fixed “unavailable” labels, not the lookup values.

The transport also publishes connection state to its state flow. Its user-visible error messages are fixed strings; that route is distinct from Logger output. The paired-device event/database flow carries address/name/class for product behavior and is not a diagnostic destination.

## Runtime evidence and limits

Candidate-bound configured-writer probes cover selected connection, permission, registration, disconnection, observer, cancellation, parser, command-dispatch and ceremony-deadline branches on physical Mi A2/API 29 and API 35 AOSP emulator. The stale `unregisterApp()` permission failure was also observed in non-debuggable diagnosticRelease on API 35: its `SecurityException` escaped and neither the intended wrapper permission label nor transport failure label appeared in checked private output or target-PID Logcat. This is a missing-diagnostic/unhandled branch, not a successful route.

These probes do not establish all Logger branches, a live Bluetooth HID host, physical API 35/OEM behavior, production signing or unmodified production R8, or current/rotated/fallback delivery for every call. Rotation is evidenced for a named malformed-report path; fallback probes exercise named writer/initializer paths, not every emitter. This static mapping does not close T122.

Related evidence: `t122-bluetooth-hid-transport-impl-semantic-review-candidate-3b349c-20261124.md`, `t122-bluetooth-hid-transport-stale-unregister-permission-diagnosticrelease-api35-candidate-3b349c-20261124.md`, `t122-bluetooth-hid-transport-actual-cancellation-candidate-3b349c-20261125.md`, and the source-specific branch reports linked from reviewer matrix row 38.
