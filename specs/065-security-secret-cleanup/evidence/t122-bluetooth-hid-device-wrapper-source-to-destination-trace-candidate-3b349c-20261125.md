# Bluetooth HID device wrapper source-to-destination trace — candidate 3b

## Scope

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Wrapper source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt`, SHA-256 `8248c1176315db02b90faa44359831b63355bf6440f8a084911afdd3158fcc3f`.
- Routing configuration sources in the same candidate: `ChimaliApplication.kt` `be99800640df71415b346bed5b7972551e2a9839b37001188542b3df2349f7c5`; `Fido2Initializer.kt` `8b352b6aaff0f3682e53336e8513b1b45de9e2810b6771a05335619c94e8c5db`; Android `BuildVariant.kt` `1fce595afb70d1c765f916db5a296d3c3c79624304a0c2de952777f2bfdb0371`; `PrivacyScrubbingLogWriter.kt` `a85df698762a984a2eaf5d76f25b4312dc7535b79c79e8f3c91d38e6839e8518`; `PrivacyLogScrubber.kt` `b5105885eca0fcde0109fe8cfdc44f118837a25a888ca2f6720a5ef6059f7e48`; `LocalCrashReportingLogWriter.kt` `ac8bb158f7ade974f93937006a50b839830be530e11a0ef8b547af3e43c32036`; `AndroidLogDirectoryProvider.kt` `5b1fd37ad9892f21f0e5fca5ce330f721fd14bc39ad99301a678da4db9400d1a`.
- This is an implementer-side static destination trace of all 44 active Logger calls. It is not independent review and does not prove runtime reachability of every branch.

## Configured writer path

The normal app startup path invokes `Fido2Initializer.init` from `ChimaliApplication.onCreate` before asynchronous FIDO work. The initializer installs a privacy-scrubbed Kermit Logcat writer only when `core.common.isDebug` is true and always installs `LocalCrashReportingLogWriter`. The latter scrubs messages before file output and discards events below INFO. `BuildVariant.isDebug` reads `ApplicationInfo.FLAG_DEBUGGABLE`.

| Severity | Debuggable target | Non-debuggable release-derived target |
|---|---|---|
| DEBUG (16 calls) | Scrubbed Logcat; private writer filters below INFO | No configured Logcat writer; private writer filters below INFO |
| INFO (5 calls) | Scrubbed Logcat plus private-file write attempt | Private-file write attempt only |
| WARN (11 calls) | Scrubbed Logcat plus private-file write attempt | Private-file write attempt only |
| ERROR (12 calls) | Scrubbed Logcat plus private-file write attempt | Private-file write attempt only |

File output can fail; the local writer then emits fixed fallback text to `System.err`. The wrapper itself calls no direct Logcat, `System.err`, file, or crash-reporting sink. These are configured route classifications, not proof that each call successfully writes.

## Call-site inventory and content

Candidate source line numbers by severity:

- DEBUG: 336, 357, 369, 376, 377, 385, 396, 443, 479, 516, 519, 528, 543, 614, 707, 729.
- INFO: 299, 428, 552, 596, 646.
- WARN: 434, 501, 521, 583, 608, 637, 641, 664, 736, 790, 803.
- ERROR: 387, 401, 417, 449, 555, 566, 602, 649, 652, 671, 714, 742.

The messages use fixed labels or bounded control-flow metadata: API-level capability, attempt counts, timeout/retry values, Boolean framework results, and malformed-report length. They do not interpolate Bluetooth addresses, device names, report contents, RP/account identifiers, or exception messages/objects. Whether the timing and control-flow metadata is acceptable remains a policy judgment.

## Confirmed release failure is not a successful route

The API 35 `diagnosticRelease` stale-`unregisterApp()` probe recorded a `SecurityException` escaping before the wrapper's registration error handling. The observed failure emitted neither the intended wrapper permission label nor the transport connection failure label to checked private storage or target-process Logcat. This is an unhandled/missing-diagnostic branch, not evidence that the error was safely routed. API 29 did not exercise this API 31+ permission case.

## Existing runtime evidence and limits

Configured API 29/API 35 debug/test probes exercise selected initialization, invalid-address, no-adapter, paired-connect, unregister, receiver-cleanup, and profile-proxy-close failures. The release failure above is a separate negative result. Registration retry/timeout/callback variants, all lifecycle branches in release, live Bluetooth host behavior, fallback/rotation per branch, and independent review remain open. This static trace narrows routing classification only; T122 remains incomplete.

Related evidence: `t122-bluetooth-hid-device-wrapper-semantic-review-candidate-3b349c-20261124.md`, `t122-bluetooth-hid-transport-stale-unregister-permission-diagnosticrelease-api35-candidate-3b349c-20261124.md`, plus the configured API 29/API 35 probe reports listed from row 17 of the reviewer matrix.
