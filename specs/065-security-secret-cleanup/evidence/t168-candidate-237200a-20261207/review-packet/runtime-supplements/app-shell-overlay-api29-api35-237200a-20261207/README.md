# Candidate-bound app shell overlay test evidence

This supplement is bound to candidate `237200aa3f4e05c346e8cb3f4be27aaff600b07a` / tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6` and canonical capture `8910af3d-9b5a-425b-8361-8f276f6748b6`. It maps the candidate's `AppShellWithOverlay` and `AppShellWithOverlayTest` to `U-APP-SHELL-OVERLAY-001` and `U-APP-SHELL-OVERLAY-TEST-001`. The canonical capture suite count remains unchanged; this is a separate runtime supplement.

Both Compose instrumentation tests passed on the physical Mi A2/API 29 and AOSP ATD/API 35. They check that main content remains composed beneath the settings overlay and that system-back restores a pending consent prompt without disposing the main shell. They use synthetic labels/state and do not contain actual secret values. The ordinary `com.chimali` package was not touched; only isolated `.shrunk` app/test packages were installed and then removed.

The tested `shrunkDebug` build is debuggable, so Android disables R8 optimization/obfuscation despite minification being configured. These tests do not establish sensitive ViewModel lifetime, heap cleanup, process termination, production signing/R8, or OEM breadth. Run `py -3 verify-evidence.py` to verify source inventory, transcripts, device identity, results, and reviewer-field preservation.
