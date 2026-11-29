# FIDO BLE GATT unauthenticated-request diagnostic on physical devices — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/FidoBleGattServer.kt`, candidate SHA-256 `d001f88c68f0e4c2e8db0398e18958557110a4ba7ac4dada2c6cbecc0c96b286`.
- Exact temporary probe source: `candidate-3b-t122-fido-ble-gatt-physical-api29-api35-20261123/FidoBleGattServerConfiguredT122ProbeTest.kt`, SHA-256 `99a4e56d4dd6d020382fe655aa2ff9bb3b8037ba2ba7ad228940709a2ed329ff`. It invoked the production callback with a synthetic unbonded device and mocked GATT characteristic/response sender. It asserted the expected authentication status, fixed Kermit warning in test-process Logcat, and absence of the synthetic address and bond-state markers.
- Mi A2, Android 10/API 29: 1/1 passed; XML SHA-256 `5f392c75d5db6854f0daf1365680d693373f759ac04a5c5344a61d18bbd4a33d`.
- ASUS AI2302, Android 15/API 35: 1/1 passed; XML SHA-256 `5bc097c5c63149d072293f124afd6e5acf4ed4fa0f8ea07cc0e16e04fad9b1be`.
- This is a callback simulation through debug/test Kermit Logcat, not a real GATT peripheral/host session. Release routing and remaining T122 source/destination combinations remain UnVerified. T122 remains open.
