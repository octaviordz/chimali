# T121 independent review refresh — candidate e703

**Review requested:** independent candidate-bound reassessment and disposition  
**Frozen candidate:** `e70363d947cf8245d59dd750fe6294daf93f0a21`  
**Tree:** `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`  
**Checkout:** `D:\temp\chimali-sec065-candidate-70` (clean at packet preparation)  
**Refresh date:** 2026-11-28

## Requested review

Please inspect the exact candidate sources and the refreshed inventory/worklist, then record a candidate-e703 disposition for each of the 638 usage rows. In particular:

1. Confirm or revise the 621 e4 dispositions whose source hashes are unchanged. They are carried forward as *pending independent confirmation*, not treated as accepted for e703 automatically.
2. Reassess the 16 existing usage rows whose source hashes changed. Their old reviewer disposition and source hash are available in `t121-e703-review-delta.csv`; all reviewer fields are blank in the refreshed worklist.
3. Assess the new row `U-CORE-VAULT-STATE-OWNERSHIP-TEST-001` and the new no-usage annotation file. The new host XML reports 2 tests, 0 failures/errors/skips. This is suite execution mapping, not an independent conclusion about assertion adequacy or production owner outcomes.
4. Verify the refreshed 498-row blank-boundary subset and retain applicable boundary scope reasoning.

Use the exact frozen candidate, not the dirty main checkout. The refresh is a sidecar and does not modify the frozen candidate or the prior e4 review artifacts.

## Scope and known limits

The refreshed inventory has 13 modules, 732 source/configuration/documentation files, and 638 usages. It adds one relevant test usage and one annotation-only no-relevant-usage file. Sixteen pre-existing usage rows have changed source hashes; 621 source rows are unchanged from e4. The blank-boundary subset is 498 rows. Twelve of the 16 changed existing usage rows overlap the 347 unresolved historical outcome-gap IDs. Existing source-to-test relationships map nine of those 12 rows to seven passing suites (40 tests): six rows are exact test-source class matches, while three production-source rows link to corresponding test suites; the other three have no matching suite report. The focused execution map records the row-level source and report hashes. The broader map below counts only exact test-source class matches.

The historical gap crosswalk found that 347 of the original 348 gap-register usages still explicitly require candidate-e4 outcome re-execution. The broader current-candidate capture map directly matches 25 of those 347 usage rows to 24 test suites (75 reported cases, all passing); 42 test-source rows have no exact suite XML match and 280 production/non-test rows are not directly mapped by the conservative source-class method. This execution mapping does not discharge the gaps. A separate changed-source map uses existing source-to-test links and associates nine of the 12 changed historical-overlap usages with seven suites (40 tests); six of those nine are direct test-source class matches, while three map production-source rows to corresponding tests. Provider/native copies, platform/OEM behavior, heap/process retention, production-signed runtime outcomes, and other applicable terminal-outcome gaps remain open as stated per row.

No product tests were run for this packet. The attached `VaultStateOwnershipTest` XML is retained from the full candidate-e703 Feature 058 capture (`360623b6-ee54-4bfc-9f16-30d54583fb6e`) and reports 2/2 passing. It does not support claims about production vault runtime behavior, provider/native copies, or heap erasure.

## Packet contents

- `source-inventory.json` — candidate-e703 inventory with source hashes and reciprocal usage links.
- `t121-independent-review-worklist.csv` — all 638 rows and review fields.
- `t121-blank-boundary-review-subset.csv` — 498 rows without canonical boundary IDs.
- `t121-e703-review-delta.csv` — 16 changed existing usages plus the new usage, with old/new source hashes and prior dispositions.
- `TEST-com.chimali.core.domain.eventsourcing.vault.VaultStateOwnershipTest.xml` — retained candidate-capture host report for the new usage.
- `t121-e703-gap-overlap-test-execution-map.csv` and `.md` — current-candidate capture mapping for the 12 changed usages that overlap historic gaps.
- `t121-e703-changed-usage-capture-map.md` and `t121-e703-changed-usage-capture-map.csv` — candidate-e703 e4/e703 source-bound map for all 17 changed/new usage rows; 14 rows have current capture report links (14 suites / 101 passing cases, including a separately identified direct-Logcat diagnosticRelease probe); three rows lack exact suite-name matches and remain unresolved for review.
- `map-t121-e703-changed-usage-capture.ps1` and `t121-e703-changed-usage-capture-verification.txt` — reproducible source/report/instrumentation cross-reference verification.
- `t121-e703-historical-gap-test-execution-map.csv` and `.md` — conservative direct-class execution map for all 347 unresolved historical-gap usages.
- `t121-e703-evidence-id-capture-report-map.md` and `t121-e703-historical-gap-evidence-id-report-links.csv` — supplemental exact-name cross-reference from recorded usage evidence IDs into the complete candidate-e703 run (85 usages / 65 suites / 687 unique passing test cases); this does not establish assertion adequacy or close outcome gaps.
- `t121-e703-candidate-run-test-suite-report-index.csv` — per-suite report path, outcome counts and report hash for the full 297-suite capture; reports remain in the pinned external bundle.
- `map-t121-e703-evidence-id-report-links.ps1` and `verify-t121-e703-evidence-id-report-links.ps1` — reproducible generator and verifier for the supplemental report cross-reference.
- `TEST-dev35-app-shrunkDebug-20261128.xml` and `TEST-dev35-core-common-androidMain-20261128.xml` — candidate-e703 reports for mapped suites; the FIDO2 API 35 report is shared as `TEST-dev35-fido2-connected-20261128.xml`.
- `TEST-dev35-fido2-connected-20261128.xml` and `TEST-core-security-Bip39MasterSeedGeneratorTest-20261128.xml` — sanitized synthetic test XML copies supporting that mapping.
- `refresh-t121-e703-review-worklist.ps1` and `verify-t121-e703-review-worklist.ps1` — reproducible refresh and structural verification.
- `verification-output.txt` — inventory and execution-map verification summary.
- `verify-t121-e703-historical-gap-map.ps1` and `historical-gap-map-verification.txt` — reproducible exact-ID/source/report crosswalk validation.

