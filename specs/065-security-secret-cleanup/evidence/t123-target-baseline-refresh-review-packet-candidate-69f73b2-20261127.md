# T123 target-baseline refresh review — final candidate `69f73b2`

**Review status:** Pending owner review and trusted-index promotion.  
**Candidate:** `69f73b2e4f4b65f6f53f61f948cc3585588fa85e` / tree `6a28c41d99581b7d54fb8af2eae30d193f449793`.  
**Candidate run:** `20785eb3-793b-419d-93ec-a8b9f065fda4`.  
**Target refresh run:** `487e6f6b-3c69-41e6-bbe1-ec8af37139eb`.

This packet supersedes the candidate-specific context in `t123-target-baseline-refresh-review-packet-20261127.md`, which refers to an earlier candidate run. The target refresh run itself is unchanged. Its eligibility must be decided against its exact target commit/tree and sealed artifacts; this packet does not promote it or assert a candidate regression result.

## Bound identities

| Item | Final candidate | Target refresh |
|---|---|---|
| Source revision | `69f73b2e4f4b65f6f53f61f948cc3585588fa85e` | `f1fd56baf8641cea99edc7fafa8725fdda21044c` |
| Source tree | `6a28c41d99581b7d54fb8af2eae30d193f449793` | `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487` |
| Run | `20785eb3-793b-419d-93ec-a8b9f065fda4` | `487e6f6b-3c69-41e6-bbe1-ec8af37139eb` |
| Capture bundle | `D:\temp\sec065-t123-final-cleanup\20785eb3-793b-419d-93ec-a8b9f065fda4` | `D:\temp\sec065-t123-current-main-e3712eb\target\487e6f6b-3c69-41e6-bbe1-ec8af37139eb` |
| Manifest digest | `88bba186bdefc4700dd1c6b145302fd2fc8e22fba3401c70cc4a3676459d2485` | `ab7ab86df2806b2cac825321279f7b23ef192eeafdf6c1b1c6e5423e12d495b4` |
| Measurement fingerprint | `9846fc0358187e37cb6e559e0a6cf1d37efd78609569ebece1f72ebba3ea4b15` | `9846fc0358187e37cb6e559e0a6cf1d37efd78609569ebece1f72ebba3ea4b15` |

Both runs used JDK 21.0.10, Gradle 9.6.0, AGP 9.4.1, Kotlin 2.3.21, JaCoCo 0.8.15, harness commit `e3712ebbc3a539a0fbafbfc8d1950e15f6588c17`, and API 35 x86_64 emulator `emulator-5554`. The candidate collection completed; its tests and all module floors passed. Its sealed manifest records candidate commit/tree, target, toolchain, device, workload, and artifact set.

## Candidate outcome and comparison limit

The candidate verifier output is at `D:\temp\sec065-t123-final-cleanup\assessment-69f-accepted-baseline\decision.md`. Collection, tests, and floors passed. The overall result is **Fail / incomplete** because the currently accepted baseline is incompatible with the trusted harness and workload policy. The verifier reports stale measurement and harness digests, absent required `production_module_paths` and host task inventory, and policy mismatches. It therefore does not establish a valid regression comparison. It also reports candidate regressions against that incompatible baseline; those figures must not be treated as a valid regression finding or acceptance.

The eligible target refresh was captured from the exact currently indexed target commit/tree. Its verifier decision is at `D:\temp\sec065-t123-current-main-e3712eb\verify-target-487-current\decision.md`; it reports **Target Refresh Eligibility: Eligible**, with collection, tests and floors passed. Hosted integration remains **Unverified** under the existing waiver. Eligibility is not promotion; the trusted baseline index remains unchanged pending the authorized review/promotion flow.

## Artifact digests

Candidate manifest SHA-256: `88BBA186BDEFC4700DD1C6B145302FD2FC8E22FBA3401C70CC4A3676459D2485`.  
Candidate inventory SHA-256: `95FA95D75100679BB822368C7E91B76E2FF84F100243D45DD0BF685149B15FAB`.  
Candidate counters SHA-256: `D1B3128C26B13A65D67686D0D91C7E57B54DA4EA93D7194EBBDF30A30A48450E`.  
Target manifest SHA-256: `AB7AB86DF2806B2CAC825321279F7B23EF192EEAFDF6C1B1C6E5423E12D495B4`.

## Reviewer action requested

Inspect the target run manifest, counters, inventory, exact source commit/tree, and verifier output under the target bundle path. Decide whether this same-tree refresh is acceptable for the indexed target. If accepted, the repository owner with GitHub administrator access must use the trusted `review-target-baseline-refresh.ps1` flow to promote it. Then rerun candidate verification against the updated accepted index. Do not claim T123 complete until that exact candidate verification yields a valid regression result and all applicable gates are dispositioned; hosted integration remains Unverified under the existing waiver.

### Reviewer record

- Reviewer / role: Pending
- Disposition: Pending
- Rationale and accepted limits: Pending
- Review date: Pending
