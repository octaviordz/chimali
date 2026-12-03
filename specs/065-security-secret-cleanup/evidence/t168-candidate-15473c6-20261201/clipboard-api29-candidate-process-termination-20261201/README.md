# Candidate-bound clipboard ordinary process termination observation

Date: 2026-12-01
Candidate commit/tree: 15473c612ff89c472805f945170854afad6d0bc3 / 938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a
Device: physical Xiaomi Mi A2 (2ac6876), Android 10 / API 29; xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys
Run ID: t168cand15473api29termcand1201
Target package: com.chimali.clipboardaudit
Observer test package: com.chimali.clipboardaudit.test

## Observation

The reviewed candidate's exact clipboardAudit target and observer APKs were installed using the retained APKs whose SHA-256 digests are below. The host controller launched the synthetic target, confirmed a sensitive clipboard marker (EXTRA_IS_SENSITIVE=true), sent HOME, confirmed the target was backgrounded, then used am kill. It waited 31,005 ms. The independent observer then reported marker-match while the target was absent. No cleanup receipt was available; the recorded run status is Unverified (ordinary process termination; no terminal cleanup outcome observed). The observer verified ownership, submitted synthetic-marker cleanup, and independently observed absent. Cleanup succeeded. Both audit packages were then uninstalled successfully; a follow-up package query found neither package installed.

This confirms only that the synthetic OS clipboard entry remained current after this termination case on one API 29 device. It does not show app cleanup after termination, establish behavior under lock/sleep or other OEMs, or prove heap/provider/native/physical erasure. The outcome remains Unverified because there was no terminal receipt. This is consistent with best-effort cleanup limitations and does not change the candidate's existing review dispositions.

## Provenance

- Target application APK SHA-256: 00489cc74c0a659e66d757618e8a3c2789eec8a4c8bef26952621eda137a88c8 (candidate-15473c6-app-clipboardAudit.apk).
- Observer test APK SHA-256: 3fe4def8304bb8bba3a74c9d7db41a9de82f2890ec85d332ff9511dd066961b3 (candidate-15473c6-clipboardAudit-androidTest.apk). Both match the restricted candidate artifact manifest at D:/SEC065-heap-t168-candidate-15473c6-20261201/SHA256SUMS.txt; APKs are not copied into this repository.
- Host controller SHA-256: B2EFD4B0C0AC0360ABFA892A851C6BB5D5604544439903A960E3205D7C489A4C (tools/security/run-clipboard-observation.ps1). This controller is from the modified worktree, not from the reviewed candidate; the application and observer APK identities above are candidate-bound.
- Machine-readable observation file: clipboard-observation-t168cand15473api29termcand1201.json. It contains metadata and result classifications, not clipboard text.
- Termination evidence: targetBackgroundConfirmed=true; targetProcessKillRequested=true; targetProcessKilled=true; targetForceStopped=false.
- Synthetic marker cleanup: verified-absent-after-clear-request; cleanupSucceeded=true.

