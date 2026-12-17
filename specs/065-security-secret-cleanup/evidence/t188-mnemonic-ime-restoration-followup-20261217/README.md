# T188 mnemonic input policy follow-up

This packet requests an independent, row-specific disposition for `USAGE-U-FIDO-MNEMONIC-IME-POLICY-001` at candidate `25268e5c01e96e911c8a8af69d33c8494bf1405a` / tree `b965f7aaab3d59d7e3832423a38a7ece674b0ce9`.

The exact candidate API 35 AVD test passed 1/1. It checks the focused editor's Android `EditorInfo`: no personalized learning, no extract/fullscreen UI, no auto-correct/auto-complete, no custom action label, and empty surrounding text. It confirms the window is marked `IMPORTANT_FOR_AUTOFILL_NO_EXCLUDE_DESCENDANTS` while the manual mnemonic form is composed, then toggles that form away and verifies the prior autofill importance is restored. The run recorded Android's `com.android.inputmethod.latin/.LatinIME` as the default and only installed input-method service.

The packet includes the prior T188 review row, current crosswalk row, exact source snapshots, JUnit report, normalized build log, device preflight summary, provenance, verifier, reviewer instructions and SHA-256 manifest.

The evidence does not establish that the IME honors its flags, behavior of other IMEs, physical-device behavior, autofill service handling, renderer/accessibility caches, heap/native/provider/OS copies, production R8/signing, release, hosted integration or overall T188 closure.
