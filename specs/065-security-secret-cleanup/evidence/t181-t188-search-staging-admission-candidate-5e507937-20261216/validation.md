# Validation and limitations

- Candidate commit/tree/parent: `5e507937a283201fee633315f16d2c404b560532` / `0fc587b4a1ce6de7786d2c006e65fd9486d57307` / `b4833602b5d07acc32c54354382514eb3eba4432`.
- Retained focused host reports were generated after the candidate commit and their source snapshots match the committed Git blobs. No raw console transcript was retained.
- Results: repository outer suite 16/16; nested credential-management suite 46/46 (includes `search cancellation after emission erases credential and source row`); ViewModel suite 32/32. Total 94 passed, 0 failed, 0 errors, 0 skipped.
- Focused KtLint passed before commit on the same source bytes; no post-commit KtLint run is claimed. The commit was created with normal hooks; this packet does not include a hook transcript.
- A later additional rerun did not reach tests: Gradle bootstrap failed to load `native-platform.dll` from `D:\packages\gradle`; a wrapper fallback failed to access the C: distribution lock. These attempts produced no test result.
- The worktree contained unrelated tracked and untracked changes. Only the four named source/test paths are bound here; clean-checkout execution is not claimed.
- Host/JVM synthetic evidence only. No heap, Android device, provider/native/OS, physical erasure, production R8/signing, release, hosted integration, publication or promotion conclusion.
