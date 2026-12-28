# T172 exact-candidate vault heap supplement — c90dcff6

Candidate: `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`  
Tree: `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`  
Variant: `heapAudit` (debuggable, unshrunk, test-only)  
Capture method: `tools/security/run-heap-capture.ps1`; Shark 2.14 and `HeapMarkerInspector.java`.

## Cohorts

Four exact-candidate instrumented runs passed 1/1 each and captured 16 HPROFs: vault detail disposal and direct `VaultViewModel` item deletion on the physical Xiaomi Mi A2/API 29 and Android Test ATD/API 35 emulator. Each run captured baseline, active ownership, cleanup/deletion, and terminal checkpoints with a synthetic positive control.

| Cohort | Device | Baseline target roots | Active target roots | After cleanup/deletion | Positive control |
| --- | --- | ---: | ---: | ---: | --- |
| Detail disposal | Mi A2/API 29 | 0 | 7 | disposed/terminal: 0 rooted; 21 unrooted target matches each | 2 rooted at each checkpoint |
| VaultViewModel deletion | Mi A2/API 29 | 0 | 3 | deleted/terminal: 0 rooted; 1 unrooted target match | 2 rooted at each checkpoint |
| Detail disposal | API 35 ATD | 0 | 7 | disposed/terminal: 0 rooted; 21 unrooted target matches each | 2 rooted at each checkpoint |
| VaultViewModel deletion | API 35 ATD | 0 | 3 | deleted/terminal: 0 rooted; 24 unrooted target matches each | 2 rooted at each checkpoint |

The API 29 deletion baseline contains 9 unrooted target matches; API 35 deletion baseline also contains 9 unrooted matches. Their origin is unknown. “Zero rooted” means the analyzer found no strong Java GC-root path in those HPROFs; it does not mean the bytes were erased. The inspector excludes `java.lang.ref.Reference.referent` from strong reachability.

## Scope and limits

The detail cohort exercises a host-owned `ViewModelStore` and synthetic note payload, not a complete user-facing vault ceremony. The deletion cohort exercises `VaultViewModel` and synthetic repository data, not UI deletion orchestration. These test-only builds do not establish byte-level zeroization or erasure from native/provider/OS/Compose/IME, SQLite/WAL/media, process death, production R8/signing, iOS, other OEMs or physical storage. No owner-row disposition was changed: all ten T172 usage rows remain `Unresolved` pending independent review. This supplement is not canonical coverage capture or release acceptance; T168 remains `Pending`.

One excluded setup attempt (`c90api29vaultdetail20261212`) did not find the heapAudit test package because it had not yet been installed. It captured zero checkpoints and is preserved as a harness setup failure, not an app test failure. The corrected capture installed both isolated test APKs and completed.

## Restricted evidence

Raw HPROFs, synthetic marker dictionaries, full root-path analyses, tested APK copies and analyzer dependencies are outside Git at `D:\temp\SEC065-heap-t172-c90dcff6-20261212`, with inheritance disabled and access limited to the current operator account and SYSTEM. The repository contains only sanitized counts, digests, and the verifier. See `heap-evidence-manifest.json` and the local `SHA256SUMS.txt`.

Verify sanitized evidence and the restricted capture binding:

```powershell
python -B specs/065-security-secret-cleanup/evidence/t172-vault-ownership-candidate-c90dcff6-20261212/verify.py --verify --raw-dir "D:/temp/SEC065-heap-t172-c90dcff6-20261212"
```
