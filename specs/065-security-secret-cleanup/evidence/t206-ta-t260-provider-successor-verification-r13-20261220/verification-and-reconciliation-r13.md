# T206 verification and T181/T207 candidate reconciliation — R13

## Intake verification

- Reviewer transfer: `TA-t260-provider-successor-review-20261219.zip`; SHA-256 `58c842d1ee92307ab9ba5a8ffbfe9642da03e3ca3fe1e163ec2328f9cb3bd7f3`; ZIP CRC: pass; exactly three members.
- The reviewer-side `SHA256SUMS.txt` was verified: `review-response.csv` SHA-256 `1373680933b9ebf948913a8e926459b84960f92d28bad7a565b313d4b9591af5` and `rationale.md` SHA-256 `14e6554ca4c7ba3f43a19973f53d11b910141777d09ce03acf243dc4e9a39477`.
- The CSV field order matches the six-scope request template; all six exact scope IDs appear once; all reviewer fields are populated; candidate commit/tree fields match the request.
- The reviewed successor packet was reverified with `packet/verify_packet.py --repository .`: 45 payload files, prior 6bc packet CRC/SHA, successor receipts, APK/certificate/target bindings, Git commit/tree/source blobs all pass. Successor packet SHA-256: `c7858bc027d76669570364a821dbe07ffd46553c51f415efbf33d74736ce89c8`.
- Response and packet are copied unchanged into this R13 record. Historical packets and R12 ledgers remain untouched.

## Candidate roles and decisions

The owner selected `0083f39d` as the active T260 candidate. `6bc58586` remains historical and its failed exact-candidate result is preserved. The six decisions are copied without altering reviewer-owned fields in `candidate-specific-review-overlay-r13.csv`.

| Register/scope | Candidate role | Reviewer decision | Current effect |
|---|---|---|---|
| T260 runtime, 6bc | Historical failed candidate | Unresolved | Three of four tests passed; provider identity assertion failed before ML-DSA. Cause remains unproven. |
| T260 runtime, 0083 | Active candidate | Accepted with limitations | Five focused tests passed on Nokia 5.4/API 31; release-configured, test-signed, R8-enabled app/test APKs. Only synthetic-sentinel branch observed. |
| T181 security-release row, 6bc | Historical failed candidate | Unresolved | Static R8 evidence and exact 6bc failed runtime do not close the full row. |
| T181 security-release row, 0083 | Active candidate | Unresolved | Bounded runtime pass is useful; disputed DEX counts remain and 6bc static results are not transferred. |
| T207 evidence mapping, 6bc | Historical failed candidate | Unresolved | Map static rules, disputed DEX counts and failed runtime separately; canonical mapping was not independently reviewed. |
| T207 evidence mapping, 0083 | Active candidate | Unresolved | Map exact 0083 source/APK/runtime and synthetic branch; no DEX count or 6bc DEX result transfers. |

The two T181 overlays and two T207 overlays are additive. They do not change the effective `Unresolved` dispositions in R12 and do not close either register or T260. Each pair is two candidate-specific decisions for one register row, not two new unique findings. Because all four technical decisions are Unresolved, the overall unique-row T181/T207 tallies do not change; do not count 6bc and 0083 as separate register IDs.

## Supported-device requirement assessment

The project plan specifies Android API 28+ and the dependency catalog sets Android `minSdk` to 28; TRD §7.1 states API 28 is required for Bluetooth HID. TRD §9.4 also says real-device and platform-provider integration are a distinct evidence tier, in the context of the two credential entry paths (remote Bluetooth HID and the Local Android Credential Manager provider service). Separately, `ProductionAppProcessRestartTest` asserts that P-256 ceremony verification uses a non-BC platform `Signature` provider. These are actual platform-integration requirements, but neither statement explicitly says `BouncyCastleLoader` must encounter and replace a genuine preinstalled Android JCA/BC provider on every API 28+ device. The distinction is potentially ambiguous; the focused T207 reviewer is asked to decide whether these requirements apply to the specific BC replacement mapping.

Keep this limitation explicit: the 0083 test observed `synthetic-sentinel:bc-absent` on one Nokia 5.4/API 31 device. It did not establish real Android BC provider origin, classloader, replacement behavior on a device with preinstalled BC, or behavior across API 28+ / OEMs. T. A.'s accepted runtime claim remains limited to synthetic sentinel replacement and associated release-configured local-test-signed assertions; it does not close TRD §9.4's real-device integration tier or the separate P-256 platform `Signature` assertion.

If the reviewer determines that the current requirement applies to the JCA BC replacement, run a separate exact-candidate release-configured/R8 test on a supported device where the pre-loader BC provider is independently identified by object, class and classloader. Assert the observed initial provider is genuinely platform-provided, production loader replacement identity/priority and the crypto operation, retain an explicit branch marker, and restore provider state in a `finally` block. Bind APK, signer, device/API, logs and test output. The normal application startup may install Chimali's own BC before instrumentation begins, so the harness must prove that the observed pre-loader provider is the original platform object rather than the app provider; a synthetic stand-in cannot satisfy that claim. This would be a separate, candidate-bound scope and must not be inferred from 0083.

## DEX approval route and blocker

The concrete request remains at `evidence/t260-dex-runtime-review-response-20261219/DEX-APPROVAL-REQUEST.md`; it names `dexdump.exe`, its hash, exact DEX input hashes, exact command/report reader, outputs and the requested network-denial probe. It is prepared but has no recorded submission or approval. No DEX tool, parser, packet DEX verifier or connectivity probe was executed here.

No approval-only submission interface is exposed in this session. The available command-escalation mechanism would authorize/start a command, not obtain advance approval, so it is not an acceptable route after the earlier automatic-review stop. The concrete blocker is that the Codex automatic-approval/policy owner has not identified an approval-only intake/adjudication channel, and the environment owner has not supplied a policy-isolated runner with demonstrated outbound-network denial. The next required action is for those owners to identify the intake route and runner. Do not route around the rejection or run a substitute parser.

## Remaining independent gates

- T181 and T207 remain open/Unresolved for each candidate as recorded above.
- T260 remains open: DEX count reconciliation and 17-class DEX subset are unresolved; telemetry sender/payload remain Unverified. The runtime result is only the scoped 0083 synthetic-branch claim.
- No production signing workflow is created or required. The observed evidence uses the existing temporary local test-signing setup for release-configured/R8 APKs, and must be described as test-signed.
- No release, production distribution, hosted integration, publication, promotion or task-closure acceptance is made.
