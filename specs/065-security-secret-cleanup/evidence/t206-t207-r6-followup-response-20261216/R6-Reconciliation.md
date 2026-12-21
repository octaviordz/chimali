# R6 follow-up reconciliation

Derived additively from the verified R5 ledgers. Prior candidate records and R5 source files remain unchanged.

- T181: 52 Accepted with limitations / 31 Unresolved of 83. New T181 dispositions: captured diagnostics helper and CTAP response builder, both at `eaef3145d3669d46f1f9dfdfabd866c7f7e96f25` / `3a9c1b2789fab5910175abe74391f801182b7ace`.
- T188: 50 Accepted with limitations / 46 Unresolved of 96. New disposition: CTAP response builder at `eaef3145d3669d46f1f9dfdfabd866c7f7e96f25` / `3a9c1b2789fab5910175abe74391f801182b7ace`, superseding the prior Unresolved state for this row.
- T188 captured diagnostics helper: its previous Accepted with limitations record at `36a1b0d982ac9a4ea958d18eed86c4aab01f38d6` remains unchanged. No second T188 review is counted. Its c90/f5 baseline record remains separately visible. The 136-ID union retains the historical c90/f5 view and counts this current T181 overlay once.
- T207: 87 Accepted with limitations / 49 Unresolved of 136. Two unique IDs change in the 136-ID union: captured diagnostics and the shared T181/T188 CTAP ID; the CTAP row is counted once while both task-specific decisions remain distinct in the 83/96-row ledgers.
- R5-F01: Accepted with limitations as a documented preservation exception. This is evidence-integrity tracking, not a usage row and not included in these counts. Both verifier digests and the original manifest digest remain unchanged; original verifier recovery and modification history remain unavailable/unverified.

T181, T188 and T207 remain open under their own criteria. The traced reports are retained host/JVM evidence; no broader device, provider/native/OS, production, release, integration, publication or promotion acceptance is inferred.
