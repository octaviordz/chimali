# Static source and build trace — Ctap2ResponseBuilder GetInfo diagnostic

Frozen candidate `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.

1. `ChimaliApplication.onCreate()` installs the Koin modules, calls `Fido2Initializer.init(this)`, then starts asynchronous transport preference work. The app manifest names this application class. The configured FIDO writers are therefore installed before normal UI-driven FIDO requests.
2. In a normal release Android context, `core.common.isDebug` reads the application debuggable flag. The release build type sets `isDebuggable=false`.
3. `Fido2Initializer` adds `LogcatWriter` only when `isDebug` is true. In release it configures only `LocalCrashReportingLogWriter`.
4. `LocalCrashReportingLogWriter.log()` returns before file output for severities below INFO.
5. `Ctap2ResponseBuilder` has one Kermit diagnostic expression: `Logger.d` in `getInfoResponse`, with fixed CTAP versions/extensions and AAGUID byte length only.

Therefore, after normal release initialization, this DEBUG diagnostic is not written to either configured FIDO destination: the debug-only Logcat writer is absent, and the private crash writer drops DEBUG. The existing API 29/API 35 physical probes establish the debug/test Logcat behavior. This source trace explains why that message has no configured release destination; it is not a release runtime observation.

Candidate file identities and the release build identity are retained in `routing-source-identities.txt` and `build-facts.txt`.
