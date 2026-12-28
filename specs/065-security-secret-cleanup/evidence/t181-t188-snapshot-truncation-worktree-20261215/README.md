# Snapshot decoder focused check

Worktree HEAD b19dc8bab7120d6be3da09a39215165a838c274e with uncommitted test patch in this folder and other pre-existing uncommitted changes. This run is worktree evidence, not a clean candidate capture.

Gradle 9.6.0 with JetBrains Runtime 21 ran :feature:fido2:testAndroidHostTest with the named test filter. Result: 1 test passed, no failures or skips. Truncated JSON is rejected before the decoder callback. For valid JSON with an injected decoder failure, the captured sanitized byte array is zeroed. Extracted parser character owners were not directly observed.

T181 and T188 remain open. A candidate-bound run and independent reassessment are needed.
