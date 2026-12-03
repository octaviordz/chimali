# T168 clipboard process termination — current controller run

Date: 2026-12-01

## Result

On physical Xiaomi Mi A2/API 29, the controller launched an isolated synthetic clipboard target, confirmed the target was backgrounded, killed its process with `am kill`, and waited 31 seconds. The independent observer then confirmed that the synthetic marker was still the current clipboard item. No terminal cleanup receipt was observed; the record explicitly says `NoTerminalOutcomeObserved` and remains **Unverified**. The observer submitted an ownership-checked clear request and independently confirmed the clipboard was absent afterward. The target was absent and the observer was alive under the recorded observer PID. Both isolated packages were uninstalled after the run.

The controller synthetic regression suite passed for missing receipts after both force-stop and ordinary process termination, ownership-checked synthetic-marker cleanup, and unconfirmed process-kill failure.

## Identity and limits

- Repository HEAD: `cc47ffebca82b082fb5a71511a72de6e22ce0c52`; worktree contains uncommitted changes.
- Run ID: `t168cand15473api29term2-1201`; physical device serial `2ac6876`, API 29.
- Artifact SHA-256: `d93bd97cdf807dbb992c185541247fe19cdde504ac399b2831a376cadcf55578`.
- Exact controller SHA-256 at run: `b2efd4b0c0ac0360abfa892a851c6bb5d5604544439903a960e3205d7c489a4c`.
- Regression test SHA-256 at validation: `ca0485258198afb771985e8b0171d20fea50fdf5dc10c525c176158fd0f29751`.
- The test record contains metadata only; clipboard text is never read by the observer.
- This is modified-worktree harness validation, not candidate-bound product evidence. It demonstrates observer recovery and safe marker cleanup; it does not show automatic cleanup occurred after process termination. The unverified outcome is retained as such.
- Candidate `15473c6` remains **Do not approve** with 343 reviewer rows unresolved; T168 remains open.