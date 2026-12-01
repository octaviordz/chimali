# T168 clipboard receipt cancellation handoff (modified worktree)

- **Date:** 2026-12-01
- **Worktree HEAD:** `cc47ffebca82b082fb5a71511a72de6e22ce0c52`
- **Worktree tree at capture:** `f3c59769b4a0892d8715ebdda6964f403516b935` (working tree contained uncommitted changes)
- **Candidate relation:** Modified-worktree implementation evidence only; not candidate-bound to `15473c6` and not a refreshed-candidate result.

## Finding and change

If a caller coroutine was cancelled after clipboard publication and scheduling but before it could retain the returned receipt, the timer remained scheduled, but no caller necessarily retained the receipt generation for `onCleared` to transfer to the application custodian. A terminal receipt could therefore occupy one of the service's two bounded receipt slots without an acknowledgement or abandonment disposition.

`AndroidClipboardManagerService.copySensitiveData` now registers a completion handler on the calling job after installing the scheduled cleanup. If that caller completes abnormally, the pending receipt is transferred to the custodian. Normal completion leaves receipt acknowledgement with the caller; existing cancellation handling and the fixed cleanup timer remain unchanged. The handler captures only the receipt generation and never clipboard content or token material.

## Verification

- New regression: `AndroidClipboardManagerServiceTest.cancelled receipt caller transfers scheduled cleanup to custodian`.
- Full `AndroidClipboardManagerServiceTest` class passed **34/34** on Android Host Test, with 0 failures, errors or skips.
- `:core:common:ktlintCheck` passed.

The regression cancels the caller after receipt delivery but before caller acknowledgement, confirms the pending receipt remains scheduled, advances to its 30-second cleanup deadline, verifies the clear call, and confirms the custodian releases the terminal receipt slot.

## Limits

This test establishes caller-cancellation receipt handoff and timer retention in a host test only. It does not prove physical clipboard removal, Android process-death behavior, production signing/R8, or clipboard contents after an interrupted app process. The implementation cannot run after force-stop; the feature contract remains best effort and does not claim guaranteed removal.

## Digests

See `SHA256SUMS.txt` for the XML report and source/test inputs.
