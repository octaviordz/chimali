# T168 assertion response-buffer cleanup supplement

**Candidate commit:** `001b16ede1bf031ec7cca9582d42c99a6b5498c8`  
**Candidate tree:** `50a6aeec2ba16c0267a7da4f311e927dceae4782`  
**Branch:** `codex/sec065-t168-crypto-api-contracts`  
**Capture date:** 2026-12-09  
**Status:** Focused evidence for independent reassessment; T168 remains open.

## Purpose

This supplement supports reassessment of `U-FIDO-ASSERTION-OBJECT-001` for the exact candidate above. It does not replace the candidate's full security review, carry forward the `fa7073bc` review disposition, or change the overall Pending disposition.

The isolated `heapAudit` test `LeakCanaryMnemonicOwnerTest.assertionObjectClearMemoryErasesSyntheticResponseByteOwners` uses only synthetic 37-byte authenticator-data and 64-byte signature arrays. It retains them through an `AssertionObject`, captures baseline/active/terminal checkpoints, calls `AssertionObject.clearMemory()`, asserts both arrays contain only zero bytes, and removes the test's remaining strong references before terminal capture.

## Results

The test passed 1/1 on both the physical Xiaomi Mi A2 (Android API 29) and Android Test ATD emulator (API 35). The positive-control marker was detected as strongly reachable in all six HPROFs. Both synthetic byte-array markers were strongly reachable in each active heap and had zero hits and zero strongly rooted hits in each terminal heap.

| Device | Baseline auth/signature rooted | Active auth/signature rooted | Terminal auth/signature hits/rooted | Positive control rooted, all stages |
| --- | ---: | ---: | ---: | ---: |
| Mi A2 physical, API 29 | 0 / 0 | 1 / 1 each | 0 / 0 each | 2 |
| Android Test ATD emulator, API 35 | 0 / 0 | 1 / 1 each | 0 / 0 each | 2 |

The counts support only the claim that these exact synthetic marker arrays were strongly reachable during the active test and were not found in the enumerated managed-heap objects at terminal. The direct zero-byte assertions establish the test's observed `clearMemory()` behavior for these arrays. They do not prove complete heap visibility or secure erasure from native/provider/OS memory, production R8 output, process death, or other assertion owners.

## Provenance

The captures used the exact candidate's `heapAudit` target and instrumentation APKs. Their SHA-256 digests, together with the test source, collector, inspector, capture summaries, transcript hashes, HPROF hashes and sanitized analysis hashes, are recorded in `capture-manifest.json` and `SHA256SUMS.txt`.

Raw HPROFs, marker dictionaries and full instrumentation logs remain outside Git in the restricted directory `D:\temp\SEC065-heap-t168-001b16e-20261209`. Its ACL inheritance is disabled and it grants Full Control only to the current operator and `NT AUTHORITY\SYSTEM`. The reviewer can use that restricted directory to independently inspect the raw dumps. Only sanitized analysis output is included here; marker values are not reproduced.

## Reviewer action requested

Please reassess `U-FIDO-ASSERTION-OBJECT-001` against candidate `001b16ede1bf031ec7cca9582d42c99a6b5498c8`, verify the exact run artifacts and raw HPROFs if available, and record a row-specific disposition with limits. In particular, keep unrooted heap data, complete ART visibility, native/provider copies, production R8/signing and broader assertion lifecycle behavior unresolved unless separately evidenced.

`U-PREF-PROTO-SEED-001` is a separate code-quality/schema-consistency change in this candidate. The new `verifyUserPreferencesProtoSchema` task is wired into `:core:common:check`; `schema-guard.md` records its positive and negative validation. Please assess only whether this guard prevents schema/model drift as described. It does not resolve the separate data-protection or migration concerns attached to the preference row.

## Files

- `capture-manifest.json` — candidate, source/tool/APK fingerprints, run IDs, raw HPROF metadata and restricted path.
- `schema-guard.md` — bounded implementation and validation record for the preference schema consistency guard.
- `heap-results.csv` — sanitized per-device, per-stage marker counts and HPROF digests.
- `api29-*.analysis.txt`, `api35-*.analysis.txt` — sanitized inspector output; no marker values.
- `api29-*-capture-summary.json`, `api35-*-capture-summary.json` — instrumentation pass and checkpoint summaries.
- `verify.py` — verifies candidate/tree/source binding, packet hashes, run results, and raw HPROF/marker hashes when supplied the restricted directory.
- `SHA256SUMS.txt` — hashes of all supplement files except itself.
