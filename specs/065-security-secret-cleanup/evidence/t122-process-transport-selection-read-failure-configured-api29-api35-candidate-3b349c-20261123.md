# T122 ProcessTransportSelection preference-read diagnostic evidence — 2026-11-23

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/ProcessTransportSelection.kt`, SHA-256 `AA75D75F3463E4B795E2162B7A4DF305F0174D0FCB58DEEC6C99A837B3A574E5`.
- Temporary exact-candidate instrumentation source: `evidence/candidate-3b-t122-process-transport-selection-read-api29-api35-20261123/configured-probe-source.kt`, SHA-256 `F1842978C5F3E71E63A5679B7C54D9AABED95D057015D88983F2202667EF2FE5`.
- Probe injects `IOException` from a synthetic settings repository. It verifies the selection becomes unavailable with `PreferenceReadFailed`, no transport factory is called, and the configured private debug log contains the fixed diagnostic without the exception marker. No transport or Bluetooth device is created.
- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 instrumentation test passed. XML SHA-256 `14A3A0BA670ABCBBE3F922FC4CFD8A0CD7E773B6D647602E4CD9405D060C93B6`; filtered Logcat SHA-256 `B2BCA06CEA1556E49CF50BD8E5098E2E2C6390DE3077E0F6F1779443771BF0FB`.
- Android 15/API 35 AOSP emulator: 1/1 instrumentation test passed. XML SHA-256 `3DDEAAF82A2472192DA7DAF52951FA30CE155117BEB198A5982A2911101E1495`; filtered Logcat SHA-256 `975F1C94959E60BA132DE7ADBA3DC4C790B5A6CE071A504732EAF7E58E4D65AC`.
- Both outputs contain `ProcessTransportSelection: Unable to read saved transport preference`; the synthetic exception marker is absent.
- Limits: preference-read IOException branch only. Snapshot timeout, activation/cleanup failures, release routing, rotation/fallback and other devices remain UnVerified. T122 remains open.

