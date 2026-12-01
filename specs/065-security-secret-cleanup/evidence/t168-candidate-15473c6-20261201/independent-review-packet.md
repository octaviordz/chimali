# T168 Candidate Review Packet — `15473c6`

**Review status:** Ready for independent candidate review. This packet does not record a disposition and does not close T168.

## Exact candidate

- Commit: `15473c612ff89c472805f945170854afad6d0bc3`
- Git tree: `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`
- Branch at capture: `lab/or/chimali`
- The candidate checkout was clean before capture. The evidence files in this packet were added after capture and are not part of the candidate source tree.
- The prior candidate `0fef38a219f01d17fe438899b45caf523c5b033f` remains separately reviewed as **Do not approve**. Do not edit or replace its review records.

## Candidate-bound coverage evidence

Candidate capture run `823b341b-2232-45b5-bf16-5160fe9d5459` is retained in [`candidate-run/`](candidate-run/). Its bundle digest is `66ae2542f3ed8d10925c116628aac5ee333e0bfec1239be84710cd6a9ae6d9ca`; the capture manifest digest recorded by the verifier is `5259029a69c14a9f4caa154c8579ff527032fa0dfa767fdb7b748cfba3840188`.

- Collection: **Complete**; 301 suites; 1,915 tests passed, 0 failed, 0 errors, 4 skipped in non-required suites.
- Floors: **Passed**.
- Canonical comparison to the accepted transformed-target baseline: **Compatible; regression Passed**.
- Comparison result: **Passed**, comparison-only. Promotion is **not eligible**, publication is **Pending**, integration is **Unverified**, and the verifier's overall integration result is false.
- Repository aggregate: instructions 106,672 covered / 49,796 missed (68.175%); branches 6,316 covered / 3,681 missed.
- The target is protected main `f1fd56baf8641cea99edc7fafa8725fdda21044c` / tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`, measured through the explicitly reviewed AGP 9.5.1 transformed target. The accepted target run is `5826020c-430c-4dc2-82cd-3bee8014a5ae`; its published transformed-target provenance and acceptance records are retained in [`../t162-retained-candidate-54e341fc-20261201/`](../t162-retained-candidate-54e341fc-20261201/).
- The candidate capture used the pinned trusted harness commit `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / tree `324b3a72d6701e425d8b827b458e393de64abfd4`, on Android API 35 x86_64 ATD emulator `emulator-5554`. Toolchain: Java 21.0.10, Gradle 9.6.0, AGP 9.5.1, Kotlin 2.3.21, JaCoCo 0.8.15. Trusted harness script and policy hashes are recorded in [`coverage-tooling-sha256.txt`](coverage-tooling-sha256.txt).
- The capture runner reported after the successful Gradle run that it could not remove its temporary Android test-filter file because `run-as` no longer found `com.chimali.fido2.test`. This did not invalidate collection or tests; removal of that temporary file was not independently verified.

The exact accepted baseline index, target manifest, target inventory/counters, baseline-resolution binding, verifier decision and candidate capture are included here. The packet-level `SHA256SUMS.txt` covers all packet files except itself.

## Review worklist

Use [`t168-independent-review-response-template.csv`](t168-independent-review-response-template.csv) to record a fresh, independent disposition for all **347 rows**. It is regenerated against the exact candidate commit: 7 source blobs changed, 339 are unchanged, and 1 inventoried source path is absent. The absent path is `feature/fido2/src/macrobenchmark/kotlin/com/chimali/fido2/performance/CredentialListScrollBenchmark.kt`; verify the replacement path and its current behavior rather than treating deletion alone as resolution. [`crosswalk-summary.json`](crosswalk-summary.json) records the binding and source-hash results.

For each row, assess exact source and relevant test assertions at commit `15473c6`, candidate-bound test-report attribution, runtime applicability/evidence, heap applicability/evidence, disposition, and rationale. The [`source-delta-from-prior-candidate.csv`](source-delta-from-prior-candidate.csv) identifies the seven changed source blobs and one removed path relative to `0fef38a`; all other rows still require a fresh semantic review. Keep unsupported, untested, or evidence-limited claims unresolved; do not fill in a favorable disposition from a prior review.

Explicitly disposition these prior concern groups against this candidate:

1. Clipboard assertions and behavior after app switch, process termination, force-stop, sleep/lock, or deadline.
2. Exceptional and cancellation cleanup paths, including ownership checks and the possibility of another app changing the clipboard.
3. Bluetooth exception handling and production call paths.
4. Test-report attribution and whether assertions actually prove the linked security behavior.
5. Inaccurate inventory descriptions and the benchmark source-path replacement.
6. FIDO `hmac-secret` and signing behavior, and vault deletion/returned-state cleanup.

The exact-candidate coverage capture supplies test reports and a repository/module coverage comparison. It is **not** candidate-specific runtime or heap evidence for secret lifecycle, clipboard, database, IME, crypto/provider, or native paths. The previous candidate's runtime/heap addenda and reviewer dispositions are tied to `0fef38a`; they are historical context only and are not silently carried forward. Reassess them for this candidate and mark outcomes unresolved where current-candidate evidence is missing. Do not claim zeroization, provider/native erasure, production signing/R8 behavior, other OEM/API coverage, integration acceptance, release readiness, or T168 completion from this packet.

## Reviewer response

Return a separate response bound to this exact commit/tree and packet digest. Include reviewer name/role, independence basis, review date, row-level dispositions and rationales, prior-concern outcomes, evidence gaps, accepted limitations, and an overall disposition. Preserve this packet and the response template unchanged; record the completed response as a separate file and add its digest to the evidence index. T168 remains open while required rows or candidate-specific security evidence remain unresolved.

## Contents

- `candidate-run/`: complete candidate capture bundle, including reports, manifest, counters, inventory, changed-path list and removed-module proof.
- `assessment/`: canonical verifier decision (`decision.json` and `decision.md`).
- `accepted-baseline-current.json`, `published-target-*.json`: exact accepted comparison inputs copied for review.
- `baseline-resolution.json`: trusted resolver output for comparison-only transformed-target mode.
- `removed-module-proof-source.json`: source proof passed to capture; sealed copy is also inside `candidate-run/`.
- `t168-independent-review-response-template.csv`: refreshed 347-row response template with reviewer fields blank.
- `source-delta-from-prior-candidate.csv`: identifies changed and removed worklist source blobs without transferring prior dispositions.
- `SHA256SUMS.txt`: packet-level integrity manifest.
