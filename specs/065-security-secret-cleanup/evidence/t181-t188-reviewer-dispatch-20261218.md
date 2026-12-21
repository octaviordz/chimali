# Reviewer dispatch — Feature 065 T181/T188 supplements (2026-12-18)

This dispatch originally listed eight supplements; sections F and G now have reviewer dispositions recorded in `evidence/t206-ta-t251-t252-response-20261218/`. Section I is a new successor-candidate review request. Please do not repeat or transfer the candidate-specific F/G outcomes. Prior review participation alone is not disqualifying under the owner's revised rule. For each candidate, state whether you authored or materially contributed to its implementation or tests, disclose prior participation and any actual conflict, and make a separate candidate-specific decision. Do not combine row outcomes or transfer decisions across candidates.

## A. T248 — T188 BLE physical corpus cleanup after setup failure

- Current packet: `t248-physical-corpus-cleanup-review-3b03ea0-20261218.zip`
- SHA-256: `5ce5a2618b8fb87efd0a48925796a69327ccf1a724ff903ad3174718801bc3ba`; inner manifest SHA-256: `267185bf400b37cd6d260450bdcdda162f6d007a3d470635796afcb1ec1b058f`
- Candidate: commit `3b03ea064874a7590ebf4e3e474d19a0d5812d4a`, tree `585385ab35d5a3371c98e9221d5c67c690112c8c`
- Register row: T188 `USAGE-U-FIDO-BLE-PHYSICAL-CORPUS-CLIENT-PRIVACY-001`
- Review setup-failure/permission-adoption cleanup, whether each of the six original corpus array references is zeroed, whether setup release is attempted, action skipped, and cleanup preserved after release failure. Clean-checkout host JUnit is 3/3; device-test compile, Ktlint and Detekt pass. No physical BLE peer/corpus run is included.
- Reviewer instructions: `t248-physical-corpus-cleanup-review-3b03ea0-20261218/reviewer-instructions.md`.
- Preserve the `71b9599` packet and R6's rejected `a221f970` response unchanged. The new packet supersedes `71b9599` for current T248 reassessment only.

## B. T249 — T181 home request observer lifecycle

- Packet: `t249-api35-runtime-e3fd48b-20261218/t249-api35-runtime-e3fd48b-20261218.zip`
- SHA-256: `1579e60be73fcdc4a47db075483a109c45dd6369fcd433a998625c9d1625ebf4`
- Candidate: commit `e3fd48b018d1366a7450c9a461e0fafa5deed3ca`, tree `8b664f19c54d717ca6feb214c85cf3ea76915a21`
- Register row: T181 `USAGE-U-SEC065-FIDO-015-HOME-REQUEST-OBSERVER`
- Review the strengthened completion/replay assertions and exact API 35 runtime results. ASUS AI2302/API 35 passed 2/2; Nokia/API 31 is supplementary only. Preserve the prior `21ed5b6` Unresolved decision as historical and candidate-specific.
- Packet instructions: `t249-api35-runtime-e3fd48b-20261218/reviewer-instructions.md`.

## C. T181 — Minified clipboard scheduled cleanup on API 35

- Packet: `t181-clipboard-minified-api35-review-packet-67d2e5a5-20261218-v2.zip`
- SHA-256: `8b3719727281e6ec69719cc3832ec0b7b87ec73962d8cbb98f4b6010bf210dde`
- Candidate: commit `67d2e5a5715bb80428eff323efe4e35eacfb5057`, tree `d7f6e6fb0963a7fd7ee65bb1c7c9727dfbd378c1`
- Register row: T181 `USAGE-U-CLIP-TARGET-AUDIT-MINIFIED-ACTIVITY-001` (bound in the packet crosswalk). Scope: one physical ASUS/API 35 `clipboardAuditMinified` test for foreground synthetic clipboard publication and scheduled cleanup observation. JUnit passed 1/1; observer logs record the marker then `absent` after cleanup observations.
- Explicit caveat: the build worktree contained a tracked comment-only `Fido2DatabaseCleanup.kt` change not included in the candidate commit. The packet preserves `workspace-source-delta.patch`; assess whether that affects binary provenance. APKs are not in the ZIP; their SHA-256 values and build-output locations are recorded in the packet.
- Packet instructions: `t181-clipboard-minified-api35-67d2e5a5-20261218/independent-review-instructions.md`.

