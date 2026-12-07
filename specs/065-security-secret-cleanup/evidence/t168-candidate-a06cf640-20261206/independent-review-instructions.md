# Independent Review Instructions — Candidate `a06cf640`

Review exact candidate `a06cf6400fae57c991cbf2a4be97ded66fce269f` (tree `aeed8e59a53375f9da513773564584bb4ac2cd26`) using this packet and the candidate Git commit. Verify `SHA256SUMS.txt`, the source inventory, capture manifest/artifact hashes, and the canonical decision before assessing claims.

Complete all five reviewer-owned columns in `t168-independent-review-response-template.csv` for the 348 usage rows. The prior `2456a225` response and all earlier candidate dispositions are historical context only and must not be transferred. Record a scoped assertion/evidence assessment and rationale for every row; leave unsupported or unobserved claims `Unresolved`.

Focus on the candidate delta and new evidence:

- Review `candidate-source-delta.md` and the candidate diff from `2456a225` to `a06cf640`.
- Optional navigation aids are in the sibling directories `../t168-reviewer-report-name-candidates-a06cf640-20261206/` and `../t168-reviewer-source-reference-candidates-a06cf640-20261206/`. Their verifiers bind report/source leads to this exact candidate and capture. They do not change the template, establish security coverage, or imply a disposition; inspect each cited test and retain `Unresolved` when it does not support the specific row.
- Inspect `heap-vaultviewmodel-delete-a06cf640-20261206/README.md`, its exact-candidate test XMLs, evidence manifest, and sanitized HPROF analyses. Run its verifier if you have access to the restricted raw directory. Assess whether the ViewModel list owner, real delete intent, and cleared buffers support the precise vault deletion rows. Retain the unknown-origin unrooted matches and audit-build limits.
- Inspect `clipboard-force-stop-api29-api35-20261206/README.md`, both sanitized records, its evidence manifest, and verifier. It records verified post-deadline force-stop observations on API 29 and API 35: the sensitive marker remained present, with no app terminal cleanup outcome. The observer then verified absence after its separate ownership-checked test cleanup. Do not treat this as an automatic cleanup pass.
- Inspect the full fresh candidate capture reports under `candidate-run/` and the trusted comparison decision under `canonical-comparison/`. The result is comparison-only; it does not establish integration or release readiness.
- Review `diagnostic-logcat-api29-api35-20261207/README.md`, all four JUnit XMLs, and its verifier. The tests bind the debug and diagnosticRelease direct FIDO Logcat sink cases to this candidate on API 29 and API 35; the startup-permission test also checks the synthetic warning helper on both devices. Reassess the direct-sink and startup-warning rows only within their tested scope; the release-derived variant is devRelease-signed and uses diagnostic-only R8 keep rules.
- Review the `run-as: unknown package: com.chimali.fido2.test` cleanup warning as unconfirmed filter-file removal.

The new evidence does not establish successful automatic clipboard cleanup after force-stop: both exact-candidate runs observe the sensitive marker still present after 30 seconds and have no app terminal outcome. Other clipboard lifecycle behavior, production R8/signing, iOS, live HID, hosted integration, native/provider/physical-media erasure, and unmatched source rows remain outside the established claims. Preserve these limits and do not infer a T168 closure from the passing coverage comparison.

Return the completed 348-row CSV, independent disposition, findings, and a checksum manifest in a separate sibling directory named `t168-independent-review-response-a06cf640-20261206/`. Do not edit this packet or its blank template. Overall disposition should remain Pending unless every required evidence and review gate is met.
