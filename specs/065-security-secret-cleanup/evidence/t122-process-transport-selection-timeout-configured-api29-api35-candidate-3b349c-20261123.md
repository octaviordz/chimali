# T122 ProcessTransportSelection snapshot-timeout diagnostic evidence — 2026-11-23

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/ProcessTransportSelection.kt`, SHA-256 `AA75D75F3463E4B795E2162B7A4DF305F0174D0FCB58DEEC6C99A837B3A574E5`.
- Temporary exact-candidate instrumentation source: `evidence/candidate-3b-t122-process-transport-timeout-api29-api35-20261123/configured-probe-source.kt`, SHA-256 `CEE29F6A32363ACAE7FAE9B3E18C841B78AB52D954670FDA936D33054C8C6677`.
- Probe delays a synthetic settings repository past a 50 ms snapshot deadline. It verifies the process selection enters `InitializationTimeout`, no transport factory runs, and the fixed timeout diagnostic reaches the configured private debug log. No transport or Bluetooth device is created.
- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 instrumentation test passed. XML SHA-256 `4773464F720A7331655C1106D785C39C11F3A095FC00D5A671B174ADA7B777A4`; filtered Logcat SHA-256 `0FE8C30068A3174D0D1A7902FA1E40190FA09EA2EB6F614BB1E7EAEA16243BC3`.
- Android 15/API 35 AOSP emulator: 1/1 instrumentation test passed. XML SHA-256 `97979BA35051487C98C3341B14AB7C6E80796C497A25855F7718A90123884335`; filtered Logcat SHA-256 `5238FED178A58FF2514C5FED0879374454B31E38B455506230716BCD1B63B2BF`.
- Both outputs contain `ProcessTransportSelection: Initial preference snapshot timed out`. No synthetic preferences or transport values are logged.
- Limits: snapshot timeout branch only. Activation/cleanup failures, release routing, rotation/fallback and other devices remain UnVerified. T122 remains open.