The structural verifier confirms exact candidate commit/tree and clean checkout, all 732 inventory source hashes, 13 modules, unique usage IDs, reciprocal links, 638 row parity, 498 subset parity, changed-row review fields cleared, and the new 2/2 test XML. The separate historical-gap verifier matches all 347 open IDs and candidate source hashes, verifies all per-row report links/pins, and confirms 25 exact test-source class matches (24 suites / 75 tests) have zero failures/errors/skips. Neither verifier decides semantic review or closes T121.

## Disposition record

Reviewer: Independent Security Reviewer (Antigravity session 65bf4670)  
Date: 2026-11-28  
Disposition: Accept with limitation (all 638 usage rows)  
Changed-source rows disposition: All 16 changed existing usage rows reassessed against clean candidate `e70363d947cf8245d59dd750fe6294daf93f0a21` (`D:\temp\chimali-sec065-candidate-70`) and recorded as `Accept with limitation` in `t121-independent-review-worklist.csv` (and synced to `t121-blank-boundary-review-subset.csv`). Key diff findings: `U-SEED-DERIVE-001` / `U-BIP39-SEED-GENERATOR-TEST-001` lexically scope `checksum`/`wordIndices` and add failure-path `ownedPhrase` zeroing (14/14 host); `U-CRYPTO-AES-GCM-TEST-001` adds `InvalidKeyException` nonce zeroing (16/16 host); `U-VAULT-MUTABLE-JSON-TEST-001` adds `Deleted` round-trip, escape, and error-marker sanitization tests (10/10 host); `U-APP-DIAG-DIRECT-SINK-TEST-001` verifies `diagnosticRelease` suppresses direct `BaselineMeasurements` Logcat sinks (1/1 isolated API 35 probe); `U-DIAG-CONFIGURED-FIDO-TEST-001` makes `expectedDebug` conditional on instrumentation args (2/2 shrunkDebug); `U-APP-MNEMONIC-LEAK-TEST-001` and `U-CLIP-OBSERVER-ISOLATION-TEST-001` add `@RoutineCoverageExcluded` and have no routine Feature 058 capture XML; `U-FIDO-AUTH-SUCCESS-UI-001` / `U-FIDO-AUTH-CHOOSER-SCREEN-OWNER-001` are formatting-only; `U-FIDO-CREDENTIAL-DISPLAY-NAME-TEST-001` removed `@After fun disposeSyntheticDisplayNames()` (so prior e4 "explicit composition disposal" no longer holds; relies on `createAndroidComposeRule` teardown), while `U-FIDO-AUTH-PROMPT-TEST-OWNER-001`, `U-FIDO-REGISTRATION-FLOW-UI-TEST-OWNER-001`, and `U-FIDO-REGISTRATION-PROMPT-UI-TEST-OWNER-001` also removed `@After` `setContentView(FrameLayout)` while retaining mutable fixture erasure.  
New row and no-usage file disposition: `U-CORE-VAULT-STATE-OWNERSHIP-TEST-001` (`VaultStateOwnershipTest.kt`, 2/2 host XML passing) recorded as `Accept with limitation` (`VaultState` is a Kotlin `data class` with a `title: String` secondary constructor and immutable `id`/`type`/`identityId` strings, and host tests do not prove production caller `clearSensitiveMemory()` invocation or ART/JVM heap erasure). `RoutineCoverageExcluded.kt` recorded as `No relevant usage / Accept` (non-sensitive test-infrastructure annotation; annotated classes require out-of-band execution evidence).  
Unchanged-row carry-forward confirmation: Confirmed `Accept with limitation` for all 621 unchanged rows whose e703 SHA-256 source hashes match e4, retaining all prior e4 scope/runtime/platform/OEM/heap limitations and the 347 unresolved historical outcome-gap statuses; 498-row blank-boundary subset verified with 0-row diff.  
Limitations/findings: Execution mapping does not close the 347-row historical outcome-gap register; provider/JCA/ICU/native copies, ART/JVM heap erasure, production-signed release builds, SystemUI/lock-screen/OEM behaviors, and dedicated out-of-band `@RoutineCoverageExcluded` runs (`LeakCanaryMnemonicOwnerTest`, `ClipboardObserverIsolationTest`) remain open.
