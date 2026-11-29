# Bluetooth adapter-state permission diagnostic on physical devices — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothAdapterStateWaiter.kt`, candidate SHA-256 `8bff2fc5eeb65ccd8a801714dc2c46a5bf427fc29af88a077802062cb179ba1a`.
- Exact temporary probe source: `candidate-3b-t122-bluetooth-adapter-waiter-physical-api29-api35-20261123/BluetoothAdapterStateWaiterConfiguredT122ProbeTest.kt`, SHA-256 `842954cc2b85e15c8632de7e2bdc852df69c7d94d58150c579e12daf9b91a769`. The production waiter received a synthetic adapter-provider `SecurityException`; the probe asserted `BluetoothAdapter.ERROR`, the fixed permission diagnostic in process Logcat, and absence of the synthetic exception detail.
- Mi A2, Android 10/API 29: 1/1 passed; XML SHA-256 `09bcb0e741173a66d9c88324200f939a379ab25391b7f448285b3259cd392015`.
- ASUS AI2302, Android 15/API 35: 1/1 passed; XML SHA-256 `abfdf424b2c1a842a4ffbcc386e33036defbf068df4d7eebb207a655ed04e079`.
- This is a synthetic permission-failure branch through debug/test Kermit Logcat and does not query or change the physical adapter. Release routing and the rest of T122 remain UnVerified. T122 remains open.
