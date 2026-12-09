# Candidate 43aa3a9 heap audit supplement

This is a supplemental heap observation bound to candidate `43aa3a965b52057f4b89d10d092785c314a3c180` / tree `285b69ea6f8b88d1d412057e5ca4cb12207ce085`. It is separate from the canonical coverage capture and does not change reviewer dispositions.

## Capture and analysis

Five synthetic ownership cohorts were captured on the physical Xiaomi Mi A2 (Android 10 / API 29) and Android Test ATD (Android 15 / API 35): mnemonic derivation/activity disposal, passkey identity, vault note detail, vault password/card payload, and vault ViewModel deletion. Each focused `heapAudit` instrumentation invocation passed one test with no recorded cleanup error. The 40 HPROFs were inspected with the candidate-bound `tools/security/HeapMarkerInspector.java` using Shark 2.14.

`heap-results.csv` contains only aggregate counts, checkpoint names, file hashes, and device/cohort labels. `restricted-artifact-manifest.json` lists the hashes and sizes of the raw HPROFs and supporting files stored under `D:\temp\SEC065-heap-candidate-43aa3a9-20261209`. Synthetic marker dictionaries and raw analysis paths stay in that restricted directory. The preserved heapAudit APKs are also stored there and hash-bound.

The analysis found rooted positive controls in all 40 dumps and rooted expected target markers at all 10 active checkpoints. Target marker rooted-match totals were zero in every disposal, deletion, and terminal checkpoint. Unrooted target matches occur in 22/40 checkpoint dumps, including 18/18 disposal, deletion, and terminal dumps; these matches may have unknown origin. This supports only the narrow observation that the inspector did not find a traversed strong root to the expected marker at those checkpoints.

## Limits

These synthetic, debug `heapAudit` captures do not prove byte-level zeroization, object absence, ART/native/provider/OS erasure, process-death behavior, SQLite/WAL or physical-media erasure, production R8 optimization, production signing, hosted integration, or release readiness. The target-rooted count is an inspector result, not a guarantee that secret bytes were overwritten or cannot be recovered. No reviewer disposition is supplied here.

## Verification

From this directory run `python -B build-heap-evidence.py` only to regenerate the sanitized index from the retained restricted artifacts. Run `python -B verify-heap.py` to verify the sealed index, external artifact hashes, exact candidate bindings, marker non-disclosure, and restricted ACLs. The ACL verifier requires Windows PowerShell and access to the restricted D: folder.
