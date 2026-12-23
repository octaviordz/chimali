# Feature 065 — Pending candidate review dispatch

Use this dispatch to review six separately sealed evidence packets. The scope is ten distinct decisions: T181 on the BouncyCastle and T249 rows; separate T181 and T207 decisions for each of the two T253 rows; and separate T181 and T207 decisions for the T254 consent-repository row. Do not transfer a disposition between rows, registers, candidates, or historical decisions.

## Reviewer eligibility and response requirements

For each packet, verify its archive digest, CRC, included manifest, candidate and source bindings, and the packet's own verifier before assessing it. The project owner's current rule permits prior review participation when disclosed; independence from implementation and test authorship remains required. State your name/role/date, whether you authored or materially contributed to implementation/tests, prior participation, and any actual conflicts. Return candidate-specific disposition(s), rationale, accepted limitations, remaining evidence gaps, and a SHA-256 manifest. Preserve all sealed inputs unchanged.

## Packet A — BouncyCastle loader diagnostics (one T181 decision)

- Packet: `t181-bouncycastle-loader-diagnostics-review-195fbf7-20261218.zip`
- SHA-256: `7c32669a75355474dee67133f14fba365095e05464bd6c0848510f042e4f5095`
- Candidate: `195fbf758018774aa666f191879e8d61d6b97a9d` / tree `8f34de5ded8dac7e1b58e751eca0859fff4bfdc1`
- Row: `USAGE-U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001` (T181)
- The host suite passed 3/3 in a clean checkout; the new case tests replacing a non-bundled provider and excludes its synthetic description marker from captured diagnostics. Decide whether this closes the bounded host diagnostic claim; Android provider runtime remains untested.
- Packet instructions: see `reviewer-instructions.md` inside the archive.

## Packet B — Home request observer (one T181 decision)

- Packet: `t249-api35-runtime-e3fd48b-20261218/t249-api35-runtime-e3fd48b-20261218.zip`
- SHA-256: `1579e60be73fcdc4a47db075483a109c45dd6369fcd433a998625c9d1625ebf4`
- Candidate: `e3fd48b018d1366a7450c9a461e0fafa5deed3ca` / tree `8b664f19c54d717ca6feb214c85cf3ea76915a21`
- Row: `USAGE-U-SEC065-FIDO-015-HOME-REQUEST-OBSERVER` (T181)
- Required ASUS/API 35 Compose tests passed 2/2 with no failures, errors, or skips. Treat the Nokia/API 31 run as supplementary only. Review synchronization, replacement identity, completion and replay suppression together with the runtime evidence.
- Packet instructions: see `reviewer-instructions.md` inside the archive.

## Packet C — Biometric and registration prompt lifecycle (four decisions)

- Packet: `t181-prompt-identity-asus-api35-67d2e5a5-20261218.zip`
- SHA-256: `4408f0d46a4ed6554347ae0a5594481ea866304dd0892836228bb125430fbbdd`
- Candidate: `67d2e5a5715bb80428eff323efe4e35eacfb5057` / tree `d7f6e6fb0963a7fd7ee65bb1c7c9727dfbd378c1`
- T181 rows: `USAGE-U-FIDO-BIOMETRIC-PROMPT-IDENTITY-BOUNDARY-001`; `USAGE-U-FIDO-REGISTRATION-PROMPT-SCREEN-UI-OWNER-001`.
- T207 evidence mappings: assess each of those same two row IDs separately.
- Both fake-launcher Compose tests passed on ASUS/API 35. They do not exercise Android's real biometric dialog or a production registration ceremony. Review the disclosed dirty worktree, untracked test inputs, APK provenance limit, and one-device scope.
- Packet instructions: see `reviewer-instructions.md` inside the archive.

## Packet D — User consent repository API ownership (two decisions)

- Packet: `t181-user-consent-repository-api-followup-8c8dddd-20261218.zip`
- SHA-256: `514ba96a0cb6de526e0ac1be93ecdbdd9e25ea916f2d315974bc9ef536a479fa`
- Candidate: `8c8dddd564f032ef61031989234a6e0c58d6c09c` / tree `391f12006850df34403c5d6e980af4f2251a96dc`
- Row: `USAGE-U-FIDO-USER-CONSENT-REPOSITORY-API-001` — provide one T181 technical disposition and one separate T207 evidence-mapping disposition.
- Host report: 9/9 passed. Assess explicit borrow/transfer/erase semantics, production call sites, caller ownership after success/failure, distinct erasable query owners, exact candidate binding, and the disclosed dirty-checkout/host-only limits.
- Packet instructions: see `reviewer-instructions.md` inside the archive.

## Packet E — Startup warning under diagnostic R8 (one T188 decision)

- Packet: `t188-startup-log-proguard-followup-8c8dddd-20261218-r3.zip`
- SHA-256: `89a1dbe2ea4e8524b93c76ff747fc79e2bc5ffcaa2e37cc7a176c697063a6daa`
- Candidate: `8c8dddd564f032ef61031989234a6e0c58d6c09c` / tree `391f12006850df34403c5d6e980af4f2251a96dc`
- Row: `USAGE-U-APP-PROGUARD-STARTUP-LOG-047-001` (T188)
- The exact `diagnosticRelease` instrumentation case passed 1/1 on ASUS/API 35. The R8 mapping retains the fixed warning method, and the bounded Logcat assertion excludes the synthetic denied-permission key. Decide whether direct-helper evidence suffices or whether Activity startup/permission-callback evidence is needed. This is not production R8/signing evidence.
- Packet instructions: `reviewer-instructions.md` inside the archive.

## Packet F — BLE reconnect stress source refactor (one T188 decision)

- Packet: `t188-reconnect-stress-refactor-review-3b03ea0-20261218.zip`
- SHA-256: `369c85082e695e53fdc0e7d2eaaf3bea4baaba662718e78ec61fa4fa20a2b6dd`
- Candidate: `3b03ea064874a7590ebf4e3e474d19a0d5812d4a` / tree `585385ab35d5a3371c98e9221d5c67c690112c8c`
- Row: `USAGE-U-FIDO-BLE-RECONNECT-STRESS-DEVICE-TEST-OWNER-001` (T188)
- The candidate extracted shared corpus vectors and added a fixture reset to the reconnect stress test; its peer/reconnect logic remains under source review. Related T248 evidence verifies a different setup-cleanup row and compiles device tests, but did not run this stress test or a physical peer cycle. The R15 row remains Unresolved pending exact-candidate review and its specified peer-run evidence.
- Packet instructions: see `reviewer-instructions.md` inside the archive.

## Preservation and decision boundaries

The packets are independent and must retain their exact candidate identities. Historical T181/T207/T188 decisions, including T252's initial-candidate outcome and T248's R6 rejection, remain unchanged. T206's verification of T.A.'s separate T248/T252 response is complete; this dispatch does not request those decisions again. These reviews do not establish overall T181/T188/T207 closure, production or release acceptance, hosted integration, publication, or promotion.
