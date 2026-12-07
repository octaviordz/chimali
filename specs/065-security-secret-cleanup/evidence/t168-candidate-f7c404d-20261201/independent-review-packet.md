# T168 Candidate Security Review Packet — `f7c404d`

Date: 2026-12-01
Candidate commit: `f7c404d2823d54c2d300046e2707d1c52d7d87f6`
Candidate tree: `2be8a74e4a7dbdae4968900ff8869a16e7154842`
Branch: `lab/or/chimali`

## Review scope

Please independently review this exact candidate and the evidence listed here. Complete all 347 rows in `t168-independent-review-response-template.csv`. The response template is bound to the refreshed 731-file / 637-usage source inventory. Reviewer fields are intentionally blank. Verify the source mapping, assertions, runtime/heap applicability and disposition for each row; keep unverified production, platform and provider claims unresolved.

Candidate `15473c612ff89c472805f945170854afad6d0bc3` remains **Do not approve**. G.H.'s addendum for that old candidate gave narrow acceptances with limitations and kept the overall rejection; its findings are context only and must be reassessed against this candidate. The prior candidate's 347 dispositions and addendum remain unmodified and do not carry forward automatically.

## Candidate evidence and known limits

- `candidate-source-inventory.json` and the reviewer CSV are rebound to the exact commit/tree above. Inventory verification: 731 files, 637 usages, zero errors. Crosswalk source hashes: 346 unchanged, one changed, none removed; all reviewer dispositions blank.
- `removed-module-proof.json` binds the candidate to published transformed target run `5826020c-430c-4dc2-82cd-3bee8014a5ae`. It records `:core:bluetooth` as removed from the candidate while preserving target module counts and computing candidate aggregate from remaining modules.
- Trusted collector and verifier: harness commit `72d7c2a363a380a006cbf4a086602cdb9892bfe6`. Protected `origin/main` was checked at `f1fd56baf8641cea99edc7fafa8725fdda21044c`, matching the published target's original commit/tree.
- A prior exact capture for `31a7a33` failed on test fixture state and produced no canonical comparison. This candidate includes the test isolation and state-cleanup corrections. The fresh capture completed and the canonical transformed-target comparison passed; full run artifacts and decision are in `candidate-run/5630134f-5f2c-478c-801e-b3d4975b0433/` and `assessment-pinned/`. See `capture-and-comparison.md` for exact identities, digests, results, warning and limitations.
- The reviewer addendum for `15473c6` left passkey-owner, target clipboard, vault repository, wallet seed provider and serializer rows unresolved, among others. Reassess them from this candidate's code and evidence. In particular, do not claim post-termination clipboard removal, production R8/signing, broad OEM/runtime coverage, or physical/native/provider/media erasure without candidate-bound evidence.
- `:core:bluetooth` removal treatment is comparison-only. This does not imply ordinary integration promotion or release approval.
- The post-capture filter cleanup warning and follow-up device observation are recorded in `cleanup-observation-after-capture.md`; the staged file was absent, while private app-data cleanup remains unverified.

- Candidate-bound synthetic heap lifecycle evidence is now available for this exact f7 candidate on physical Mi A2/API 29 and API 35 ATD emulator: [`heap-api29-api35-candidate-f7c404d-20261201.md`](heap-api29-api35-candidate-f7c404d-20261201.md). All five synthetic cohorts passed on both devices; 40 captures were reference-aware analyzed. These results apply only to Java-heap strong reachability at test checkpoints and retain the stated unrooted-match, debug/diagnostic-build, no-real-secret and provider/native/storage limitations. Raw HPROFs remain in the restricted locations named in the addendum.
## Focused carry-forward issues

For the exact f7 candidate, explicitly disposition each earlier reviewer concern as **Resolved**, **Still open**, or **Unsupported**, with a candidate-bound source/test/evidence basis:

1. Clipboard test assertions and post-termination behavior.
2. Exceptional cleanup paths.
3. Bluetooth exception handling.
4. Test-report attribution and accuracy.
5. Inventory descriptions and rationale accuracy.
6. FIDO `hmac-secret` and signing behavior.
7. Vault deletion behavior, including the candidate-bound repository deletion cohort in the heap addendum.

The heap addendum covers only the five named synthetic owner cohorts at the stated checkpoints. It does not by itself close any CSV row or establish device-independent, production, native/provider, database/page-cache, or zeroization behavior. Preserve any unsupported assertions as unresolved and include the rationale in the corresponding reviewer row(s).
- The candidate-bound full-run reports include FIDO assertion/signature and Vault repository integration results, with a MockK/ByteBuddy transformation warning in the Vault XML that must be weighed during review; the heap report gives exact paths, test counts, behavior and scope limits.

- The same run includes focused candidate-bound reports for clipboard lifecycle logic, Bluetooth permission/callback handling, serializer cleanup, and unique FIDO test names; see the report index. Their scope does not cover physical process-death clipboard cleanup, live HID, or production R8/signing.

## Review record required

Record reviewer name/role, date, independence, exact candidate commit/tree, artifacts inspected, all row dispositions/rationales, accepted limitations and overall disposition. Preserve unresolved outcomes where runtime or heap evidence is absent. This packet requests an independent candidate security review; implementation-author analysis is not a substitute.

- Additional candidate-bound physical API 29 instrumentation is preserved in [physical-api29-follow-up/physical-api29-follow-up.md](physical-api29-follow-up/physical-api29-follow-up.md). It records 18 app test passes with four heapAudit-only skips and 7/7 FIDO local-profile lifecycle tests, with source/APK hashes and the shared-keystore-alias limitation; this is debug/test evidence only.