## D. T181 — Legacy FIDO service-flow owner

- Packet: `t181-legacy-service-flow-review-packet-67d2e5a5-20261218.zip`
- SHA-256: `ca422bfa4858f55ce700c91bff0c31104ba2a8476be7243198551efd8e10eebc`
- Candidate: commit `67d2e5a5715bb80428eff323efe4e35eacfb5057`, tree `d7f6e6fb0963a7fd7ee65bb1c7c9727dfbd378c1`
- Register row: T181 `USAGE-U-FIDO-LEGACY-SERVICE-API-OWNER-001`
- Review the exact source snapshots and 1/1 forced host/JVM result for ownership transfer and cancellation cleanup in the legacy `getAllCredentials()` service flow. No Android runtime, BLE/HID or production claim is included.
- Packet instructions: `t181-legacy-service-flow-67d2e5a5-20261218/reviewer-instructions.md`.

## E. T181 — Paired transport event cleanup

- Packet: `t181-paired-event-runtime-review-packet-67d2e5a5-20261218.zip`
- SHA-256: `4bcb5b0c68bac7c04070baa11a7f1246ca9c122ee58287117076a42902349d45`
- Candidate: commit `67d2e5a5715bb80428eff323efe4e35eacfb5057`, tree `d7f6e6fb0963a7fd7ee65bb1c7c9727dfbd378c1`
- Register row: T181 `USAGE-U-FIDO-BT-TRANSPORT-PAIRED-EVENT-001`; separate T207 evidence/crosswalk disposition requested. ASUS/API 35 device test passed 1/1 with synthetic paired-host state. The test verifies owner cleanup after event delivery; it does not exercise a real BLE/HID peer or persistent repository.

## F. T181 — Lookup-trace sink on physical ASUS/API 35

- Packet: `t181-lookup-trace-sink-asus-api35-67d2e5a5-20261218.zip`
- ZIP SHA-256: `e7c3691f5a2d3c22a8d8b6c695ee5845074eb570584480915a8ec0c720ff68cf`; inner `SHA256SUMS.txt` SHA-256: `f150195a53c3fae246a0fe9a33c6d448901529a58732e5bf1d3ae7c356a11995`.
- Candidate: commit `67d2e5a5715bb80428eff323efe4e35eacfb5057`, tree `d7f6e6fb0963a7fd7ee65bb1c7c9727dfbd378c1`
- Register row: T181 `USAGE-U-FIDO-LOOKUP-TRACE-SINK-001`; separately request T207 evidence/crosswalk disposition. ASUS AI2302/API 35 physical run passed 1/1 with Perfetto active. Filtered logcat contains ten synthetic records: one mapping, four paired resume/suspend segments, and one terminal event; raw Perfetto trace included.
- Limitations: untracked test source and two other untracked feature FIDO tests were build inputs, dirty worktree with disclosed unrelated comment change, APK digest captured but installed APK bytes not independently queried, one physical device, raw trace not decoded by implementation agent. See packet README and reviewer instructions.

## G. T181 — Credential identity render boundary on physical ASUS/API 35

- Packet: `t181-credential-component-render-asus-api35-67d2e5a5-20261218.zip`
- ZIP SHA-256: `fbce867cad9e7ca046fb4db6dd077e3830d52351736907f9323c9d0ced6d62ef`; inner `SHA256SUMS.txt` SHA-256: `3028296b0847e4dbbde59b3dae40f6f870e6fe130c8e5967611bd22b79aa0f43`.
- Candidate: commit `67d2e5a5715bb80428eff323efe4e35eacfb5057`, tree `d7f6e6fb0963a7fd7ee65bb1c7c9727dfbd378c1`
- Register row: T181 `USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001`; request a separate T207 evidence/crosswalk decision. Physical ASUS/API 35 `CredentialListRenderBoundaryDeviceTest` passed 1/1. It renders a 120-entry synthetic credential dataset, requires a visible username marker and positive Choreographer frame count across scripted scrolling. Review the test's limited semantic assertions and the missing retrieved frame-count artifact.
- Limitations: untracked test and additional FIDO device-test inputs, dirty worktree with disclosed comment-only source change, local APK digest only, no installed APK hash, one device, no real user credentials or screenshot artifact, and no production/R8/release evidence. See packet README and reviewer instructions.
## H. T181 — Biometric and registration prompt identity lifecycle on physical ASUS/API 35

