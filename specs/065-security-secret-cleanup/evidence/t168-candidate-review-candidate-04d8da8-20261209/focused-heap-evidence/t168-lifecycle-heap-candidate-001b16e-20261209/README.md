# T168 lifecycle heap supplement

**Candidate source commit:** `001b16ede1bf031ec7cca9582d42c99a6b5498c8`  
**Candidate source tree:** `50a6aeec2ba16c0267a7da4f311e927dceae4782`  
**Capture date:** 2026-12-09  
**Status:** Candidate-bound supplemental evidence for independent reassessment; T168 remains open.

## Scope

The five existing `LeakCanaryMnemonicOwnerTest` lifecycle cohorts that appeared as skipped in the standard candidate instrumentation capture were run directly in the isolated `heapAudit` variant. Each test passed 1/1 on the physical Xiaomi Mi A2 (API 29) and Android Test ATD emulator (API 35). The ten runs produced 40 baseline, active, derivation, disposal/deletion and terminal HPROFs, as applicable.

The cohorts cover synthetic mnemonic import/reveal/provider teardown, passkey credential identity owner disposal, vault detail disposal, vault payload disposal, and vault list-item deletion. The tests use synthetic markers and include direct cleanup assertions. The candidate test source and APKs are fingerprinted in `capture-manifest.json`.

## Findings

- The positive control had strongly rooted matches in every HPROF, confirming detection of the known rooted test object in these captures. This is not proof of complete heap visibility.
- In every cohort, the active application owners were strongly reachable for the synthetic markers associated with those owners. The mnemonic cohort's imported phrase marker and cached key owners had active rooted matches; its temporary derivation marker did not have a rooted match at the derivation checkpoint.
- At the disposal/deletion and terminal checkpoints, the inspector found zero strongly rooted matches for the synthetic markers in all five cohorts on both devices.
- Unrooted marker matches remain in disposal/deletion and terminal dumps. The vault deletion markers also had unrooted matches in both baseline dumps, before the synthetic item owner was created. The origin of these unrooted objects is unknown, so these observations do not establish that retained production owners are present or absent.

| Cohort | Active marker entries with strong matches (API 29 / API 35) | Disposal/deletion strong matches | Terminal unrooted marker hits (API 29 / API 35) |
| --- | ---: | ---: | ---: |
| Mnemonic import/reveal/provider | 3/4 / 3/4 | 0 | 10 / 2 |
| Passkey identity owner | 5/5 / 5/5 | N/A | 33 / 31 |
| Vault detail | 7/7 / 7/7 | 0 | 21 / 21 |
| Vault password/card payload | 21/21 / 21/21 | 0 | 126 / 126 |
| Vault listed-item deletion | 3/3 / 3/3 | 0 | 24 / 17; baseline already had 9 / 9 |

The claim is limited to marker search and strong reachability over the managed-heap edges enumerated by the inspector. It does not prove byte erasure, complete ART visibility, native/provider/OS buffer erasure, WAL/media erasure, production R8/signing, process-death behavior, or other owner paths.

## Reviewer request

Please reassess the lifecycle evidence for the exact source commit/tree above and independently determine which mapped rows, if any, it supports. `heap-evidence-row-map.csv` is only a navigation aid; it assigns no reviewer disposition. Preserve all stated limits, especially the unrooted matches and the limited synthetic `heapAudit` scope.

This packet supplements the separate `t168-assertion-heap-candidate-001b16e-20261209` evidence. It does not transfer dispositions from `fa7073bc`, does not complete the full 348-row review, and does not change T168's Pending status.

## Files and raw artifact handling

- `capture-manifest.json` binds candidate source, APKs, test methods, run summaries, marker dictionaries, all HPROFs and analysis output hashes.
- `heap-cohort-summary.csv` and `heap-results.csv` provide sanitized per-cohort and per-marker counts; marker contents are omitted.
- `heap-evidence-row-map.csv` maps potential review rows to exact candidate sources and run IDs for navigation only.
- `*_analysis.txt`, `*_capture-summary.json`, and `*_instrumentation.txt` are sanitized/metadata-only artifacts.
- `SHA256SUMS.txt` hashes all packet files except itself. `verify.py` checks packet and candidate/source bindings plus the restricted raw files.

Raw HPROFs, marker dictionaries and collector console logs remain outside Git in `D:\temp\SEC065-heap-t168-001b16e-20261209`. ACL inheritance is disabled and access is limited to the current operator and `NT AUTHORITY\SYSTEM`. No raw heap dumps or marker values are included in this packet.
