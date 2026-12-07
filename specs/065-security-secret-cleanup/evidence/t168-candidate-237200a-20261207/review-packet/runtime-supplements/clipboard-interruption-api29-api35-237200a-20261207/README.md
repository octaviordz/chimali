# Clipboard interruption follow-up — candidate 237200a

This supplement is bound to candidate `237200aa3f4e05c346e8cb3f4be27aaff600b07a` / tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6`, canonical coverage capture `8910af3d-9b5a-425b-8361-8f276f6748b6`, and the trusted harness recorded in `clipboard-evidence-manifest.json`. The audit target and observer APKs were rebuilt from the exact candidate checkout. Their SHA-256 digests and candidate source bindings are recorded in the manifest.

On both Xiaomi Mi A2/API 29 and AOSP ATD/API 35, the `scheduled-attempt` cohort observed the scheduled clear request and then observed the synthetic clipboard marker absent while the target process remained alive. In `process-termination`, the target was backgrounded and terminated with ordinary `am kill`; the observer still matched the sensitive marker after the 30-second deadline, with no target terminal cleanup outcome. In `process-death`, force-stop left the marker present after the deadline and no terminal target outcome; this remains **Unverified**. After both interrupted runs, the independent observer performed ownership-checked cleanup and verified the marker absent. That observer cleanup is not application cleanup.

One excluded API 29 attempt is retained under `excluded-attempts/`: it failed at device preflight because the audit packages had already been uninstalled. It had no target-ready receipt, no observer result, and no clipboard copy, so it is not counted as an observation.

The target and observer packages were absent before installation and were uninstalled after the six valid runs; package absence was verified on both devices. No clipboard text was read and no real credential was used.

**Limits:** one physical API 29 device and one API 35 AOSP emulator; no lock/sleep cohort, clipboard preview/history assessment, production signing/R8, OEM breadth, native/provider erasure, or real-secret handling. Review these claims and all four linked owner rows independently; no reviewer disposition is supplied here.
