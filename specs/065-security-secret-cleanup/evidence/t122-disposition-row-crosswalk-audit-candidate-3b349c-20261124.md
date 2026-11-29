# T122 diagnostic disposition row crosswalk audit — candidate 3b — 2026-11-24

## Candidate and scope

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Compared the 56 rows in `diagnostic-emitter-dispositions-candidate-3b349c-20261123.md` with the 56 rows in `diagnostic-source-census-candidate-3b349c-20261123.md`, matching records in the candidate-bound `source-inventory.json`, and the finding-ID ledger in `assessment.md`.
- The audit is static documentation and identity reconciliation; it does not require a device and makes no runtime or diagnostic-privacy claim.

## Findings and correction

Ten disposition rows did not preserve all seven table cells. Six omitted the Finding IDs cell entirely; four had a trailing table delimiter but still omitted that cell. Their prose consequently occupied the wrong column, making the register harder to review and obscuring the row-to-finding link.

The missing cells were restored from the frozen candidate census:

| Source | Finding ID restored |
|---|---|
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/crypto/BouncyCastleLoader.kt` | `SEC065-LOG-002` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/PrfKeyDerivation.kt` | `SEC065-LOG-007` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/PostQuantumCrypto.kt` | None; the census finding cell is empty |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/NordicBleAdvertiserController.kt` | `SEC065-FIDO-021` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/ProcessTransportSelection.kt` | `SEC065-FIDO-019` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/DestructiveCredentialBatchReader.kt` | `SEC065-ERR-014` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2ResetAuthenticatorHandler.kt` | `SEC065-DB-010` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/RegistrationPromptViewModel.kt` | `SEC065-FIDO-032` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/HidReportSender.kt` | `SEC065-CORE-021` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2SettingsRepositoryImpl.kt` | `SEC065-ERR-025` |

## Reconciliation result

The retained audit script verifies the exact candidate commit/tree in `source-inventory.json`; parses all 56 census and disposition rows; requires seven disposition cells for every source; and compares each source path, SHA-256, usage-ID set, and finding-ID set against both the census and candidate inventory. It also verifies each usage ID exists and points to the corresponding source path in the inventory, and that each distinct finding ID occurs in the assessment ledger.

Result: 56 census rows, 56 disposition rows, 56 unique paths, all 56 source digests and ID sets matched, all 72 usage IDs resolve to their corresponding inventory paths, all 71 distinct finding IDs appear in the assessment, and zero mismatches. No runtime branch, destination, semantic finding assignment, or cited-report claim was reviewed by this mechanical crosswalk; those checks remain for independent content review. T122 remains open.

## Semantic follow-up

A subsequent source-to-finding spot-check found that the census and disposition register assigned `BouncyCastleLoader.kt` to `SEC065-LOG-002`, but the assessment's finding row omitted that source even though a separate grouped source review mentioned it. The `SEC065-LOG-002` row in `assessment.md` now names `BouncyCastleLoader.kt`, records its fixed label plus provider-presence boolean, and cites the limited conflicting-provider probe on API 29/API 35, including the absence of the synthetic provider description in configured private output and process Logcat. The assessment now distinguishes that limited probe from unverified initialization failures and release/rotation/fallback behavior. This correction does not establish that the other 55 source-to-finding assignments or their cited claims are semantically complete; independent review remains useful and T122 remains open.

## Retained audit inputs and artifacts

- Disposition register SHA-256 at the 2026-11-24 recheck: `E1F19D2648BCC843056A0059C0643BC54BA40A5FEC6DDE42A5792900B4155632`. The repeatable static audit was rerun against this exact register and again found 56/56 source, usage-ID and finding-ID rows matched; all 71 distinct finding IDs were present in the assessment. The audit checks crosswalk structure and candidate identity, not semantic correctness of every disposition or its cited runtime evidence.
- Source census SHA-256: `29CEEEBFF3EEA67F59D7C75764C778D648A0769020DD747BCCE1E347100D5CC2`.
- Candidate source inventory SHA-256: `71C721B842C61AA3DCC58C464A5C7BA0276F2628514F8C7ABD2EA2150671EB4B`.
- Assessment ledger SHA-256 after the semantic and API 29 probe updates: `A1453A5A641672A4F5ADD23DB8734B1D5AD81611E099D03F7D10405C4284A137`.
- Repeatable audit script `evidence/candidate-3b-t122-disposition-crosswalk-audit-20261124/audit.ps1` SHA-256 `D761DBD4B8374B07E30619F87790A11AD8BEA14CA9D009C1DC08B9C9CAC12CBD`.
- Audit output `evidence/candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output.txt` SHA-256 `3DCEC8CAA42C7F2AC42058F675F800AF48A2B7501B7A5D144F6B5B53FF8414E6`.

