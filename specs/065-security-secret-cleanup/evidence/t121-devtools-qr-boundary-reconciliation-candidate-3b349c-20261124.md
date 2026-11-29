# T121 Development Tools QR boundary reconciliation — candidate 3b

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Usage: `U-FIDO-MNEMONIC-DEVTOOLS-UI-001`, source `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/DevelopmentToolsScreen.kt`, candidate inventory source SHA-256 `f183db7b0144bbb6d70d775afaf824f597add6fc3098d9fe336dd4869a67cf74`.
- Test source: `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/presentation/ui/DevelopmentToolsScreenTest.kt`, candidate inventory source SHA-256 `e32a5b262c42bea7ec865db0b24367448227d01c838ce2b839273555a99ae919`.
- Both tracked sources match the frozen candidate byte-for-byte. Inventory usage record was reconciled on 2026-11-24; its prior candidate-262 boundary/revision/status/evidence are retained in `revision_history`.

## Candidate boundary result

The candidate screen retains debug-only mnemonic display, manual recovery input, QR scanning, copy and clear actions. Its rendered seed section states that QR export is disabled because the renderer cannot securely erase its data. The source contains no Qrose painter/import, QR seed payload, or export control. The test source includes `seedQrExportIsDisabledAndClearRemainsAvailable`, which asserts the disabled explanation, absent QR control/image, and retained copy/clear actions. The previously recorded execution of that test is on a dirty exploratory worktree and is not promoted to candidate runtime evidence here. A stale KDoc bullet still describes seed QR export; it is documentation-only and should be corrected in a future source revision.

The inventory mapping is now scoped as follows:

- `BND-UI-003` remains applicable to manual recovery text entry and its renderer/IME boundary.
- `BND-SYS-001` remains applicable to QR scanner ingestion and ML Kit/CameraX-owned copies.
- `BND-UI-004` is historical only for the removed seed QR renderer and has no active candidate usage row.

The `U-FIDO-MNEMONIC-DEVTOOLS-UI-001` inventory record now carries only `BND-UI-003`, identifies candidate 3b, describes the disabled export, and preserves the former boundary assignment in revision history. The old source-inventory artifact was retained at `evidence/source-inventory-candidate-3b-before-ui004-reconciliation-20261124.json` so earlier index records keep their exact digest.

## Remaining owner outcomes

This mapping does not verify candidate UI execution, Compose/IME string release, QR scan/provider runtime copies, seed import terminal cleanup, or heap behavior. It resolves the stale active-use assignment for `BND-UI-004` only; T121 remains open.
