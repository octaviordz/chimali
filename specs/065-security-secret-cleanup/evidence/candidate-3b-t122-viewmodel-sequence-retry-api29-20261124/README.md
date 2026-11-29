# API 29 composite deletion retry — candidate 3b

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Device: physical Xiaomi Mi A2 (`jasmine`), Android 10 / API 29, serial `2ac6876`.
- Product source under test: `CredentialManagementViewModel.kt`, candidate SHA-256 `819A8B68650BA10773DDC452FC654B9F693B7208091DD013F36561105A61AA4D`.
- Variant: non-debuggable, minified and resource-shrunk `diagnosticRelease`; isolated package ID `com.chimali.diagnosticrelease`; development signing. Test-only ProGuard rules preserve the ViewModel and repository seam and alter optimization for exercised code.

## Result

The composite probe was run five consecutive times on the physical API 29 device. All five runs passed. Each run drove single-delete, delete-all and pending-removal commit failures through one ViewModel and asserted all three repository calls in order, fixed private-file diagnostics, fixed user-facing error states, marker absence from private output and marker absence from app-process Logcat. The target was asserted non-debuggable.

This reduces, but does not explain, the earlier composite-sequence failure retained in `candidate-3b-t122-viewmodel-deletion-diagnosticrelease-api29-api35-20261124/TEST-API29-Mi-A2.xml`. Treat the previous failure and this 5/5 retry together; do not erase or reinterpret the failure as a confirmed test-harness issue. The result is bounded to this diagnostic package, test-only R8 seam and development signing, and does not establish production signing, mappings or ordinary package reachability.

The API 35 AOSP emulator also ran the earlier call-ledger composite probe once successfully as part of the connected Gradle task. The retained repeat transcript covers only the five direct Mi A2/API 29 runs.

## Cleanup

The diagnostic app/test packages and uploaded APKs were removed after the run. A follow-up package-list check found no `com.chimali.diagnosticrelease*` package on the Mi A2 or API 35 emulator. Existing `com.chimali` packages and app data were not cleared or modified.