## Repeat audit after GATT initiation disposition update

The repeatable crosswalk script was rerun after adding the candidate 3b notification-initiation evidence. The current disposition register SHA-256 is `6495B70F7D4FB4509F185058CC78DD04B922A48C39662E0AEFDED7500ABBE1F9`. The repeat result remains 56/56 census/disposition rows, source digests and usage/finding ID sets matched, all 72 usage IDs resolved to inventory paths, all 71 distinct finding IDs present in assessment, and zero mismatches. The refreshed script output is retained at `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output.txt`. This validates mapping structure and identity only; it does not replace semantic source review or runtime evidence.

## Repeat audit after GATT service-registration disposition update

The repeatable crosswalk script was rerun after adding the candidate 3b `addService()` refusal and non-success service-added status evidence. The current disposition register SHA-256 is `1F272E5B7C18F1CFD147AD0B07080C2DE127CD06FBA4B61849164C390DBD76EC`. The result remains 56/56 census/disposition rows, matching source digests and usage/finding ID sets, all 72 usage IDs resolving to inventory paths, all 71 distinct finding IDs present in assessment, and zero mismatches. The refreshed script output is retained at `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output.txt`. This validates mapping structure and identity only; it does not replace semantic source review or runtime evidence.

Current assessment SHA-256 after the GATT callback and registration additions: `BF165E98FBD25A5C20F408E8D6876CFFC32E4031EA7802A8A1D259D7F54E353E`.

## Repeat audit after legacy duplicate-pending disposition update

After adding the API 29 duplicate-pending result, the current disposition register SHA-256 is `5CFC15C6F8E7888FA991B81FDBC51C7FC76C1BB7CE115C1F2E21475CE92E5CDE` and the assessment SHA-256 is `BD956464F888568DC87FB7EFB82B5E6E4BA9126DF67E45D317522A71701B89F4`. The repeatable audit again found 56/56 mapped source rows, all 72 usage IDs resolved, all 71 finding IDs present in assessment, and zero mismatches. Refreshed script output is retained in `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output.txt`. This remains a mechanical mapping audit; semantic assignment and evidence sufficiency still need content review.


## Repeat audit after service-registration timeout disposition update

After recording the API 29/API 35 no-callback timeout result, the disposition register SHA-256 is `B020D6A73BC9F8E9F7B7794E3D1427242D2B36B2F748068362AD513F152EFAD2` and assessment SHA-256 is `AD056A61638E1E7F20B5F1B77BF85BF5CB0638C456AFB3471B1F14034ECACC71`. The audit again found all 56 rows, 72 usage IDs, and 71 finding IDs matched with zero mismatches. Refreshed script output is retained at `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output.txt`. The audit remains mechanical and does not establish semantic correctness or runtime behavior.


## Repeat audit after cleanup permission disposition update

After recording the API 29/API 35 configured cleanup-permission probe, the current disposition register SHA-256 is `B5332DD8D605C610A3FEE0ED5CAB31AB2AAB097D769652AB5E7623A108DB869A` and assessment SHA-256 is `67A1CACE6E261E0AC83CD3F42BFE42B5B17EE240A034FF306D8243A5765A8E36`. The audit again found all 56 disposition/census rows, 72 usage IDs, and 71 finding IDs matched with zero mismatches. Refreshed output is retained at `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output.txt`. The audit is mechanical and does not claim semantic or runtime completeness.


## Repeat audit after null-server disposition update

After recording the API 29/API 35 null `openGattServer()` result, the disposition register SHA-256 is `B6E4491D7F32E0B4AF5EC10C411FAC3F486E6F1756FC5BAE6518176E10EC3752` and assessment SHA-256 is `F57C94B4B238C77D197836874E3B8DD6078460502D784382399A2D3EDD294A39`. The audit again found all 56 disposition/census rows, 72 usage IDs, and 71 finding IDs matched with zero mismatches. Refreshed output is retained at `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output.txt`. The audit is mechanical and does not establish semantic correctness or runtime completeness.


## Repeat audit after real GATT registration evidence

