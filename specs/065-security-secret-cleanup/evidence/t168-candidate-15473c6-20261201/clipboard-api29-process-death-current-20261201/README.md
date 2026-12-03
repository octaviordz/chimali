# T168 clipboard force-stop observation — modified-worktree

Date: 2026-12-01

## Result

On the physical Xiaomi Mi A2/API 29, the isolated target published a synthetic sensitive clip and was force-stopped. After a 31-second observation delay, the separate observer found the marker still current. No terminal cleanup receipt was observed, so the run is **Unverified** (`terminalOutcomeStatus=NoTerminalOutcomeObserved`). The observer confirmed ownership before submitting a clear request and then observed the clipboard as absent. The target was absent during observation; the observer process matched its result PID. Both audit packages were uninstalled after evidence capture.

The controller regression suite passed the synthetic force-stop and process-kill missing-receipt cases, including successful ownership-checked marker cleanup.

## Identity and limits

- Repository HEAD: `cc47ffebca82b082fb5a71511a72de6e22ce0c52`; worktree is modified.
- Run ID: `t168cand15473api29death2-1201`; device serial `2ac6876`, API 29.
- Artifact SHA-256: `0a6ce1402f670c0d0c1055b587e1ed0f627d05a57661b4e321ba6b6ef083e4c5`.
- Controller SHA-256: `b2efd4b0c0ac0360abfa892a851c6bb5d5604544439903a960e3205d7c489a4c`.
- Synthetic regression test SHA-256: `ca0485258198afb771985e8b0171d20fea50fdf5dc10c525c176158fd0f29751`.
- Observer result records metadata only and never reads clipboard text.
- This validates only modified-worktree host-controller recovery and synthetic clipboard cleanup on one device. It does not show that Android delivers cleanup after force-stop, nor is it candidate-bound product evidence. T168 remains open; the reviewed candidate remains Do not approve with 343 unresolved rows.