# T168 candidate 2456a225 heap evidence: API 29 and API 35

**Candidate:** `2456a2254ef597ccd63e5e34af9626a04c869720`
**Tree:** `a546944d4dbb5a92c428271ab05e4ab98bbc108f`
**Capture date:** 2026-12-06
**Disposition:** Candidate-bound synthetic heap supplement for independent review. T168 remains open.

## Scope and provenance

Ten `heapAudit` instrumentation runs completed: five synthetic cohorts on the physical Xiaomi Mi A2/API 29 and the same five on the Android Test Orchestrator API 35 ATD. Each run passed one instrumentation test and recorded no collector cleanup errors. The runs produced 40 checkpoint HPROFs. HPROFs and marker dictionaries remain outside Git at `D:\temp\SEC065-heap-candidate-2456a225-20261206` under an inheritance-protected ACL limited to the operator and SYSTEM; only sanitized analyzer outputs are included in this packet.

The manifest binds the candidate, heapAudit target/test APKs, exact test source and collector, analyzer source/class, Shark 2.14, device identities, marker dictionary hashes, raw HPROF names/hashes/sizes, and sanitized analysis report hashes. The analyzer searches exact synthetic markers in `String`, `char[]` and `byte[]`, then follows strong reachability from HPROF GC roots through instance fields, object arrays, and static fields. It excludes `java.lang.ref.Reference.referent`. Analysis output contains marker indexes/counts and object ownership paths, not marker values.

## Results

Each cell is `synthetic marker hits / hits reachable from enumerated strong roots`.

| Device | Cohort | Active | Disposed/deleted | Terminal | Baseline |
|---|---|---:|---:|---:|---:|
| API 29 Mi A2 | mnemonic | 5 / 3 | 4 / 0 | 2 / 0 | 0 / 0 |
| API 29 Mi A2 | passkey | 39 / 8 | — | 33 / 0 | 0 / 0 |
| API 29 Mi A2 | vaultdelete | 16 / 3 | 15 / 0 | 15 / 0 | 9 / 0 |
| API 29 Mi A2 | vaultdetail | 28 / 7 | 21 / 0 | 21 / 0 | 0 / 0 |
| API 29 Mi A2 | vaultpayload | 147 / 21 | 126 / 0 | 126 / 0 | 0 / 0 |
| API 35 Android ATD built for x86_64 | mnemonic | 13 / 3 | 12 / 0 | 10 / 0 | 0 / 0 |
| API 35 Android ATD built for x86_64 | passkey | 37 / 8 | — | 31 / 0 | 0 / 0 |
| API 35 Android ATD built for x86_64 | vaultdelete | 25 / 3 | 24 / 0 | 24 / 0 | 9 / 0 |
| API 35 Android ATD built for x86_64 | vaultdetail | 28 / 7 | 21 / 0 | 21 / 0 | 0 / 0 |
| API 35 Android ATD built for x86_64 | vaultpayload | 147 / 21 | 126 / 0 | 126 / 0 | 0 / 0 |

All 40 dumps retained a rooted positive control (2–3 matches), confirming the analyzer detects the known root. Each cohort had its expected synthetic values rooted while active. At disposed/deleted and terminal checkpoints, there were no synthetic target matches reachable from enumerated strong roots. Unrooted marker hits remain in post-disposal/terminal dumps, and their origin is unknown. Vault deletion baseline dumps also retain unrooted marker hits. These findings do not establish physical memory erasure.

## Limits and review

- Synthetic-only values in the isolated, debuggable `heapAudit` variant; no real credentials or vault contents were used.
- Two test environments and five explicit owners; not a resolution of the 348-row security review.
- Zero rooted matches do not prove byte zeroization, absence from unrooted managed heap, native/provider/OS cleanup, production R8/signing behavior, process-death cleanup, or database/physical-media erasure.
- The separate reviewer response template remains blank. This supplement does not transfer older-candidate dispositions or change any reviewer-owned field.


The restricted raw directory also contains `audit-package-cleanup.json`, a sanitized receipt showing all four heap/clipboard audit package IDs absent and stopped on both devices after testing. Its digest is bound in `heap-evidence-manifest.json`.

## Files

- `heap-evidence-manifest.json` — provenance, capture, raw restricted artifact, and sanitized report hashes/counts.
- `*.heap-analysis.txt` — sanitized per-checkpoint analyzer output with no synthetic marker values.
- `SHA256SUMS.txt` — packet-level hashes; excludes itself.