- Packet: `t181-prompt-identity-asus-api35-67d2e5a5-20261218.zip` (SHA-256 `4408f0d46a4ed6554347ae0a5594481ea866304dd0892836228bb125430fbbdd`; inner manifest SHA-256 `4f02a0c6841512e227ca98a3fe194592d3d375de940b193a9953571e5b455bae`).
- Candidate: commit `67d2e5a5715bb80428eff323efe4e35eacfb5057`, tree `d7f6e6fb0963a7fd7ee65bb1c7c9727dfbd378c1`.
- Rows: T181 `USAGE-U-FIDO-BIOMETRIC-PROMPT-IDENTITY-BOUNDARY-001` and T181 `USAGE-U-FIDO-REGISTRATION-PROMPT-SCREEN-UI-OWNER-001`; request a distinct T207 evidence/crosswalk disposition for each.
- Physical ASUS AI2302/API 35 Compose tests passed 2/2, zero failures/errors/skips. One checks synthetic identity delivery, replacement cancellation and disposal; the other checks stale callback identity, replacement ownership and disposal.
- Limits: fake launchers only (no actual Android BiometricPrompt or real registration ceremony), dirty checkout with tracked comment-only delta and three other untracked FIDO test build inputs, local APK digest only, one device, no production/R8/release or heap/platform-copy claims. See packet README and reviewer instructions.
## F/G response status — T. A. review received

The response was verified and preserved in `t206-ta-t251-t252-response-20261218/` (response manifest SHA-256 `9f3f141794459715111d4288b69e210d22a65382dbb1b30a43ae954917e013b9`). T251 (`USAGE-U-FIDO-LOOKUP-TRACE-SINK-001`) received separate T181 technical and T207 evidence-mapping decisions, both Accepted with limitations, for `67d2e5a5`. T252 (`USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001`) received T181 Unresolved and T207 Accepted with limitations for `67d2e5a5`. These decisions are not transferred to other candidates. The T252 successor candidate is presented in section I.

## I. T252 credential identity render assertion follow-up — candidate 099d315

- Packet: `t181-credential-render-followup-099d315-asus-api35-20261218.zip`.
- ZIP SHA-256: `6a48ef5045e3f573657904a2e4276fc89d45441703f50bd9d3440453d778e067`; inner manifest SHA-256: `a960d8ce172d0a501061a9783996df5a23312e9d68a3784031ba35593a69c868`.
- Candidate: commit `099d315f36e85ce55b224a3b1ffa3fe527c065b9`, tree `5c0af14c44650e96a485fffaed195b3f8bb08163`, parent `67d2e5a5715bb80428eff323efe4e35eacfb5057`.
- Row: T181 and T207 `USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001`. Review each scope separately for this successor candidate; do not inherit either 67d2 outcome.
- Revised `CredentialListRenderBoundaryDeviceTest` uses distinguishable user ID, username, display name, RP ID and index; asserts exact username/RP together on one item, rejects a mismatched pair, and confirms credential 60 appears after scrolling while credential 0 is no longer visible. Focused ASUS/API 35 run passed 1/1 with zero failures/errors/skips. The same-run measurement artifact reports 312 frames; filtered log corroborates the pair and count. Local and installed test APK digests match.
- Limits: synthetic mock data, one physical device, semantics rather than screenshot pixels, dirty checkout with two other untracked test build inputs and a comment-only production source delta, no production/R8/release or heap/platform-copy claims. See packet README and reviewer instructions. T252 remains open pending exact-candidate independent response verification.

## J. T181 consent repository API source-reachability follow-up — candidate 099d315

