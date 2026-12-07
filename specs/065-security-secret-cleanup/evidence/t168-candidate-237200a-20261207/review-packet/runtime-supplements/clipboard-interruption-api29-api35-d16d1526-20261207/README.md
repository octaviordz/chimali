# d16 clipboard interruption supplement

Candidate-bound supplemental clipboard evidence for `d16d1526` / tree `da06f9a5`, associated with canonical capture `3d40a43e-33b4-43fd-9bf4-a2c959488763`. This is not a coverage-suite result. The runner/classifier hashes, APK hashes, device/API, run IDs, and hashes of restricted raw receipts are recorded in `clipboard-evidence-manifest.json`. Sanitized observation records omit generated clipboard tokens and private receipt fields.

On the Mi A2/API 29 and AOSP ATD/API 35, ordinary process termination was followed by an independent `marker-match` observation after the scheduled 30-second deadline. Force-stop also left the marker present, but no app terminal cleanup outcome was observable; keep automatic cleanup after force-stop **Unverified**. In each run the independent observer used ownership-checked clearing and verified absence. That observer action does not establish automatic app cleanup.

All audit target/test packages were uninstalled after the runs and package absence was verified on both devices. Raw receipts remain restricted in the directory in the manifest and are excluded here.
