# T122 independent review outcome — candidate 3b

## Review record

- Candidate reviewed: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- The repository owner reported review completion on 2026-11-26. The reviewer-authored responses are recorded in `t122-independent-review-matrix-candidate-3b349c-20261124.md`.
- Reviewer name and role are not recorded in the response matrix.
- The retained structural audit verifies 56 numbered source rows, 243 local evidence links, complete dispositions and rationales, and no missing linked files. It does not verify the semantic correctness of the review.

## Dispositions

| Disposition | Rows |
|---|---:|
| Accept | 2 |
| Accept with limitation | 52 |
| Needs correction | 2 |
| Unable to conclude | 0 |

The independent review process is complete. The result does **not** accept or close T122; two rows require correction and other evidence limitations remain.

## Findings requiring correction

- **Row 17 — `BluetoothHidDeviceWrapper.kt`:** the reviewer cites two corrections. First, API 35 `diagnosticRelease` evidence shows the stale `hid.unregisterApp()` call can throw `SecurityException` that escapes `connect()` before the wrapper's expected diagnostic or failure result. The candidate catches `IllegalStateException` at this cleanup point but not `SecurityException`. Second, a `getProfileProxy()` false return exits initialization after one request despite `initMaxRetries = 3`; the candidate-bound proxy-false probe observed exactly one request on API 29 and API 35. See `t122-bluetooth-hid-transport-stale-unregister-permission-diagnosticrelease-api35-candidate-3b349c-20261124.md` and `t122-bluetooth-hid-device-wrapper-proxy-false-initialize-api29-api35-candidate-3b349c-20261125.md`.
- **Row 38 — `BluetoothHidTransportImpl.kt`:** the same stale-unregister `SecurityException` escapes `connect()` without the expected transport failure diagnostic. This is the same underlying wrapper cleanup path surfaced through the transport API, not a distinct unsafe log payload. See the stale-unregister report above.

The shared stale-unregister path is a candidate-level behavior gap. Any remediation changes the frozen product source and would require a refreshed candidate; no product-source change is made in this record. The proxy-false retry finding is separately observable and should retain its own regression assertion.

## Scope and remaining work

The review accepted or accepted with limitations the other 54 rows, as detailed in the response matrix. Remaining limits include live HID host behavior, production signing and runtime destination evidence, and uncovered emitter/branch/destination combinations. The matrix's row 15 rationale explicitly discusses diagnostic snapshot, SET_REPORT and `onGetReport`; its implementer evidence-pointer column also links the later `onVirtualCableUnplug()` probe. Treat that extra callback probe as supplemental implementer evidence unless the reviewer explicitly confirms reviewing it.

T122 remains open pending correction handling for rows 17 and 38, completion of applicable runtime/destination evidence, and an explicit T122 disposition after those gaps are resolved.
