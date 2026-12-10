# T168 candidate review packet — `04d8da83` — 2026-12-09

## Candidate and capture

- Candidate commit/tree: `04d8da83f8b0fe5854ea9eb9bf93cceea9ff84bf` / `352ced6849e82b23fd249aeead9c57118f5032c5`.
- Capture run: `33ff796a-e459-4e19-a067-7d12e19cf93f`, API 35 Android Test ATD, trusted harness `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / tree `324b3a72d6701e425d8b827b458e393de64abfd4`.
- Capture: 312 suite entries; 1,983 recorded cases (1,978 passed, 5 skipped, 0 failures/errors); 68.458% repository instruction coverage. The five skips are the isolated `LeakCanaryMnemonicOwnerTest` heap-audit cases, which have separate synthetic evidence below.
- Accepted comparison target: original commit/tree `f1fd56baf8641cea99edc7fafa8725fdda21044c` / `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`; transformed tested commit/tree `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / `8830363360905650fdf8206b1e5f30a6b8a4d62c`; published run `5826020c-430c-4dc2-82cd-3bee8014a5ae` (AGP 9.5.1).
- Canonical comparison decision: `TransformedTargetComparisonOnly`; collection, tests, floors, compatibility and regression passed. `comparison_result=Passed`; `promotion_eligible=false`; publication is `Pending`; integration is `Unverified`. This is not integration or release acceptance.
- `:core:bluetooth` is explicitly `RemovedFromCandidate`; the sealed proof binds the current candidate commit/tree to the accepted target inventory/counters and retains the target counts.

## Candidate delta since reviewed candidate `3e971cb`

Only two product/test source paths changed in the 87-path Git delta:

1. `app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt` adds the assertion response-buffer `clearMemory()` regression. This affects `U-APP-MNEMONIC-LEAK-TEST-001` and `U-FIDO-ASSERTION-OBJECT-001`.
2. `core/common/build.gradle.kts` adds `verifyUserPreferencesProtoSchema` and wires it to `:core:common:check`. This affects `U-PREF-PROTO-SEED-001`; the `.proto` remains unwired for serializer generation/runtime.

The remaining paths in the 87-path delta are evidence and documentation updates. Review the exact current source snapshots and patch in `source-snapshot/` and `candidate-code-delta.patch`.

The focused source reachability note `source-snapshot/auth-prompt-selecting-state-reachability.md` also supports reassessment of `U-FIDO-AUTH-PROMPT-STATE-OWNER-001`: it records that the state is declared, rendered and cleaned, but no production constructor was found at the exact candidate. This does not set a reviewer disposition or establish runtime/heap behavior.

The `clipboard-password-copy/` supplement adds exact-candidate foreground cleanup runs on API 29 and API 35 for `U-VAULT-PASSWORD-DETAIL-COPY-001`. Both devices verified sensitive metadata, the scheduled cleanup request, and absence of the synthetic marker while the app remained alive. The new `clipboard-process-termination/` supplement observes the sensitive synthetic marker still present beyond 30 seconds after ordinary `am kill` on API 29 and API 35; the app process had no terminal cleanup outcome, and an independent ownership-checking observer then cleared the marker. One date-correct API 35 attempt failed to confirm termination and is retained as `Unverified`; a later repeat completed. This does not claim automatic removal after process death. The collector's `executionMode` field labels every non-synthetic ADB run `physical-device`; the separate device identity files correctly identify the API 35 Android Test ATD emulator. Force-stop, OS history/sync, and production R8/signing remain unverified.

## Predecessor review context

The independent review for `3e971cb2c2bfb750155ce1d9bb8905bd06855aa2` is included under `prior-review-3e971cb/`. All four response-artifact hashes match its checksum manifest; its response has 348 main rows (249 `Accepted with limitations`, 99 `Unresolved`) and six removed-path `Accept carry-forward` rows. That review applies to `3e971cb` only. The current templates expose those outcomes as predecessor context and leave all current reviewer fields blank. No disposition transfers automatically.

## Included focused heap evidence

`focused-heap-evidence/` contains the sanitized assertion and five-lifecycle cohort packets. Their source candidate is `001b16ede1bf031ec7cca9582d42c99a6b5498c8` / tree `50a6aeec2ba16c0267a7da4f311e927dceae4782`; its non-document source matches candidate `04d8da83`. The two-device assertion test passed and its positive control was rooted in all six dumps. The five lifecycle cohorts passed 10/10 runs and generated 40 HPROFs. Terminal heaps had zero strongly rooted synthetic-marker matches, but unrooted matches of unknown origin remain. Raw HPROFs and marker dictionaries are not included; they remain in the restricted directory `D:\temp\SEC065-heap-t168-001b16e-20261209`.

These supplements do not establish full ART heap visibility, byte-level zeroization, native/provider/OS/WAL/media erasure, production R8/signing, or broad device coverage. The post-capture cleanup warning `run-as: unknown package: com.chimali.fido2.test` remains unconfirmed.

## Packet verification

From a checkout containing the exact candidate commit, run:

```powershell
python -B verify.py --repository <candidate-checkout>
```

The packet includes the complete candidate run, assessment, accepted transformed target read-back/receipts, pinned coverage scripts and their required workflow/local-CI files, exact source delta, predecessor response and blank current response templates. The copied-packet canonical comparison replay passed with the same decision; see `canonical-comparison-replay.md`. `candidate-binding.json` and `SHA256SUMS.txt` bind these artifacts. The raw restricted HPROFs remain outside Git and require controlled access.

T168 remains open and Pending. The packet does not close the 99 predecessor unresolved outcomes or the hosted integration, production signing/R8, live HID, platform/provider/storage, and release gates.
