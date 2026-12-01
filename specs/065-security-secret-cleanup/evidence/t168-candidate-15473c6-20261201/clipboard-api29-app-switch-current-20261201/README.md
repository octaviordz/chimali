# T168 clipboard app-switch observation — modified-worktree

Date: 2026-12-01

## Result

On physical Xiaomi Mi A2/API 29, the synthetic target published a sensitive clipboard marker and was backgrounded. At the 30-second scheduled deadline, the target emitted a receipt with `SkippedOwnershipUnavailable` and timing verification passed. The independent observer then found the synthetic marker still current; the host performed ownership-checked test cleanup and verified the marker absent. The target and observer were separate live processes during observation. Both isolated packages were uninstalled afterward.

This demonstrates the product's best-effort path when background clipboard ownership cannot be read: it records a safe skip instead of blindly clearing. It does not establish behavior across other Android versions/OEM policies or app-process termination.

## Identity and limits

- Repository HEAD: `cc47ffebca82b082fb5a71511a72de6e22ce0c52`; worktree contains uncommitted changes.
- Run ID: `t168cand15473api29switch-1201`; device serial `2ac6876`, API 29.
- Artifact SHA-256: `9d0d3a9d99f6c2be400508b0507536befea186b7868bd858aed5e24139a79d0f`.
- Controller SHA-256: `b2efd4b0c0ac0360abfa892a851c6bb5d5604544439903a960e3205d7c489a4c`.
- Regression test SHA-256: `ca0485258198afb771985e8b0171d20fea50fdf5dc10c525c176158fd0f29751`.
- Observer output is metadata-only; it does not read clipboard text.
- This is modified-worktree evidence, not candidate-bound evidence. It covers one synthetic clipboard run on one physical device only. The original candidate disposition remains Do not approve with 343 unresolved rows; T168 remains open.