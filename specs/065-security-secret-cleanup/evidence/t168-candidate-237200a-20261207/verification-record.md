# T168 candidate 237200aa review verification record

- Candidate commit/tree: `237200aa3f4e05c346e8cb3f4be27aaff600b07a` / `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6`.
- Canonical capture: `8910af3d-9b5a-425b-8361-8f276f6748b6`.
- Reviewer: Antigravity (Independent Security Reviewer); review date `2026-12-07`.
- Disposition: **Pending — not approved for integration or release**. T168 remains open.
- Review tally: 348 rows; 182 `Accepted with limitations`, 166 `Unresolved`, no blank reviewer cells.
- Archived packet: `review-packet/`; the packet verifier passes with 3,876 hash-listed files. Packet `SHA256SUMS.txt` SHA-256: `1c020939be624755a5d25ac860c330706d08b2788770158bc38d51fb8a2867e4`.
- Archived reviewer return: `reviewer-response/`. Its three returned artifact hashes match the reviewer’s final SHA256SUMS file; the completed CSV has 348 rows and all 31 packet-owned columns match the blank template.

## Navigation verifier correction

The reviewer summary reported that two navigation checks exited `1`: `reviewer-navigation/report-name-candidates-237200a-20261207/verify-report-name-candidates.py` and `reviewer-navigation/source-reference-candidates-237200a-20261207/build-source-reference-candidates.py`. Independent reruns confirmed both errors. Their manifests referenced an earlier reviewer-template digest (`528daa…`), while the sealed packet binds the current template digest (`ff3970…`). The disposition's statement that those original checks exited `0` is inaccurate.

A separate author-generated rebuild is preserved in `navigation-regeneration-correction-20261207/`. Against the current exact packet it regenerated the 54 report-name and 48 source-reference rows byte-for-byte, refreshed template-bound metadata, and verified all referenced report hashes. Both rebuilt aid verifiers and the bundle verifier pass; the source queue has 165 rows. This remains navigation-only evidence and makes no row dispositions or security coverage claims. The original reviewer packet and response are unchanged. Reviewer correction and row-level reassessment are still requested.

Other retained limits include ordinary `am kill` leaving the synthetic clipboard marker past 30 seconds, force-stop cleanup `Unverified`, production signing/R8, hosted integration, live HID, iOS/OEM breadth, and byte-level/native/database/WAL/physical-media erasure not established.

### Vault host evidence follow-up — candidate 237200aa

Three supplemental exact-source host suites pass 9/9 and are bundled at `vault-draft-owner-followup-20261207/`. The bundle's verifier binds all sources and reports to candidate 237200aa. It requests narrow review of draft field ownership, conditional submit handoff and edit-copy cleanup; the reviewer response remains unchanged. Compose/lifecycle/runtime/heap and release behavior are not covered.
