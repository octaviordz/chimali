# MainActivity startup permission diagnostic source review — candidate 3b

- Date: 2026-11-24.
- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `app/src/main/kotlin/com/chimali/MainActivity.kt`.
- Source SHA-256: `62059b98d1b86964d582004252c348fae220f7e60dca742e5296e8241a05ac9e`.
- Candidate comparison: source matches the frozen candidate path byte-for-byte. This is implementer source review, not independent acceptance.

## Source finding

The permission-result callback reduces the result map to a Boolean `allGranted` and invokes the private warning helper only when at least one permission was denied. The helper checks `permissions.values.any { !it }`; it does not inspect or serialize permission keys, individual values, Activity state, exceptions, or user/account data. Its single direct `android.util.Log.w` call uses a fixed tag (`Chimali:MainActivity`) and fixed message (`Some startup permissions were denied at startup.`). No other diagnostic call appears in this source file.

## Output evidence and limits

`evidence/t122-mainactivity-permission-warning-diagnosticrelease-api29-api35-candidate-3b349c-20261123.md` reports 1/1 non-debuggable diagnosticRelease helper probes on physical Mi A2/API 29 and API 35 AOSP emulator; the fixed warning appeared and the synthetic permission-name marker was absent. The helper probe does not launch the Activity or trigger the operating-system permission prompt. Production signing/R8 identity, complete Activity reachability, other destinations and OEM behavior remain unverified. This source trace adds no runtime claim and does not close T122.
