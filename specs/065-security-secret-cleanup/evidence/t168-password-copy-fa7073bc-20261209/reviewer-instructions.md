# Focused reviewer instructions — `U-VAULT-PASSWORD-DETAIL-COPY-001`

1. Verify `SHA256SUMS.txt` and run `python -B verify.py` before review.
2. Confirm candidate `fa7073bc`, tree `1d9117eb`, canonical capture `808f6e8c`, and supplemental run `d3b712f8` in `binding.json` and `execution.json`.
3. Assess whether the exact-candidate `VaultListScreenTest.passwordDetailMarksAndAttemptsForegroundCleanupAfterThirtySeconds` supports the password-detail copy path on Mi A2/API 29 and API 35 ATD. The test also runs four other `VaultListScreenTest` methods; all five pass on each device.
4. Scope any disposition to the synthetic, foreground flow. It checks sensitive metadata and submission of a cleanup request after 30 seconds. It does not independently observe clipboard absence after that request and does not establish process-death cleanup, force-stop, clipboard-history removal, production R8/signing, heap/native/provider erasure, or universal OEM behavior.
5. Return a row-specific disposition and rationale in a separate sibling directory. Leave this supplement and the completed candidate review response unchanged.
