# Focused reviewer instructions — `U-APP-SESSION-TRIM-001`

1. Verify `SHA256SUMS.txt` and run `python -B verify.py` before review.
2. Confirm the exact `fa7073bc` candidate/tree, canonical capture, and separate supplemental run in `binding.json` and `execution.json`.
3. Assess whether the included production callback, policy helper, test source, and two JUnit reports support `U-APP-SESSION-TRIM-001` for the narrow claim that `ChimaliApplication.onTrimMemory` forwards the three severe levels to the production `MasterSeedProvider` session-generation fence.
4. The test invokes `onTrimMemory` directly; it does not prove that Android delivered a real memory-pressure callback. It does not establish heap/ART/native/provider erasure, cancellation completion for every borrower, production R8/signing, or release readiness. Preserve these limits.
5. Return a row-specific disposition and rationale in a separate sibling response directory. Leave this evidence packet and the completed `fa7073bc` reviewer response unchanged.
