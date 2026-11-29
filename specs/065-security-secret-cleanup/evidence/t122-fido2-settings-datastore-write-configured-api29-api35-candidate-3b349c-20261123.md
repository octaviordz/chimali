# T122 FIDO2 settings DataStore write diagnostic evidence — 2026-11-23

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2SettingsRepositoryImpl.kt`, SHA-256 `FB2672C1A31D3C980FEC2B049F4C9A279D8210FCDF5273D7487BA5DA25BFBE7`.
- Temporary exact-candidate instrumentation source: `evidence/candidate-3b-t122-fido2-settings-write-api29-api35-20261123/configured-probe-source.kt`, SHA-256 `FED9430362253D5C76613C314C0414B195540BF1FDB412B633B80B3A4787D3CD`.
- Probe injects an `IOException` with a synthetic marker from a test `DataStore.updateData` implementation while saving a synthetic transport preference. It verifies `TransportSaveResult.WriteError` and the configured private diagnostic; no production preference store is changed.
- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 instrumentation test passed. XML SHA-256 `8B068C1D2890F4A56E8793AE4FD8B67886EA0FD2F6169835293B417AEAF88BE9`; filtered Logcat SHA-256 `C30FDF11619AF7AC25BE81BA8F043626A4BBBA68FF6631E4585717F88179C41E`.
- Android 15/API 35 AOSP emulator: 1/1 instrumentation test passed. XML SHA-256 `75E9D61EC5E07999DDE9DE9FAFACE1766354301CA0E6504E4953E6AA36330C74`; filtered Logcat SHA-256 `5EB4726D98DD40DD2BAF08DD195814EDFA7E36F18F9FDC94B5B7CA30142DAA04`.
- Both outputs contain only the fixed `Failed to update transport preference` diagnostic; the exception marker and synthetic transport code are absent. The private log assertion passed on both devices.
- Limits: covers the DataStore write-IOException branch only. Legacy encrypted-preference provider failures, DataStore read errors, release routing, rotation/fallback and other devices remain UnVerified. T122 remains open.
