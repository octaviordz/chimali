# T168 d441 candidate heap-audit supplement

## Candidate and capture

This exact-candidate supplement covers five synthetic `heapAudit` owners on physical Xiaomi Mi A2 / Android 10 API 29 and Android Test Orchestrator / Android 15 API 35. The frozen candidate is `d44183459dc63d8c4cd18a3cccf344f592f0bcea` (tree `0b677241f27a84057192422cd27ea73495840807`). Ten instrumentation runs passed 1/1 with zero capture cleanup errors and produced 40 checkpoint HPROFs. The `heapAudit` target/test APK hashes, captured test and analyzer source bindings, Shark/JDK identity, raw HPROF hashes, marker dictionary hashes, device/run metadata and sanitized counts are recorded in `heap-evidence-manifest.json`.

The five cohorts are mnemonic disposal, passkey disposal, VaultViewModel deletion, vault-detail disposal and vault-payload disposal. An older `vaultRepositoryDelete...` selector returned `OK (0 tests)` on this candidate; it produced no checkpoints or marker dictionary and is explicitly excluded in `excluded-attempts/`. The retained VaultViewModel deletion cohort uses the method that exists in the frozen candidate.

## Results

| Cohort | API 29 active | API 35 active | After disposal/deletion | Terminal |
| --- | --- | --- | --- | --- |
| Mnemonic | 3/4 marker types rooted (3 matches) | 3/4 (3 matches) | 12 matches / 0 rooted, each device | 10 / 0 rooted, each device |
| Passkey | 5/5 types (8 matches) | 5/5 (8 matches) | No separate disposal checkpoint | API 29: 33 / 0 rooted; API 35: 31 / 0 rooted |
| VaultViewModel deletion | 3/3 types (3 matches) | 3/3 (3 matches) | 24 matches / 0 rooted, each device | 24 / 0 rooted, each device |
| Vault detail | 7/7 types (7 matches) | 7/7 (7 matches) | 21 matches / 0 rooted, each device | 21 / 0 rooted, each device |
| Vault payload | 21/21 types (21 matches) | 21/21 (21 matches) | 126 matches / 0 rooted, each device | 126 / 0 rooted, each device |

The positive-control marker remained strongly rooted in all 40 dumps. Across disposal/deletion and terminal checkpoints, target markers had zero matches reachable from the inspector’s enumerated strong roots. The terminal dumps nevertheless contain unrooted target-marker matches; their origin is unknown. No “zero matches” or byte-erasure claim is made.

Raw HPROFs, marker dictionaries and compiled analyzer class remain outside Git at `D:\temp\SEC065-heap-candidate-d441834-20261208-raw`. The directory has inheritance disabled and grants Full Control only to the local operator and `NT AUTHORITY\SYSTEM`. The packet contains sanitized analysis reports, run transcripts/summaries, raw-file digests and an ACL receipt, but no HPROFs or marker dictionaries. APK binaries are also not retained. Run `verify-heap-runtime.py` from the repository root to verify the candidate/source bindings, local APK hashes, restricted raw artifacts and summaries.

## Limits

These are synthetic values in the isolated, debuggable `heapAudit` variant. API 29 is one physical handset and API 35 is one emulator. The inspector reads managed Java heap dumps, enumerates GC-root reachability through instance fields, object arrays and static fields, and excludes `java.lang.ref.Reference.referent` edges. The results do not prove byte-level zeroization, absence from unrooted heap memory, complete ART/native visibility, provider/OS cleanup, process-death cleanup, WAL/storage/physical-media erasure, production R8/signing, or handling of real user secrets. These results request candidate-specific reviewer reassessment and do not close T168 or approve integration/release.