After adding the ASUS/API 35 positive real-stack service-registration evidence and updating the GATT host disposition, the disposition register SHA-256 is AAE004BF4F0A671E696817957C9D67121927FA75CBB1F94112CC84DBB438960C; the assessment SHA-256 remains F57C94B4B238C77D197836874E3B8DD6078460502D784382399A2D3EDD294A39. The mechanical audit again matched all 56 disposition/census rows, 72 usage IDs and 71 finding IDs with zero mismatches. Output: candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-real-gatt.txt. This does not establish semantic correctness or diagnostic-output behavior.

## Repeat audit after API 29 real GATT registration evidence

After adding the Mi A2/API 29 positive real-stack service-registration observation to the GATT disposition, the disposition register SHA-256 is 434286D5FBA551B22EBC86D68426CFA0C7803D92096851772E1BBF460B73E769; the assessment SHA-256 remains F57C94B4B238C77D197836874E3B8DD6078460502D784382399A2D3EDD294A39. The mechanical audit still matches all 56 disposition/census rows, 72 usage IDs and 71 finding IDs with zero mismatches. Output: candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-real-gatt-api29.txt. This is not semantic or diagnostic-output verification.

## Citation correction after two-cohort GATT evidence

The GATT disposition now links both physical reports (Mi A2/API 29 and ASUS/API 35). The current disposition register SHA-256 is EB087E8C4A83BD8D8CDA024594FE7D8192D2D596A13D3E33CF16FAF3B7588ED1; assessment SHA-256 remains F57C94B4B238C77D197836874E3B8DD6078460502D784382399A2D3EDD294A39. All 56 rows, 72 usage IDs and 71 finding IDs still match with zero structural mismatches. Output: candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-gatt-citation-fix.txt.

## Repeat audit after BleNotificationWriter queue/timeout probe

The per-source GATT writer disposition now cites configured API 29/API 35 synthetic-sender evidence for keepalive coalescing/suppression, queue overflow, delivery-callback exception and timeout. Disposition SHA-256 is 96FBC18F555487ADEF16DA65FB6CBC7580E2845B4E3240F0B05228D31B06FC13; assessment SHA-256 remains F57C94B4B238C77D197836874E3B8DD6078460502D784382399A2D3EDD294A39. The mechanical audit still matches 56/56 source mappings, 72 usage IDs and 71 finding IDs with zero mismatches. Output: candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-notification-writer-expanded-probes.txt.

## Repeat audit after BuildVariant real-path observation

After adding the actual public ActivityThread reflection result, the disposition register SHA-256 is C45922D344ABE84667DEDF0E3A06B84F2A5BD8DE1A090B084C5B35B7053F1AAA; the assessment SHA-256 remains F57C94B4B238C77D197836874E3B8DD6078460502D784382399A2D3EDD294A39. The audit remains 56/56 source rows, 72 usage IDs, 71 finding IDs and zero mechanical mismatches. Output: candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-buildvariant-reflection-path.txt.

## Repeat audit after MnemonicQrScanner word-count probe

The per-source QR disposition now cites the configured API 35 CameraX/synthetic-ML-Kit result. Disposition SHA-256 is A3F1047B38CA6535BB3ACEE29604B2DBD1C4856CCDECC98F59F16C4F41CD84DB; assessment SHA-256 remains F57C94B4B238C77D197836874E3B8DD6078460502D784382399A2D3EDD294A39. The audit still matches 56/56 sources, 72 usage IDs and 71 finding IDs with zero mismatches. Output: candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-qr-wordcount-probe.txt.

## Repeat audit after diagnosticRelease successful transport start/stop probe

The Fido2TransportService disposition now includes the bounded non-debuggable diagnosticRelease observation for successful connect and successful ACTION_STOP disconnect invocation on Mi A2/API 29 and API 35 AOSP. Current disposition SHA-256 is `23DFC7D40400A7AB290668494DB1A6C447A17D4E990DDB4B604471F234B4C1EF`; assessment SHA-256 remains `F57C94B4B238C77D197836874E3B8DD6078460502D784382399A2D3EDD294A39`. Re-running the mechanical audit matched all 56/56 source rows, 72 usage IDs and 71 finding IDs with zero mismatches. Output: `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-transport-success-stop.txt`. The audit checks mapping structure only, not semantic correctness or runtime scope.

## Disposition summary reconciliation after expanded T122 probes

