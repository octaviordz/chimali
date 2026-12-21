# Consolidated R1 and R4 review
T. A. | Independent security reviewer | 2026-12-16

I authored earlier reassessments. I authored neither the original T188 response nor these implementations. I rely on the project owner's prior confirmation of cross-session independence. I cannot independently audit other sessions. Treat as supplemental if that confirmation excludes any candidate.

Use decisions.csv as the single 29-decision index. Each entry is Accepted with limitations for the stated assertion only. R4.csv mirrors entries 18-29. The T224 reference repeats the two T225 search decisions. The later T234 file records the additional evidence separately and does not replace or add to the 29 original requests. All template copies preserve the original field order and nonempty fields.

Root SHA-256 baed1fd4ec7554f28aca51ea83a5627242dfd654f6c7f725486b9ed59259cd2f
R4 SHA-256 72bac3a3102ed844a7bfc4419855ac6dcf3a93cf6dacc8bd5bb0b05f4858df4a
T234 rerun SHA-256 4e89daaad2c9f2fc573cbb6ed6c2284a3fe15f7de7809a5e58bfb445f459b66c

I verified CRCs, the wrapper manifest and recursive verification covering 246 nested manifest entries. Candidate-specific scripts and Git comparisons used the shared object database, including temporary candidate-specific Git indexes and the four eaef working files where required. The device packet passed five negative verifier tests. I reviewed retained test output without rebuilding or repeating product tests. No independent clean-build or process provenance claim.

## Evidence boundaries and follow-up
- T222 explicitly carries forward only the two 03a8 rows under each register. Incremental compilation and unrelated worktree changes limit provenance. Preserve c90/f5 history. Production reset needs routing and presence/window tests before any ceremony claim.
- T223 API only. Seven SQLDelight and failure tests support logical persistence and projection safety. Retain the distinct implementation decisions.
- T225 tests show query borrowing and delegated upstream cancellation, plus legacy collector disposal and cancellation. To extend this candidate to rejected emission, retain the emitted original and assert producer cleanup when the collector throws. No backport of T237.
- T227 generic diagnostics only. Explicit property sinks and retention need separate data-flow evidence.
- T228 reports at b557e3fb support the nine selected matching a1e48ff3 blobs. CTAP peer interoperability remains unresolved. A peer transcript and protocol-path assertions would be required if support is introduced.
- T229 and T230 use API 35 only. Sixteen tracked sources/build inputs and three untracked device tests including render coverage were inventoried. Lookup operation 840199, lookup cookie 1, segment cookies 2-5 pair. No decoded async slice claim. Paired-event checks observe zeros after delivery and source supports cleanup order. No error, death, OEM or physical peer coverage.
- T231 the JDBC abort on paired-device deletion preserves all seven populations. The independent reset operation deletes passkey projections and consent/RP metadata. Establish retention policy for HID, pairing, events and snapshots before prescribing any additional deletion.
- T232 both identity checks and all three tests apply only to the 140a4110 helper. T233 public vectors do not prove secret erasure or independent regeneration.
- T234 the original run compiled but recorded zero tests. Later API35 fake-launcher execution applies exclusively to 0be6f33c. Three source/test files match both candidates. The test changes title and subtitle together. It does not vary each field separately or exercise callbacks arriving after cancellation. Before accepting stale-result isolation, deliver a late old-session callback after identity replacement and assert the current request cannot be completed by it.
- T235 the synthetic consumer throws after serialization. The same nonzero array is zero before teardown and all five borrowed buffers match snapshots. Keep all other R6 limits. No actual device transport failure is shown.

No T181/T188/T207 or other task closure, production, release, R8/signing, hosted integration, publication, promotion, heap, native/provider/OS or physical erasure approval. Preserve every original packet and historical decision. Do not import mirrored rows twice.
