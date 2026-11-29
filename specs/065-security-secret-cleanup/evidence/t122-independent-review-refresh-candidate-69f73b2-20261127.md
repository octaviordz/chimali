# T122 independent-review refresh — candidate `69f73b2`

**Review status:** Pending independent candidate-refresh disposition.  
**Candidate:** `69f73b2e4f4b65f6f53f61f948cc3585588fa85e` / tree `6a28c41d99581b7d54fb8af2eae30d193f449793`.  
**Prior reviewed candidate:** `e4c64e947bc9d06740c30068d764570d536a2a39` / tree `a8acf6c59230d2a6e69de89d35aaba65d08acabc`.

## Source-scope delta

The prior candidate-e4 review matrix contains 56 T122 source rows. Comparing the exact Git trees `e4c64e94..69f73b2` found 25 changed paths and **zero changes intersecting the 56 matrix source paths**. Fifty-five matrix paths remain present at the final candidate with identical source bytes. The sole removed path is row 56, `core/bluetooth/src/main/kotlin/com/chimali/core/bluetooth/impl/BluetoothHidAuthenticatorImpl.kt`; the final candidate removes the obsolete `:core:bluetooth` module and its app wiring. The active HID implementation remains under `:feature:fido2`.

This source comparison supports, but does not itself grant, independent carry-forward. Please review the exact final tree and confirm whether the 54 candidate-e4 dispositions for the 55 remaining rows carry forward, and whether the accepted row-56 removal disposition still applies. The prior candidate-e4 result was 2 Accept, 54 Accept with limitation, 0 Needs correction, and 0 Unable to conclude. Candidate-specific original evidence remains scoped to its named source/build/device identities; this packet does not represent those probes as rerun on candidate 69.

## Exact comparison method and result

PowerShell source-path comparison run from the repository root:

```powershell
$repo = 'D:\temp\chimali-t123-candidate-5148'
$matrix = 'specs/065-security-secret-cleanup/evidence/t122-independent-review-matrix-candidate-e4c64e9-20261126.md'
$rows = Get-Content $matrix | Where-Object { $_ -match '^\|\s*\d+\s*\|' }
$paths = @()
foreach ($row in $rows) {
    if ($row -match '`([^`]+\.(?:kt|java))`') { $paths += $Matches[1] }
}
$paths = $paths | Sort-Object -Unique
$changed = @(git -C $repo diff --name-only e4c64e947bc9d06740c30068d764570d536a2a39 69f73b2e4f4b65f6f53f61f948cc3585588fa85e)
$changed | Where-Object { $paths -contains $_ }
```

Result: 56 matrix paths; 25 changed candidate paths; zero source-path intersections; one prior matrix path absent from candidate 69 (row 56). The complete candidate change also updates coverage harness/fixture files and several FIDO UI/test sources; those changes do not alter any of the 56 source paths in the T122 matrix.

Prior matrix: `t122-independent-review-matrix-candidate-e4c64e9-20261126.md`.  
Prior full review: `t122-independent-review-refresh-candidate-e4c64e9-20261126.md`.

## Candidate-69 diagnosticRelease configured-writer run

The exact candidate-69 minified `diagnosticRelease` pair passed both configured-writer privacy tests on the API 35 emulator (matrix rows 10 and 12) with `expectedDebug=false` (the non-debuggable assertion executed). The report records APK/R8/source hashes, redaction, rotated-file and fixed-fallback assertions, raw transcript digest, and the test-signing/Logcat/device limits: `evidence/t122-configured-writer-diagnosticrelease-api35-candidate-69-20261127.md`. This does not substitute for physical API 29 or production-signed evidence.

## Candidate-69 BaselineMeasurements debug branch

The diagnosticDebug instrumentation passed its synthetic `BaselineMeasurements` direct-Logcat probe (1/1), confirming the debug branch emits only fixed operation/disconnect fields and omits raw, Base64 and hex packet markers. It addresses candidate-e4 matrix row 8's previously unverified true branch for candidate 69; production signing and release/runtime destinations remain open. Full hashes and limits: `evidence/t122-baseline-measurements-debug-logcat-api35-candidate-69-20261127.md`.
## Candidate-69 direct Logcat probe

A second candidate-69 `diagnosticRelease` probe passed the direct `MainActivity` permission-warning helper test for matrix row 1 (1/1), asserting the fixed warning reaches PID-scoped Logcat while a synthetic permission name is absent. The test invokes the helper directly; it does not launch `MainActivity` or trigger the OS callback. Full hashes and limits: `evidence/t122-mainactivity-direct-logcat-diagnosticrelease-api35-candidate-69-20261127.md`.

## Candidate-69 diagnosticRelease direct-log test defect

A candidate-69 `diagnosticRelease` run of `DirectFidoPerformanceLogcatPrivacyTest` failed because the test expects debug-only `BaselineMeasurements` output in a non-debuggable variant. Source guards are consistent with release suppression; this is a test expectation defect, not a reported sensitive-value leak. The passing diagnosticDebug true-branch probe and the failing diagnosticRelease test transcript are documented separately. A refreshed candidate is required before claiming both branches are verified: `evidence/t122-baseline-measurements-diagnosticrelease-test-mismatch-candidate-69-20261127.md`.
## Candidate-69 source continuity crosswalk

A row-level Git object check now compares every numbered path in the candidate-e4 review matrix against the exact e4 and candidate-69 trees. All 55 active source paths have identical Git blob IDs, and the obsolete row-56 implementation path is absent in both reviewed trees. This supports independent carry-forward and confirms the removal state; it does not make the carry-forward disposition or close runtime/emitter evidence gaps.

Crosswalk with all row-level object IDs: `evidence/t122-source-carryforward-check-candidate-69f73b2-20261127.md`.

## Remaining T122 limits

The candidate refresh does not close the following evidence gaps:

- The API 29 deletion-sequence `diagnosticRelease` repeat was built from candidate 69, but could not be installed or run because the physical Mi A2 was not visible to ADB at the time of the attempt. The only visible device was an API 35 emulator, which is not a substitute for the API 29 cohort.
- Candidate-69 API 35 repeats ran on the emulator. The unsynchronized sequence passed eight invocations, then failed after the synthetic delete-all repository call with the ViewModel error still `null`; a package-correct follow-up that waited for the initial credential load passed 11/11. This is consistent with, but does not prove, a startup timing interaction. It is not an API 29 substitute and does not erase the failure. Reports and raw outputs: `t122-api35-delete-sequence-repeat-candidate-69f73b2-20261127.md`, `candidate-69f73b2-t122-api35-repeat-20261127/`, `t122-api35-delete-sequence-synchronized-candidate-69f73b2-20261127.md`, and `candidate-69f73b2-t122-api35-sync-20261127/`.
- Live HID host behavior remains unverified.
- Production signing and production runtime destinations remain unverified; existing probes use development signing and/or diagnostic keep seams.
- Remaining emitter, branch, and destination coverage is incomplete.
- Candidate coverage regression remains invalid against the currently accepted incompatible baseline. See `t123-target-baseline-refresh-review-packet-candidate-69f73b2-20261127.md`.

## Reviewer record

- Reviewer / role: Pending
- Carry-forward of 54 prior dispositions: Pending
- Row 56 removal disposition: Pending
- Rationale and accepted limits: Pending
- Review date: Pending








