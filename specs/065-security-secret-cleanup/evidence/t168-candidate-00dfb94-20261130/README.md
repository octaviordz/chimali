# T168 Candidate 00df Historical Gap Cross-reference

- **Date:** 2026-11-30
- **Candidate:** `00dfb94b8cbf41214b93302b99f5924e2cc34a38` / tree `1ff8840a2709104eae2eb42a68e91d25304881c3`
**Purpose:** Bind the 347 unresolved historical owner/outcome rows to exact candidate source blobs and cross-reference recorded test-evidence names to the T161 candidate test reports. This is an execution cross-reference, not an independent owner/outcome review.

## Method and results

`reconcile-t121-gap-report-links.ps1` reads the 347 still-open usage rows from the reviewed e703 T121 gap map and their recorded `evidence_ids` from the e703 candidate inventory. It verifies each input against its pinned manifest, checks every usage path and inventory hash, then computes SHA-256 directly from each path's raw Git blob in candidate `00dfb94`; this avoids Windows working-tree line-ending conversion. All **347/347** paths and content hashes match. The row-level crosswalk also carries the prior inventory's source set, platform, disposition, ownership, boundary, requirement, lifecycle, persistence, logging and evidence-reference fields so the reviewer can assess their candidate applicability. This establishes unchanged source bytes for these rows; it does not carry forward an owner disposition.

The script verifies all 200 entries in the T161 full-host bundle `SHA256SUMS.txt` (manifest SHA-256 `c2efef2804f0f54fbfab4eea9f0bc22368e6546adcbb6bc59bcd7d5dc8030e26`). The candidate host capture contains **198 passing suites / 1,504 tests**, with no failed, errored, or skipped cases. The 347 usage references link by exact suite simple-name tokens to **70 usages, 87 usage/suite links, 56 unique suites, and 651 unique reported test cases**. The one separate API 29 diagnostic-release instrumentation XML is manifest-verified but is not counted as a host suite or as proof of broad owner assertions.

The carried inventory metadata is from the previously reviewed e703 inventory. The separate candidate-tree crosswalk at `../candidate-00dfb94-t121-source-equivalence-20261129/` reports 731/732 unchanged inventory paths; `gradle/libs.versions.toml` is the sole byte difference (AGP 9.4.1 to 9.5.1). The inventory file included in candidate 00dfb94 itself identifies the earlier e4 revision. Therefore, the fields in this handoff are review context that must be checked for applicability against the candidate source; they are not 00df owner dispositions.

The row-level file `t168-candidate-00df-gap-report-crosswalk.csv` preserves candidate paths, raw Git-blob hashes, linked suite and test method names, exact test-source paths and Git-blob hashes, report paths and report digests. **All 56/56 linked suites resolve to 56 candidate test-source files.** The historical rows include 67 test-source usages and 280 non-test-source usages across the recorded source sets. Method names and source links are navigational pointers only; reviewer assessment of the test source assertions is still required. Unlinked rows remain represented with zero links; this is not evidence that they lack tests. Evidence-ID name matching establishes only that a referenced test suite ran. It does not prove the test asserted the required ownership behavior, establish production runtime coverage, or close any historical gap.

The independent reviewer handoff is `independent-review-packet.md`, with the separate 347-row response template `t168-independent-review-response-template.csv`. Both remain pending reviewer completion.

## Open items

- All 347 owner/outcome dispositions remain **Pending** for independent review. No reviewer judgment is inferred from this report mapping.
- Production signing/R8 behavior, live Bluetooth HID ceremony, untested OEM/runtime destinations, and heap evidence remain limited or absent as documented by `t161-claim-map-candidate-00dfb94-20261129.md`. The candidate's single API 29 diagnostic-release Logcat privacy case does not establish those claims.
- T168 remains open until an independent reviewer assesses the row-level assertions and runtime/heap applicability, records accepted limitations, and identifies any rows that remain unresolved.

## Reproduction

Run from the Chimali repository root:

```powershell
./specs/065-security-secret-cleanup/evidence/t168-candidate-00dfb94-20261130/reconcile-t121-gap-report-links.ps1
```

The script fails closed if HEAD/tree, the historical row set, source hashes, report bundle digests, suite count, or test total differ from the recorded candidate.
