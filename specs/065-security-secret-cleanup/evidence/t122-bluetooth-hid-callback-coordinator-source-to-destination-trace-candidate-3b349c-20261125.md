# Bluetooth HID callback coordinator source-to-destination trace — candidate 3b

## Scope

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Coordinator source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidCallbackCoordinator.kt`, SHA-256 `0c72c0e9e6c8648daf5fece98d85208435c83664cce6e6e9544945a70bda91fc`.
- Writer/configuration source hashes: `ChimaliApplication.kt` `be99800640df71415b346bed5b7972551e2a9839b37001188542b3df2349f7c5`; `Fido2Initializer.kt` `8b352b6aaff0f3682e53336e8513b1b45de9e2810b6771a05335619c94e8c5db`; `BuildVariant.kt` `1fce595afb70d1c765f916db5a296d3c3c79624304a0c2de952777f2bfdb0371`; `PrivacyScrubbingLogWriter.kt` `a85df698762a984a2eaf5d76f25b4312dc7535b79c79e8f3c91d38e6839e8518`; `PrivacyLogScrubber.kt` `b5105885eca0fcde0109fe8cfdc44f118837a25a888ca2f6720a5ef6059f7e48`; `LocalCrashReportingLogWriter.kt` `ac8bb158f7ade974f93937006a50b839830be530e11a0ef8b547af3e43c32036`; `AndroidLogDirectoryProvider.kt` `5b1fd37ad9892f21f0e5fca5ce330f721fd14bc39ad99301a678da4db9400d1a`.
- This is an implementer-side static trace of the 43 active Logger call lines identified by the candidate source census; it is not independent review or runtime evidence.

## Candidate writer path

`ChimaliApplication.onCreate` invokes `Fido2Initializer.init` before starting the asynchronous transport preference work. The initializer builds a privacy-scrubbed Kermit `LogcatWriter` only when `core.common.isDebug` is true, always adds `LocalCrashReportingLogWriter`, then installs those writers process-wide. `BuildVariant.isDebug` derives the decision from `ApplicationInfo.FLAG_DEBUGGABLE`.

`PrivacyScrubbingLogWriter` scrubs each message before forwarding to Logcat. `LocalCrashReportingLogWriter` also scrubs before writing and returns immediately for severities below INFO. Therefore, for this source under the configured app graph:

| Severity | Debuggable target | Non-debuggable release-derived target |
|---|---|---|
| DEBUG (14 call sites) | Privacy-scrubbed Logcat; private writer filters below INFO | No configured Logcat writer; private writer filters below INFO |
| INFO (13 call sites) | Privacy-scrubbed Logcat plus private-file write attempt | Private-file write attempt only |
| WARN (13 call sites) | Privacy-scrubbed Logcat plus private-file write attempt | Private-file write attempt only |
| ERROR (3 call sites) | Privacy-scrubbed Logcat plus private-file write attempt | Private-file write attempt only |

The private writer applies its own scrubber before attempting a write; a filesystem error may prevent file output. Its fixed `System.err` messages are fallback output for initialization/write/rotation failures. The coordinator itself has no direct `System.err`, `Log.*`, file, or crash-reporting sink calls. This static mapping does not establish that every callback reaches the configured path at runtime.

## Call-site inventory

The 43 call sites split as follows (candidate source line numbers):

- DEBUG: 143, 216, 248, 276, 295, 399, 444, 454, 472, 522, 533, 565, 576, 578.
- INFO: 146, 162, 167, 221, 319, 378, 423, 430, 433, 488, 494, 503, 551.
- WARN: 178, 181, 184, 187, 199, 209, 250, 281, 322, 393, 496, 527, 554.
- ERROR: 404, 467, 561.

Messages are fixed operation/state labels except for `registered`, `pluggedDevicePresent`, the nullable stale-device disconnect result, and the lengths of SET_REPORT/interrupt payloads. They do not interpolate Bluetooth addresses/names, report bytes, RP identifiers, or exception objects/messages. The Boolean, payload-length, and device-presence metadata still require policy judgment; this trace does not deem those values harmless.

## Existing runtime evidence and limits

Existing debug/test probes exercise the diagnostic snapshot plus SET_REPORT paths on API 29/API 35. The source-semantic review examines all 43 active call lines. Neither artifact proves release routing for every callback, live Bluetooth host behavior, or all writer failure/rotation outcomes. This trace narrows destination classification but leaves per-branch runtime evidence and independent semantic review open; T122 remains incomplete.

Related evidence: `t122-bluetooth-hid-callback-coordinator-semantic-review-candidate-3b349c-20261124.md`, `t122-bluetooth-hid-callback-coordinator-configured-api29-candidate-3b349c-20261123.md`, `t122-bluetooth-hid-set-report-configured-api29-candidate-3b349c-20261123.md`, and `t122-bluetooth-hid-set-report-configured-api35-candidate-3b349c-20261123.md`.
