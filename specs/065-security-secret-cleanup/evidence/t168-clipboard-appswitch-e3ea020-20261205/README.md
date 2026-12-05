# T168 clipboard replacement observation — exact e3 app, API 29

## Scope and identity

- Candidate app and observer APK sources: `e3ea020ad9e2610af0a0d21e9754615f0ec18751`, tree `53b4aa7e157181780fe75cd285e9dd16c8838448`.
- Physical device: Xiaomi Mi A2, Android API 29, ADB serial `2ac6876`.
- Isolated packages: `com.chimali.clipboardaudit` and `com.chimali.clipboardaudit.test`; the installed packages were removed after the run. Existing `com.chimali`, `com.chimali.diagnosticdebug`, and `com.chimali.diagnosticrelease.t122probe` packages were left installed and untouched.
- Candidate-built target APK SHA-256: `7DA00DEF4B789E869AC24A775C7AB1535A9E922354E5562E8764636CA3B6AE45`.
- Candidate-built instrumentation APK SHA-256: `A3396EDD5CEC9E683C2C4DE0BEC2B9F894457E20C8FA93D21E2B0099679FFA1D`.
- The host controller/classifier and their tests are supplemental tooling from the remediation branch, not part of candidate e3: `tools/security/run-clipboard-observation.ps1`, `clipboard-observation-classification.ps1`, and `test-clipboard-controller-synthetic.ps1`. Their hashes at this capture are recorded below. The physical observation does not make that tooling candidate-bound.

## Result

Run `e3-api29-replaced-harnessfix5-20261205` completed with **Passed (replacement independently observed; automatic cleanup safely skipped because ownership was unavailable)**. The e3 target published a synthetic sensitive clipboard entry. At the 30-second callback, the app observed ownership metadata as unavailable and did not clear the entry. The independent observer found a replacement entry (`classification=replaced`, `sensitiveFlag=true`). The observer then used the fixture's separate expected control token, submitted an ownership-checked clear request, and confirmed the clipboard was absent (`verified-absent-after-clear-request`). The receipt records `SkippedOwnershipUnavailable`, verified callback timing, and successful cleanup. This is synthetic harness evidence on one API 29 device, not an OS-wide or production claim.

The first replacement attempts on this controller revision exposed a host argument-construction defect: PowerShell converted an omitted typed string to an empty string and emitted a dangling `EXPECTED_TOKEN` extra. Five failed attempts are retained as JSON receipts and classified `Unverified`; they occurred before target publication. The controller now omits an empty optional token. Synthetic tests cover absent and present token arguments plus a replacement occurring between the independent observation and cleanup ownership check; the latter confirms cleanup safely skips rather than clearing the new entry. The successful physical rerun verifies the corrected path.

The earlier `e3-api29-replaced-20261205` receipt remains preserved. It observed `SkippedOwnershipUnavailable` and a replacement, but its older classifier incorrectly called that outcome a behavior failure; the updated classifier recognizes this safe ownership-unavailable outcome. No reviewer-owned response CSV or disposition was changed by this supplemental run.

## Limits and cleanup

This run exercises a synthetic clipboard marker and the isolated observer. It does not establish behavior under process death, production signing/R8, other OEMs/API levels, clipboard history, or secret erasure. The reviewer’s disposition remains **Pending — not approved for integration or release** (16 accepted with limitations; 332 unresolved).

The synthetic replacement entry was removed only after the observer's ownership check and absence was verified. The two isolated packages were uninstalled. Package inspection confirmed the preexisting Chimali packages remained installed. The e3 temporary build worktree was unregistered; Git reported an `Invalid argument` while deleting the residual checkout directory. The directory has no `.git` metadata and is not registered as a worktree; automatic review blocked recursive removal, so it remains at `D:\temp\chimali-t168-clipboard-e3-appswitch` for manual cleanup.

## Artifacts and source digests

`SHA256SUMS.txt` hashes this README and every JSON receipt in `api29-mi-a2/`, including the failed harness attempts. Controller source hashes:

| File | SHA-256 |
| --- | --- |
| `tools/security/run-clipboard-observation.ps1` | `B64A7644F82818C8B09D1E4D9AFC1E3B386A4310026D5C5FA523CE174D18EAB4` |
| `tools/security/clipboard-observation-classification.ps1` | `5E7673CE29C9266D259F0FED0E8992EA93C61879E6E22E1DC401231BA70B04B4` |
| `tools/security/test-clipboard-controller-synthetic.ps1` | `CF6240DF7DC64197E9B86A01C243572259BFE36376BEF6C9FF96FA363A5D8192` |
