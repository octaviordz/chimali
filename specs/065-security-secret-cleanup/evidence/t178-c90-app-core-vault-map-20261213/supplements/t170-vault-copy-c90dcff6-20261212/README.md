# T170 vault copy lifecycle evidence — candidate c90dcff6

Candidate: `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`  
Tree: `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`  
Test: `VaultListScreenTest#passwordDetailMarksAndAttemptsForegroundCleanupAfterThirtySeconds`  
Source: `feature/vault/src/androidTest/java/com/chimali/feature/vault/ui/VaultListScreenTest.kt` (SHA-256 `1077b9719c730925f7315d2abd785ca673bead6062b6395832a285342b372506`).

## Results

| Device | Test report | Publication observation | Scheduled cleanup | Independent post-run observer |
| --- | --- | --- | --- | --- |
| Physical Xiaomi Mi A2, API 29 | 1 passed, 0 failed/errors/skipped; 32.132 s | `MetadataConfirmed`; ownership token matched; `EXTRA_IS_SENSITIVE` key present and true | `ClearRequestSubmitted` about 30,015 ms after publication; the test asserted its synthetic marker absent | Separate focused metadata-only observer classified the expected token as `absent`; device awake/unlocked; observer did not request clearing |
| Android Test ATD, API 35, clipboard sharing visually On | 1 passed, 0 failed/errors/skipped; 31.161 s | Service returned `MetadataConfirmed`, but at the app-side observation the expected token did not match and the sensitivity key was absent/false | `SkippedReplaced` about 30,003 ms after publication; no clear request was submitted | Separate focused metadata-only observer classified the expected token as `replaced`; it did not request clearing |

API 35 demonstrates the replacement-safe path: when ownership cannot be confirmed, the app skipped clearing. This does not show that clipboard sharing caused replacement; host synchronization is a possible confounder, not an established cause. It also does not establish that the API 35 current clip retained sensitive metadata.

The XMLs are Gradle connected-instrumentation reports from the exact c90 checkout. The publication/cleanup records were captured separately with `am instrument`; the random correlation token was used only in memory to run the separate observer and is not retained here. No clipboard text or token is present in this package. APK hashes used for the direct runs: vault test APK `464403cf6c24b817b1473504b5dd7e5a6d078ef13c140d490b303f80e54082ea`; observer test APK `35af52d497fe833194ed7257850cee03b3479a6dcff926432fa21682f770506`; observer source SHA-256 `bd6b9ea3a4aa82ff4a27b853d568cc788231d9d27ce054890834e423af230000`.

## Scope and remaining gaps

This is supplemental focused evidence, not part of the canonical coverage capture or a production build. It uses synthetic clipboard data and test-only/debuggable APKs. It does not verify process death, force-stop, OS clipboard history, production signing/R8 behavior, OEM-wide behavior, or native/provider/IME/renderer/storage erasure. The successful sharing-on API 35 result is a test of a replacement outcome, not a successful owned-clip cleanup cohort. T170’s evidence gap is narrowed; its candidate-specific independent disposition remains pending and T168 stays open.

Run `python verify.py` from this directory to check candidate identity, source hash, report result counts, and the local SHA-256 manifest.
