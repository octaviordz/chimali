# T168 independent security review packet — candidate d441834

## Review requested

Independently review candidate `d44183459dc63d8c4cd18a3cccf344f592f0bcea` (tree `0b677241f27a84057192422cd27ea73495840807`) and its exact API 35 capture `d2175280-e3fd-4a37-af7d-72d67084169b`. This is a security review of the current candidate, including whether prior dispositions still apply. It is not publication, integration, or release approval. T168 remains open.

Verify `SHA256SUMS.txt` and run `verify-packet.py` before review. Do not edit this packet or its blank 348-row response template. Return the completed response, findings and disposition in a separate sibling directory, with checksums.

## Candidate delta and rows for direct reassessment

`candidate-source-delta.json` and `.patch` record the seven source changes between the prior independently reviewed candidate `237200aa3f4e05c346e8cb3f4be27aaff600b07a` and candidate `0de10891578078bb1f527f825dcfa5c97d3b78af`. `candidate-refresh-delta.json` and `.patch` record the subsequent move of the clipboard observer audit manifest from `app/src/clipboardAuditAndroidTest/AndroidManifest.xml` to `app/src/androidTestClipboardAudit/AndroidManifest.xml`; the file hash is unchanged and the move is bound to `U-CLIP-OBSERVER-TEST-MANIFEST-001`.

Directly reassess these seven usage IDs against the exact d441 candidate and current evidence:

- `U-PREF-PROTO-SEED-001`
- `U-CONSENT-USECASE-001`
- `U-CORE-DOMAIN-ERROR-MODEL-001`
- `U-CORE-OUTCOME-ERROR-CAUSE-001`
- `U-CORE-FUNCTIONAL-CATCHING-001`
- `U-APP-FOREGROUND-SESSION-001`
- `U-CLIP-OBSERVER-TEST-MANIFEST-001`

For the remaining 341 rows, explicitly state which dispositions from the effective prior response carry forward, change, or remain unsupported by the current evidence. Do not treat any earlier reviewer response as approval of candidate d441. The original packet CSV remains immutable under `prior-review`; the response template here has 348 rows and all reviewer-owned fields blank.

## Capture and canonical comparison

- Capture: `candidate-run/`, run `d2175280-e3fd-4a37-af7d-72d67084169b`, API 35 Android ATD x86_64 (`emulator-5556`), collection Complete.
- Test results: 1,955 total; 1,950 passed; 5 skipped; 0 failed; 0 errors across 308 suite records.
- Repository instruction coverage: 68.395% (107,123 covered / 49,502 missed); policy floor passed.
- Canonical assessment: `comparison/decision.json`, SHA-256 `24c7ed97c8dcc642e57ec0c09aceb9038e28f7258bdf6321c9221166abf780da`. `TransformedTargetComparisonOnly`; collection, tests, floors, compatibility and regression passed. `promotion_eligible=false`, publication Pending, integration Unverified, and `overall_passed=false` because this comparison is not integration acceptance.
- Accepted target: original protected-main commit/tree `f1fd56baf8641cea99edc7fafa8725fdda21044c` / `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`; tested AGP 9.5.1 transformed commit/tree `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / `8830363360905650fdf8206b1e5f30a6b8a4d62c`. The published archive read-back used `swe/coverage-evidence` commit `f882791344e10b2d378ce2cc0abcb615b4ad94d2`, target run `5826020c-430c-4dc2-82cd-3bee8014a5ae`, and accepted bundle digest `23a671910c4587f303ee542f4e8cfae3458521feaf89d715ba5f0b26f19e253f`.
- The live protected branch was `99b2dd619625be9ac84f52e2fc976e83ea6dc6d8` during verification. It is an ancestor of this candidate and changes only two lines in `independent-review.md`; it does not alter product code. The measured target identity remains the accepted original target above.
- Removal proof: `:core:bluetooth` is explicitly `RemovedFromCandidate`, bound to the exact d441 commit/tree, published target inventory/counters, and the original/tested target identities. The capture and verifier accepted the proof; target counts remain intact and candidate aggregation uses remaining modules.

The directory `comparison-diagnostic-incomplete-baseline/` preserves an initial failed verification made against a sparse local copy of the target run. That copy lacked archived test artifacts and did not match the accepted bundle digest. It was not used for the canonical result. The complete archive was read back from the exact evidence-branch commit above and the successful comparison rerun against it.

The capture retained Gradle's post-workload cleanup warning `run-as: unknown package: com.chimali.fido2.test`. It is not represented as successful cleanup evidence.

## Evidence limits

The historical runtime, clipboard and heap supplements under `prior-review` are bound to candidate `0de1089`, not d441. Two exact-candidate runtime supplements have now been added: `clipboard-runtime-api29-api35-20261208/` and `heap-api29-api35-20261208/`. The clipboard supplement records scheduled-attempt and ordinary `am kill` observations on API 29 and API 35. The heap supplement records five synthetic owner cohorts on both devices, 40 HPROFs, and sanitized reachability counts; raw dumps and marker dictionaries remain in a restricted external directory. Both supplements have independent integrity verifiers. They are narrow diagnostic evidence; they do not prove production signing/R8, force-stop behavior, clipboard-provider/history semantics, byte-level erasure, native/WAL/physical-media erasure, Bluetooth HID ceremony, OEM/runtime destinations, hosted integration, or release acceptance. Reviewers should reassess the applicable clipboard and heap rows using these supplements while leaving unsupported claims Unresolved.

## Files

- `candidate-run/`: exact captured candidate run.
- `comparison/`: successful canonical comparison decision.
- `comparison-diagnostic-incomplete-baseline/`: preserved failed attempt with its diagnosed input problem.
- `t168-independent-review-response-template.csv`: blank 348-row reviewer response.
- `prior-review/`: effective prior review response and findings for candidate 237200aa.
- `clipboard-runtime-api29-api35-20261208/`: exact-d441 synthetic clipboard observations on API 29/API 35, cleanup records, verifier and checksums.
- `heap-api29-api35-20261208/`: exact-d441 synthetic heap-owner captures and sanitized analyses on API 29/API 35; raw HPROFs and marker dictionaries remain restricted outside Git.
- `target-baseline-*`, `target-inventory.json`, `target-counters.json`: target identities, transformed provenance, and removal-treatment input evidence.
- `candidate-source-delta.*`, `candidate-refresh-delta.*`: exact source changes reviewers must inspect.
- `verify-packet.py`, `SHA256SUMS.txt`: packet integrity checks.

T168 remains open pending this candidate-specific review and unresolved security/runtime evidence.
