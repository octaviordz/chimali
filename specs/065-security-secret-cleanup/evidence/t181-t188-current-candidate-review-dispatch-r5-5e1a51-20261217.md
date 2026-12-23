# T181 / T188 current-candidate review dispatch

Date: 2026-12-17  
Candidate: `5e1a51dcc3f596cfb893f6177d5b914079ed129f`  
Tree: `74bd66f8195204095968b0484127be29b6643e24`

All packet ZIPs are under `D:\octav\source\repos\.worktrees\chimali\sec065-t176-c90dcff6\specs\065-security-secret-cleanup\evidence\`.

## Request

Please provide separate, candidate-specific decisions for the T181 and T188 packets below. The set requests **13 T181 decisions** across three packets and **18 T188 decisions** in one candidate-delta packet. Do not transfer a decision between registers, rows, candidates, or historical ledgers.

The reviewer must satisfy project independence criteria for the implementation, test, original T188 response and each prior assessment. Disclose earlier participation per scope. T. A.'s four-scope response is preserved as supplemental context only and does not count as new formal review credit.

## Packets

### T181 — eight current-candidate host rows

- ZIP: `t181-host-row-evidence-5e1a51-20261217.zip`
- SHA-256: `ad6a68d58ceb57f1b2eddb957c6a5e2ce728ebbe58fb635044c0d09e24882a43`
- Internal manifest SHA-256: `6fd9e3d39671e5ca3477aded8d0647561b2c4d8c79264ba72cf31005d9a2f539`
- Includes its `reviewer-instructions.md`; exact-candidate host tests total 18 passed.

### T181 — four additional current-candidate host rows

- ZIP: `t181-host-evidence-supplement-5e1a51-20261217.zip`
- SHA-256: `6a856bc54b96b24da0898f060c812e5cc875d4c57b6d87c98fa1efc3a0418652`
- Internal manifest SHA-256: `a97eec3ad1477310d8efb43ad587e26369998a635f2b81320f8e7f40e70fda73`
- Includes its `reviewer-instructions.md`; 44 mapped tests passed. One unrelated schema audit-time report is retained but explicitly excluded from the row claims.

### T181 — simulated-assessment source-equivalence addendum

- ZIP: `t181-simulated-assessment-current-source-review-5e1a51-20261217.zip`
- SHA-256: `5e96d7659bd6dadccae317cbc06e338199d11f0904575d21ea2154e5559280a6`
- Internal manifest SHA-256: `7c8148277d572d70be76b861847907b66359b7780d4f2975574aa77463d15843`
- Includes its `reviewer-instructions.md`. It asks whether exact fixture/test source equality with the earlier reviewed `f73e09f` candidate supports a bounded overlay at `5e1a51`; it does not claim a current-head rerun.

### T188 — 18-row candidate-delta review

- ZIP: `t188-unresolved-rows-review-5e1a51-20261217.zip`
- SHA-256: `7f3c59958cfafdda7144d13ab1aa32e92618d83ae5d94a3fb516e59c43d22ad2`
- Internal manifest SHA-256: `7a87d5edb22b61dd64b6c5420558aa53841a7b57186a969a6290fd592c4c0385`
- Includes its `reviewer-instructions.md`. This is a focused delta, not a full 96-row current-candidate review; seven separately assessed exact-head rows are intentionally excluded.

All four archives passed ZIP CRC checks. Their in-directory packet verifiers pass against the candidate checkout. The instructions in each packet govern its row-specific review and response format.

## Return package

For each packet, return the completed response preserving packet-owned columns, a rationale/findings document and a SHA-256 manifest. Identify the register, row IDs, exact candidate/tree, reviewer identity/role/date, independence statement, any prior participation, separate dispositions and accepted limitations.

Before any ledger update, verify each response archive and manifest, exact row ID set/order, immutable packet-owned fields, populated reviewer fields, candidate bindings and reviewer eligibility. Preserve historical records and all prior responses. T181 historical R10 remains unchanged; T188 R13 remains unchanged until its exact-candidate delta is reconciled.

This review request does not close T181, T188, T168, T189 or other tasks and grants no production, release, hosted-integration, publication, promotion or target-baseline acceptance.


## Addendum — one additional T181 row (2026-12-17)

The separate packet `t181-legacy-repository-source-equivalence-5e1a51-20261217.zip` adds one T181 review decision for `USAGE-U-FIDO-LEGACY-REPOSITORY-API-OWNER-001` at the same current candidate/tree listed above. ZIP SHA-256: `62158f34d3708644d96bb667ffa6acd7ceef55985bab93715e94b975d935ba7e`; packet manifest SHA-256: `ed2c6a1e95cea91e419a0f4f7f59ed7f15ec2777a7459f1a121da4eb4ad53d84`.

This addendum binds six source/test snapshots identically to prior candidate `c3116e95` and current candidate `5e1a51`; the tracked Gradle build/configuration file diff between those commits is empty. The retained 3/3 JUnit report belongs to `c3116e95`, not to `5e1a51`; no current-candidate execution is claimed. The reviewer must decide whether the source/configuration equivalence is sufficient for a bounded T181 disposition or request a fresh run. The packet has separate T181 instructions and a one-row response template.

The review request total is now **14 T181 decisions and 18 T188 decisions**. The original dispatch remains unchanged; this addendum supplements it without changing historical ledgers or dispositions.


## Addendum — database schema row (2026-12-17)

A second source-equivalence packet adds T181 `U-FIDO-DB-SCHEMA-001` for the same current candidate/tree: `t181-db-schema-source-equivalence-5e1a51-20261217.zip`. ZIP SHA-256: `f7c67ccb2d73858203a87ba3ec7da53c09fb839fb0e69e4e3685ffca6a502047`; internal manifest SHA-256: `086f5368d641e48615999cc3d2c449543298a257637c5558f3512d6a2001d2f0`.

It binds five SQL, helper, test, repository and DAO source snapshots as identical between prior test candidate `4d986988` and current candidate `5e1a51`. Tracked Gradle build/config paths have no intervening changes. The 3/3 JDBC report is from `4d986988`; no current-candidate test is claimed. The reviewer is specifically asked to assess the helper's lack of a production call site and decide whether source-equivalent host evidence supports a bounded T181 disposition. The T188 decision for the same row is separate.

With both addenda, the total request is **15 T181 decisions and 18 T188 decisions**. The original dispatch and r2 addendum remain preserved; use this r3 dispatch as the consolidated current instructions.


## Addendum — legacy service API row (2026-12-17)

A third source-equivalence packet adds T181 `USAGE-U-FIDO-LEGACY-SERVICE-API-OWNER-001` for the same current candidate/tree: `t181-legacy-service-api-source-equivalence-5e1a51-20261217.zip`. ZIP SHA-256: `2a3201e4d8eb8b9a14c9fce90d1a440d463811bc5ceb721698a4cc29a5fad0fe`; internal manifest SHA-256: `c1014db21cacf2bbdb730c47435c987f729e2f54d5319b1a5d1e78db36f0f3e2`.

The five service/repository/test snapshots and tracked Gradle build/configuration paths are unchanged from prior candidate `440009e7`. Its retained 1/1 JUnit report belongs to `440009e7`, not `5e1a51`; no current-candidate test is claimed. The reviewer must decide whether this bounded source-equivalent ownership evidence supports a separate T181 disposition. Do not copy the T188 T238 decision.

The consolidated request is now **16 T181 decisions and 18 T188 decisions**. Use this r4 dispatch; earlier dispatch revisions are preserved for history.


## Addendum — exact current-candidate host run replaces three source-equivalence requests (2026-12-17)

Use `t181-host-source-equivalence-current-run-5e1a51-20261217.zip` as the review evidence for these three T181 rows:

- `USAGE-U-FIDO-LEGACY-REPOSITORY-API-OWNER-001`
- `U-FIDO-DB-SCHEMA-001`
- `USAGE-U-FIDO-LEGACY-SERVICE-API-OWNER-001`

Packet ZIP SHA-256: `d34162be2d2dd8dbba7f6dc4d7126b0cabef776a66ca48ade0e7f164f9eb466c`; internal manifest SHA-256: `1e60e466bee19af7fff63ec54c883c11528d9cabfe5fc86d9177215492420d1f`. It records a successful exact-candidate host run on `5e1a51dcc3f596cfb893f6177d5b914079ed129f` / tree `74bd66f8195204095968b0484127be29b6643e24`: 7/7 tests passed across the three suites, zero failures/errors/skips. The packet includes the full Gradle transcript, JUnit XMLs, 13 bound source snapshots, 26 tracked Gradle/wrapper inputs, and a verifier. It discloses that the worktree was dirty and makes no clean-checkout or device/release claim.

This exact-run packet **supersedes the evidence request only** in the earlier one-row source-equivalence packets for these same three T181 rows. Do not request duplicate decisions from those earlier packets; preserve those files as historical evidence. The requested row count remains **16 T181 and 18 T188** because these are the same three row IDs. All other packets and requested decisions in r4 remain in force.
