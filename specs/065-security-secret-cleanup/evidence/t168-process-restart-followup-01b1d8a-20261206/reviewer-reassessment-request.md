# Reviewer reassessment request — candidate 01b1d8a process restart

Please reassess `U-APP-PROCESS-RESTART-TEST-001` against the supplemental two-phase execution and exact-candidate source bindings in this folder. The exact candidate test registered a synthetic credential, force-stopped the isolated app package, then recovered and signed with that credential in a fresh process. Both phases passed on API 35 AOSP ATD.

Please state the narrow scope supported by this run and preserve unsupported production R8/signing, heap, provider/native/storage erasure, OEM, and live authenticator behavior as unresolved. Record any disposition only in a new reviewer-authored addendum; preserve the original 348-row response and sealed candidate packet. This evidence does not authorize integration or release approval. T168 remains open.
