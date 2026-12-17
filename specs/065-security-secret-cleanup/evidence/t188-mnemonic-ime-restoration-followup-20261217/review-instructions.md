# Reviewer instructions

Please reassess only `USAGE-U-FIDO-MNEMONIC-IME-POLICY-001` at candidate `25268e5c01e96e911c8a8af69d33c8494bf1405a` / tree `b965f7aaab3d59d7e3832423a38a7ece674b0ce9`.

1. Verify `SHA256SUMS.txt`; run `python verify.py --repository <repository-containing-candidate-commit>` to confirm candidate/tree/parent, source Git blobs, JUnit and log digests.
2. Inspect `SensitiveMnemonicInputPolicy.kt`, `DevelopmentToolsScreen.kt` and `DevelopmentToolsScreenTest.kt`. Confirm the test covers the EditorInfo flags/surrounding text and restores the previous autofill setting after the manual form leaves composition.
3. Review the exact API 35 report and input-method preflight. Decide whether this evidence changes the prior Unresolved disposition and provide a row-specific disposition, rationale and explicit limits.
4. Distinguish advertised EditorInfo hints from proof that the keyboard or autofill provider obeys them. The packet covers only the observed AVD/default LatinIME configuration.

Do not infer behavior for other IMEs/devices, memory erasure, production R8/signing, release, hosted integration or overall T188 acceptance.