Updated the closing scope summary to remove the obsolete claim that eighteen source paths remained host-only and to reflect the current rows for Bluetooth HID, credential management, repository/read operations and the added Fido2TransportService release-derived success/stop evidence. The explicit no-active-runtime rows remain the inactive Outcome.kt KDoc example and Ctap2ResetAuthenticatorHandler, which has no production command route. The current disposition SHA-256 is `8BC2B6F99EFA714F448A3EBBA76FD593BCEB86DF165C850DAA2918077C871416`. Re-running the mechanical audit matched all 56 source rows and hashes, 72 usage IDs and 71 finding IDs with zero mismatches. Output: `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-disposition-summary-reconciliation.txt` (SHA-256 `3DCEC8CAA42C7F2AC42058F675F800AF48A2B7501B7A5D144F6B5B53FF8414E6`). This is structural reconciliation, not semantic acceptance.

## Repeat audit after transport diagnosticRelease failure probes

The Fido2TransportService row now includes diagnosticRelease ACTION_RETRY cleanup/reconnect failures and ACTION_STOP disconnect failure on physical API 29/API 35, with the test-only provider, diagnostic package, and development-signing limits stated. Current disposition SHA-256 is `06A5B9715EB546E80EF545C4463F9812A75AFDFE32F180EA701F07FD9479BD30`. The mechanical audit matched 56/56 source rows, 72 usage IDs and 71 finding IDs with zero mismatches. Output: `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-transport-release-failure-probes.txt` (SHA-256 `3DCEC8CAA42C7F2AC42058F675F800AF48A2B7501B7A5D144F6B5B53FF8414E6`). Structural reconciliation does not establish semantic adequacy or close T122.

## Repeat audit after transport permission-rejection probe

The Fido2TransportService row now records the API 35 AOSP diagnosticRelease permission-rejection observation and explicitly limits it to the emulator, diagnostic package and development signing. Current disposition SHA-256 is `A6F5D6BAAD10A0ED6214765CF26155CD84CC900F64CE6FB9995FC83928118319`. The mechanical audit matched 56/56 source rows, 72 usage IDs and 71 finding IDs with zero mismatches. Output: `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-transport-permission-release-probe.txt` (SHA-256 `3DCEC8CAA42C7F2AC42058F675F800AF48A2B7501B7A5D144F6B5B53FF8414E6`). This is structural reconciliation, not semantic review or T122 acceptance.


## Repeat audit after service termination/notification lifecycle evidence

The Fido2TransportService disposition now cites a diagnosticRelease run that checks both service disappearance and foreground-notification removal after ACTION_STOP on Mi A2/API 29 and API 35 AOSP. Current disposition SHA-256 is `2052BC18028366B022300194E9E4CA8E2720AC1BE1DF8B856CEF5C4CCF797C42`. The mechanical audit matched 56/56 source rows, 72 usage IDs and 71 finding IDs with zero mismatches. Output: `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-transport-stop-lifecycle-probe.txt` (SHA-256 `3DCEC8CAA42C7F2AC42058F675F800AF48A2B7501B7A5D144F6B5B53FF8414E6`). Structural mapping is not semantic acceptance or T122 completion.


## Repeat audit after CredentialListScreen API 29 evidence

The CredentialListScreen disposition now includes the biometric-fallback configured-Logcat observation from physical Mi A2/API 29 alongside the API 35 AVD result. Current disposition SHA-256 is `0E2A01D34AED293A3EE906470938815B94BA006105F63FE4633C4A4EB2F9A5C5`. The mechanical audit matched 56/56 sources, 72 usage IDs and 71 finding IDs with zero mismatches. Output: `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-credential-list-api29-probe.txt` (SHA-256 `3DCEC8CAA42C7F2AC42058F675F800AF48A2B7501B7A5D144F6B5B53FF8414E6`). This remains structural reconciliation only.


## Repeat audit after Bluetooth stale-unregister probe

The transport disposition now records the API 35 diagnosticRelease stale-unregister permission failure and its missing fixed diagnostics. The updated disposition register SHA-256 is `2E31BF6A6589C6C71045F5117ACCE05207F3F95E9BF19CAE4B396FB07CC4CD29`. The repeatable mechanical audit matched 56/56 source rows, hashes, usage/finding sets; all 72 usage IDs and 71 distinct finding IDs resolve with zero mismatches. Output: `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-transport-stale-unregister.txt` (SHA-256 `3DCEC8CAA42C7F2AC42058F675F800AF48A2B7501B7A5D144F6B5B53FF8414E6`). This validates row mapping only, not semantic correctness or T122 completion.