- Packet: `t181-user-consent-repository-api-source-followup-099d315-20261218.zip`.
- ZIP SHA-256: `dc31e3215c36c459138dda0132107e9069f360d7e992373e74711907ab11f93f`; inner manifest SHA-256: `41f0f2721585f7233b06db34491ecf575c7ede13daa3e7968d9e4caaed013fc6`.
- Candidate: commit `099d315f36e85ce55b224a3b1ffa3fe527c065b9`, tree `5c0af14c44650e96a485fffaed195b3f8bb08163`.
- Row: T181 `USAGE-U-FIDO-USER-CONSENT-REPOSITORY-API-001`; request separate T181 technical and T207 evidence-mapping decisions for this exact candidate.
- Seven source snapshots are bound to Git blobs. Current `UserVerificationServiceImpl` calls `recordConsent`, `getAllConsentRecords`, and `getConsentRecordsByRpId` at lines 185, 201, and 203. This corrects the current-source reachability description only; the older “no production callsite” note remains historical. Existing ownership/projection test sources are included, but no Gradle execution, candidate-bound JUnit, runtime, heap, or APK evidence is included. Reviewer should determine whether the source establishes a bounded API contract and specify any required execution evidence; do not count test source as a passing result.

## K. T181 consent repository ownership contract and host assertions — successor candidate 8c8dddd

- Packet: `t181-user-consent-repository-api-followup-8c8dddd-20261218.zip`.
- ZIP SHA-256: `514ba96a0cb6de526e0ac1be93ecdbdd9e25ea916f2d315974bc9ef536a479fa`; inner manifest SHA-256: `c1daad15c505bc185f77fc97827a38eb5da1a597d3ff88ed39fa23da39387d88`.
- Candidate: commit `8c8dddd564f032ef61031989234a6e0c58d6c09c`, tree `391f12006850df34403c5d6e980af4f2251a96dc`, parent `099d315f36e85ce55b224a3b1ffa3fe527c065b9`.
- Row: T181 and T207 `USAGE-U-FIDO-USER-CONSENT-REPOSITORY-API-001`; decide each scope separately for this candidate. The older source-only `099d315` audit remains preserved and is not the latest implementation candidate.
- The interface documents borrowed input and collector ownership of independently projected records. Host assertions verify caller owner retention after successful and failed persistence, and verify erasing one emitted record does not erase another emission's record. Exact-candidate JUnit: 9 passed, 0 failures/errors/skips. The packet includes the test XML, Gradle transcript/toolchain, seven source bindings, workspace status and unrelated source delta. The checkout was dirty; no device, heap, APK, provider/native, production or hosted-integration claim is included. Reviewer should assess whether this supports a bounded ownership-contract disposition and retain these limits.
## L. T188 startup-warning R8 retention and direct Logcat regression — candidate 8c8dddd

- Packet: `t188-startup-log-proguard-followup-8c8dddd-20261218-r3.zip` (SHA-256 `89a1dbe2ea4e8524b93c76ff747fc79e2bc5ffcaa2e37cc7a176c697063a6daa`; inner manifest SHA-256 `3895fda77fa416fda810e5e33aca86f5bbed65057bfd320b9cd2ce7cec16b276`).
- Candidate: `8c8dddd564f032ef61031989234a6e0c58d6c09c` / tree `391f12006850df34403c5d6e980af4f2251a96dc`.
- T188 row: `USAGE-U-APP-PROGUARD-STARTUP-LOG-047-001`.
- The current diagnosticRelease R8 build retained `MainActivityKt.logDeniedStartupPermissions` under its original name. Exact-candidate ASUS AI2302/API 35 instrumentation passed 1/1; the captured Logcat contains the fixed warning between test markers and excludes the synthetic permission key. The packet binds the report, Logcat, source snapshots/Git blobs, APK and R8 fingerprints, build transcript and device.
- Decide whether this supports the bounded keep-rule/direct-helper claim or whether Activity startup and permission-callback execution is required. Limits include diagnostic-only signing/R8 seam, direct helper invocation rather than lifecycle/callback, one physical device, and unavailable installed APK read-back hash. Preserve the d16 T168 evidence as historical; no production/release or overall T188 acceptance.

Earlier unversioned and `-r2` ZIPs with this packet stem are preserved but superseded; review only the `-r3` archive above.

## Return format and boundaries

For remaining unreviewed items and sections H–L, verify package CRC and internal manifests, confirm exact candidate/source bindings, and return a separate disposition, rationale, limitations, evidence references, and response SHA-256 manifest. Preserve all originals. Do not infer overall T181/T188/T189 closure, production or release acceptance, hosted integration, publication, promotion, or physical BLE/device claims outside each packet's stated scope. The original eight entries do not replace remaining unresolved T181/T188 rows or external gates.
