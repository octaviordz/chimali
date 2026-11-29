# U2fApduCommandHandler diagnostic probe — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/U2fApduCommandHandler.kt`, SHA-256 `b1398deb49827e5a57f6cce1f66d77b7cd0d3a552ce8d41725a0e22f24f95df7`.
- Temporary probe source: `t122-probe-sources-candidate-3b349c-20261123/U2fApduCommandHandlerT122ProbeTest.kt`, SHA-256 `583afded31f3f58966c19cffa400c6fd54e8d05fa36a894209b3ad3eefb472cb`.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.transport.U2fApduCommandHandlerT122ProbeTest' --console=plain --no-daemon` (Windows; Gradle 9.6.0; JDK 25).
- Result: 1/1 passed. The probe sends an unknown U2F instruction with a synthetic payload marker, requires nonempty captured diagnostics and the fixed payload-length/INS labels, and verifies the payload marker is absent.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.data.transport.U2fApduCommandHandlerT122ProbeTest.xml`, SHA-256 `ce8516b067e00546c483127ed0f79e871ea644bfd6abcabfd1cf7bd91db43666`.
- Scope: Host-only, narrow for the unknown-instruction path. Other U2F command routes, channel handoff behavior, runtime Android destinations and physical transport remain Unverified. The temporary test was removed from the frozen candidate.