## Repeat audit after wrapper/transport cross-source update

The per-source register now links the actual API35 stale-unregister denial to both the wrapper and transport rows. Disposition SHA-256: `01B3A8F36867AC07BE93B25A2760E1306FDE20CF01680491D5CE227CA078834F`. The repeatable crosswalk audit again matched all 56 source rows and hashes, 72 usage IDs and 71 finding IDs with zero mismatches. Output: `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-wrapper-stale-unregister.txt` (SHA-256 `3DCEC8CAA42C7F2AC42058F675F800AF48A2B7501B7A5D144F6B5B53FF8414E6`). This is structural reconciliation, not semantic correctness or T122 completion.

## Repeat audit after consent-save host branch probe

The CredentialRepositoryImpl disposition now distinguishes the earlier consent fixture that failed before `saveUserConsent` from the later host-only synthetic SQLException probe that passed 1/1. The new probe confirms the fixed Kermit message, fixed DatabaseError text, null cause and marker absence at the host logger; Android destination routing remains UnVerified. Current disposition SHA-256: `6B23359C64D4180528A99E4A3CFB451A698FE848E2E3E8635E0FEB25F8F953D5`; assessment SHA-256: `F57C94B4B238C77D197836874E3B8DD6078460502D784382399A2D3EDD294A39`. The mechanical audit matched all 56 source rows and hashes, 72 usage IDs and 71 finding IDs with zero mismatches. Output: `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-consent-save-host-probe.txt` (SHA-256 `FA8835A457CE847DD4CA55E23D36B1267BCC5118801938ADB377182591BE40AF`). This is structural reconciliation only; the host result does not close configured destination coverage or T122.
`n## Repeat audit after recent-consent host branch probe`n`nThe CredentialRepositoryImpl disposition now includes the synchronous `getRecentUserConsent()` `NoSuchElementException` host probe: the empty-flow result, fixed diagnostic and synthetic-marker absence passed 1/1. The DAO exposes no explicit synchronous `NoSuchElementException` path, so the mocked catch probe does not establish natural product reachability; configured Android routing remains UnVerified. Current disposition SHA-256: `248777F8B5799629607632AA88B23599BAE771C3AF474814581F941130320506`. The audit matched all 56 source rows/hashes, 72 usage IDs and 71 finding IDs with zero mismatches. Output: `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-recent-consent-host-probe.txt` (SHA-256 `46B7CBC710E1F3B25065089B319E5C280056A6DCF29E5A3AA659683BD3363F16`). Structural reconciliation does not establish semantic correctness or complete configured-destination coverage.
`n## Repeat audit after integrated BleNotificationWriter API 29 probe`n`nThe per-source register now links the all-eight-callsite API 29 diagnosticDebug run while retaining real-GATT and release limits. Current disposition SHA-256: `248777F8B5799629607632AA88B23599BAE771C3AF474814581F941130320506`. The crosswalk audit matched 56/56 source rows/hashes, all 72 usage IDs and all 71 finding IDs with zero mismatches. Output: `candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-ble-notification-api29-probe.txt` (SHA-256 `46B7CBC710E1F3B25065089B319E5C280056A6DCF29E5A3AA659683BD3363F16`). This remains a structural audit, not semantic review or T122 completion.

## Repeat audit after actual app filesDir fallback evidence update — 2026-11-25

After adding the new actual-filesDir fallback evidence to the LocalCrashReportingLogWriter and Fido2Initializer disposition rows, the retained audit script again found 56 disposition rows, 56 census rows and 56 unique paths. All 56 source digests, usage-ID sets and finding-ID sets matched; all 72 usage IDs resolved; all 71 distinct findings remained in the assessment. Current disposition register SHA-256 is 98D5F4166A747FD999D3F70BC706B7F84A0D818EF08292B15D9F9A1BD19D4BAF and assessment SHA-256 is B1425B722595CE353FCDC717F1722A3F1FAA84E0869D65658A8C74132F3F14DD. The exact output is retained at candidate-3b-t122-disposition-crosswalk-audit-20261124/audit-output-after-actual-filesdir-fallback-20261125.txt (SHA-256 3DCEC8CAA42C7F2AC42058F675F800AF48A2B7501B7A5D144F6B5B53FF8414E6).

This audit is mechanical identity validation only. It does not assess the semantic correctness of the 56 dispositions, the support of each cited claim, or T122 completion.
